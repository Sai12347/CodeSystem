/**
 * CodeSystem Database Service
 * Persists all users, profiles, submissions, solved problems, and code drafts
 * to the Express.js + MongoDB backend (/api/auth, /api/users), with an automatic
 * localStorage cache/fallback when running frontend-only without the backend.
 */

import { codeDraftService } from './codeDraftService';
import { isProgrammingLanguage, type ProgrammingLanguage } from '../utils/languageSupport';

export interface DbUser {
  id: string;
  username: string;
  email: string;
  passwordHash: string; // Used only in offline fallback mode
  name: string;
  avatarUrl: string;
  authProvider?: 'google' | 'local';
  level: number;
  xp: number;
  xpToNextLevel: number;
  streakDays: number;
  problemsSolved: number;
  totalLearningMinutes: number;
  completionPercentage: number;
  joinedAt: string;
}

export interface DbSubmission {
  id: string;
  userId: string;
  problemId: string;
  problemTitle: string;
  language: ProgrammingLanguage;
  code: string;
  status: 'ACCEPTED' | 'WRONG_ANSWER' | 'TIME_LIMIT_EXCEEDED' | 'RUNTIME_ERROR' | 'COMPILATION_ERROR';
  executionTimeMs: number;
  memoryMb: number | null;
  submittedAt: string;
}

export interface DbUserProgress {
  userId: string;
  solvedProblemIds: string[];
  completedTopicIds: string[];
  bookmarkedProblemIds: string[];
  unlockedBadgeIds: string[];
  notes: Record<string, string>;
}

export interface DbLeaderboardUser {
  id: string;
  username: string;
  name: string;
  avatarUrl: string;
  level: number;
  xp: number;
  problemsSolved: number;
  streakDays: number;
}

const STORAGE_KEYS = {
  USERS: 'codesystem_db_users',
  CURRENT_USER_ID: 'codesystem_db_current_user_id',
  SUBMISSIONS: 'codesystem_db_submissions',
  PROGRESS: 'codesystem_db_progress',
};

const LEGACY_DEFAULT_USER_ID = 'usr_alex_rivera';
const USERNAME_REGEX = /^[a-zA-Z0-9._-]{3,50}$/;

function isRemoteDbId(id: string): boolean {
  return /^\d+$/.test(id) || /^[a-f\d]{24}$/i.test(id);
}

class BackendHttpError extends Error {
  public readonly status: number;
  constructor(status: number, message: string) {
    super(message);
    this.status = status;
  }
}

async function fetchBackendJson(path: string, init?: RequestInit): Promise<any | null> {
  if (typeof fetch !== 'function') return null;
  try {
    const res = await fetch(path, {
      credentials: 'include',
      headers: {
        'Content-Type': 'application/json',
        'X-Requested-With': 'XMLHttpRequest',
        ...(init?.headers || {}),
      },
      ...init,
    });

    // If proxy / server is down (502/503/504) or Vite returned HTML instead of JSON, treat as offline
    const contentType = res.headers.get('content-type') || '';
    if (res.status >= 502 && res.status <= 504) {
      return null;
    }
    if (!contentType.includes('application/json')) {
      return null;
    }

    const data = await res.json();
    if (!res.ok) {
      throw new BackendHttpError(res.status, data?.error || data?.message || `Request failed (${res.status})`);
    }
    return data;
  } catch (err) {
    if (err instanceof BackendHttpError) {
      throw err;
    }
    // Network error (backend not running) -> allow fallback
    return null;
  }
}

class DatabaseService {
  private users: Map<string, DbUser> = new Map();
  private submissions: DbSubmission[] = [];
  private progress: Map<string, DbUserProgress> = new Map();
  private currentUserId: string | null = null;
  private draftSyncTimers: Map<string, ReturnType<typeof setTimeout>> = new Map();

  constructor() {
    this.loadFromStorage();
  }

  private loadFromStorage() {
    try {
      const rawUsers = localStorage.getItem(STORAGE_KEYS.USERS);
      if (rawUsers) {
        const parsed: DbUser[] = JSON.parse(rawUsers);
        let removedLegacy = false;
        parsed.forEach((u) => {
          if (u.id === LEGACY_DEFAULT_USER_ID) {
            removedLegacy = true;
            return;
          }
          this.users.set(u.id, u);
        });
        if (removedLegacy) {
          this.saveUsers();
        }
      }

      const currentId = localStorage.getItem(STORAGE_KEYS.CURRENT_USER_ID);
      if (currentId && currentId !== LEGACY_DEFAULT_USER_ID && this.users.has(currentId)) {
        this.currentUserId = currentId;
      } else {
        this.currentUserId = null;
        if (currentId) {
          localStorage.removeItem(STORAGE_KEYS.CURRENT_USER_ID);
        }
      }

      const rawSubs = localStorage.getItem(STORAGE_KEYS.SUBMISSIONS);
      if (rawSubs) {
        this.submissions = JSON.parse(rawSubs);
      }

      const rawProg = localStorage.getItem(STORAGE_KEYS.PROGRESS);
      if (rawProg) {
        const parsed: Record<string, DbUserProgress> = JSON.parse(rawProg);
        Object.entries(parsed).forEach(([uid, prog]) => this.progress.set(uid, prog));
      }
    } catch (e) {
      console.error('Failed to load CodeSystem database from localStorage:', e);
    }
  }

  private saveUsers() {
    localStorage.setItem(STORAGE_KEYS.USERS, JSON.stringify(Array.from(this.users.values())));
  }

  private saveSubmissions() {
    localStorage.setItem(STORAGE_KEYS.SUBMISSIONS, JSON.stringify(this.submissions));
  }

  private saveProgress() {
    const obj: Record<string, DbUserProgress> = {};
    this.progress.forEach((v, k) => (obj[k] = v));
    localStorage.setItem(STORAGE_KEYS.PROGRESS, JSON.stringify(obj));
  }

  private normalizeRemoteUser(dto: any): DbUser {
    const level = Math.max(1, Number(dto.level ?? 1));
    return {
      id: String(dto.id),
      username: String(dto.username),
      email: String(dto.email).toLowerCase(),
      passwordHash: '',
      name: String(dto.name || dto.username),
      avatarUrl: String(dto.avatarUrl || ''),
      authProvider: dto.authProvider === 'google' ? 'google' : 'local',
      level,
      xp: Number(dto.xp ?? 0),
      xpToNextLevel: Number(dto.xpToNextLevel ?? level * 500),
      streakDays: Number(dto.streakDays ?? 1),
      problemsSolved: Number(dto.problemsSolved ?? 0),
      totalLearningMinutes: Number(dto.totalLearningMinutes ?? 0),
      completionPercentage: Number(dto.completionPercentage ?? 0),
      joinedAt: String(dto.joinedAt || new Date().toISOString().split('T')[0]),
    };
  }

  private upsertLocalUser(user: DbUser): DbUser {
    this.users.set(user.id, user);
    this.saveUsers();
    this.setCurrentUser(user.id);
    return user;
  }

  private isUsernameTakenLocally(username: string): boolean {
    const lower = username.trim().toLowerCase();
    for (const u of this.users.values()) {
      if (u.username.toLowerCase() === lower) {
        return true;
      }
    }
    return false;
  }

  private generateUniqueUsernameLocally(email: string): string {
    let prefix = email.split('@')[0].replace(/[^a-zA-Z0-9._-]/g, '');
    if (prefix.length < 3) {
      prefix = (prefix + 'user').slice(0, 6);
    }
    if (prefix.length > 40) {
      prefix = prefix.slice(0, 40);
    }
    let candidate = prefix;
    let suffix = 1;
    while (this.isUsernameTakenLocally(candidate)) {
      candidate = `${prefix}${suffix}`;
      suffix++;
    }
    return candidate;
  }

  // Check if a username is valid and unique (database first, local fallback)
  public async checkUsernameAvailable(username: string): Promise<{ available: boolean; reason?: string }> {
    const trimmed = username.trim();
    if (!USERNAME_REGEX.test(trimmed)) {
      return {
        available: false,
        reason: "Username must be 3-50 characters (letters, numbers, '.', '_' or '-').",
      };
    }

    const remote = await fetchBackendJson(
      `/api/auth/check-username?username=${encodeURIComponent(trimmed)}`
    );
    if (remote && typeof remote.available === 'boolean') {
      return { available: remote.available, reason: remote.reason || undefined };
    }

    const taken = this.isUsernameTakenLocally(trimmed);
    return {
      available: !taken,
      reason: taken ? `Username "${trimmed}" is already taken.` : undefined,
    };
  }

  // Hydrate full user state (profile, solved problems, submissions, code drafts) from MongoDB
  public async hydrateFromDatabase(userId: string): Promise<DbUser | null> {
    if (!isRemoteDbId(userId)) return this.users.get(userId) || null;
    try {
      const data = await fetchBackendJson(`/api/users/${encodeURIComponent(userId)}`);
      if (!data?.user) return this.users.get(userId) || null;

      const hydratedUser = this.normalizeRemoteUser(data.user);
      this.users.set(hydratedUser.id, hydratedUser);
      this.saveUsers();

      // Hydrate solved problem IDs
      const existingProg = this.getUserProgress(hydratedUser.id);
      if (Array.isArray(data.solvedProblemIds)) {
        existingProg.solvedProblemIds = Array.from(
          new Set([...existingProg.solvedProblemIds, ...data.solvedProblemIds.map(String)])
        );
        this.progress.set(hydratedUser.id, existingProg);
        this.saveProgress();
      }

      // Hydrate bookmarked problem IDs (MongoDB is the source of truth)
      if (Array.isArray(data.bookmarkedProblemIds)) {
        existingProg.bookmarkedProblemIds = data.bookmarkedProblemIds.map(String);
        this.progress.set(hydratedUser.id, existingProg);
        this.saveProgress();
      }

      // Hydrate submissions
      if (Array.isArray(data.submissions)) {
        const otherSubs = this.submissions.filter((s) => s.userId !== hydratedUser.id);
        const remoteSubs: DbSubmission[] = data.submissions.map((s: any) => ({
          id: String(s.id),
          userId: String(s.userId),
          problemId: String(s.problemId),
          problemTitle: String(s.problemTitle || ''),
          language: isProgrammingLanguage(s.language) ? s.language : 'java',
          code: String(s.code || ''),
          status: s.status,
          executionTimeMs: Number(s.executionTimeMs ?? 0),
          memoryMb: s.memoryMb ?? null,
          submittedAt: String(s.submittedAt || ''),
        }));
        this.submissions = [...remoteSubs, ...otherSubs];
        this.saveSubmissions();
      }

      // Hydrate saved code drafts from DB if not already edited locally
      if (data.drafts && typeof data.drafts === 'object') {
        Object.entries(data.drafts as Record<string, string>).forEach(([key, code]) => {
          const [problemId, lang] = key.split('::');
          if (problemId && isProgrammingLanguage(lang)) {
            if (codeDraftService.getCodeDraft(problemId, lang) === null) {
              codeDraftService.saveCodeDraft(problemId, lang, code);
            }
          }
        });
      }

      return hydratedUser;
    } catch {
      return this.users.get(userId) || null;
    }
  }

  // User & Authentication Methods
  public getCurrentUser(): DbUser | null {
    if (!this.currentUserId) return null;
    return this.users.get(this.currentUserId) || null;
  }

  public setCurrentUser(userId: string): DbUser {
    const user = this.users.get(userId);
    if (!user) throw new Error('User not found in database.');
    this.currentUserId = userId;
    localStorage.setItem(STORAGE_KEYS.CURRENT_USER_ID, userId);
    return user;
  }

  public async registerAsync(params: {
    username: string;
    email: string;
    password: string;
    name: string;
    avatarUrl?: string;
  }): Promise<DbUser> {
    const username = params.username.trim();
    if (!USERNAME_REGEX.test(username)) {
      throw new Error("Username must be 3-50 characters (letters, numbers, '.', '_' or '-').");
    }

    const remote = await fetchBackendJson('/api/auth/register', {
      method: 'POST',
      body: JSON.stringify({
        username,
        email: params.email.trim().toLowerCase(),
        password: params.password,
        name: params.name.trim() || username,
      }),
    });

    if (remote?.user) {
      const user = this.normalizeRemoteUser(remote.user);
      this.upsertLocalUser(user);
      return user;
    }

    return this.register(params);
  }

  public register(params: {
    username: string;
    email: string;
    password: string;
    name: string;
    avatarUrl?: string;
  }): DbUser {
    const trimmedUsername = params.username.trim();
    const trimmedEmail = params.email.trim().toLowerCase();

    if (!USERNAME_REGEX.test(trimmedUsername)) {
      throw new Error("Username must be 3-50 characters (letters, numbers, '.', '_' or '-').");
    }

    for (const u of this.users.values()) {
      if (u.username.toLowerCase() === trimmedUsername.toLowerCase()) {
        throw new Error(`Username "${trimmedUsername}" is already taken. Please choose a unique username.`);
      }
      if (u.email.toLowerCase() === trimmedEmail) {
        throw new Error(`Email "${trimmedEmail}" is already registered.`);
      }
    }

    const newUser: DbUser = {
      id: `usr_${Date.now()}_${Math.random().toString(36).substring(2, 7)}`,
      username: trimmedUsername,
      email: trimmedEmail,
      passwordHash: btoa(params.password),
      name: params.name.trim() || trimmedUsername,
      avatarUrl:
        params.avatarUrl ||
        `https://api.dicebear.com/7.x/bottts/svg?seed=${encodeURIComponent(trimmedUsername)}`,
      authProvider: 'local',
      level: 1,
      xp: 0,
      xpToNextLevel: 500,
      streakDays: 1,
      problemsSolved: 0,
      totalLearningMinutes: 0,
      completionPercentage: 0,
      joinedAt: new Date().toISOString().split('T')[0],
    };

    this.users.set(newUser.id, newUser);
    this.saveUsers();

    const initProg: DbUserProgress = {
      userId: newUser.id,
      solvedProblemIds: [],
      completedTopicIds: [],
      bookmarkedProblemIds: [],
      unlockedBadgeIds: ['badge_first_spark'],
      notes: {},
    };
    this.progress.set(newUser.id, initProg);
    this.saveProgress();

    this.setCurrentUser(newUser.id);
    return newUser;
  }

  public async loginAsync(usernameOrEmail: string, password: string): Promise<DbUser> {
    const remote = await fetchBackendJson('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify({
        username: usernameOrEmail.trim(),
        password,
      }),
    });

    if (remote?.user) {
      const user = this.normalizeRemoteUser(remote.user);
      this.upsertLocalUser(user);
      await this.hydrateFromDatabase(user.id);
      return this.users.get(user.id) || user;
    }

    return this.login(usernameOrEmail, password);
  }

  public login(usernameOrEmail: string, password: string): DbUser {
    const query = usernameOrEmail.trim().toLowerCase();
    const encodedPass = btoa(password);

    for (const u of this.users.values()) {
      if (
        (u.username.toLowerCase() === query || u.email.toLowerCase() === query) &&
        u.passwordHash === encodedPass
      ) {
        this.setCurrentUser(u.id);
        return u;
      }
    }

    throw new Error('Invalid username/email or password.');
  }

  /**
   * Restores a returning user's session from the server's HttpOnly cookie (/api/auth/me).
   */
  public async restoreSessionFromServer(): Promise<DbUser | null> {
    try {
      const data = await fetchBackendJson('/api/auth/me');
      if (data?.authenticated && data?.user) {
        const user = this.normalizeRemoteUser(data.user);
        this.upsertLocalUser(user);
        await this.hydrateFromDatabase(user.id);
        return this.users.get(user.id) || user;
      }
      return this.getCurrentUser();
    } catch {
      // 401 when no valid cookie exists -> stay guest if no local session
      return this.getCurrentUser();
    }
  }

  /**
   * Sends the raw Google Identity Services (GIS) ID token JWT directly to the backend
   * for cryptographic verification (signature, aud, iss, exp) and HttpOnly session cookie issuance.
   * Never trusts or decodes the token on the client.
   */
  public async loginWithGoogleIdTokenAsync(credential: string): Promise<DbUser> {
    const remote = await fetchBackendJson('/api/auth/google', {
      method: 'POST',
      body: JSON.stringify({ credential }),
    });

    if (!remote?.user) {
      throw new Error(
        'Backend server is not reachable on /api/auth/google. Start the Express + MongoDB backend (or Docker stack) so the Google ID token can be verified securely on the server.'
      );
    }

    const user = this.normalizeRemoteUser(remote.user);
    this.upsertLocalUser(user);
    await this.hydrateFromDatabase(user.id);
    return this.users.get(user.id) || user;
  }

  public async loginWithGoogleAsync(params: {
    email: string;
    name: string;
    username?: string;
    avatarUrl?: string;
    googleId?: string;
  }): Promise<DbUser> {
    const remote = await fetchBackendJson('/api/auth/google', {
      method: 'POST',
      body: JSON.stringify({
        email: params.email.trim().toLowerCase(),
        name: params.name.trim(),
        username: params.username?.trim() || '',
        avatarUrl: params.avatarUrl || '',
      }),
    });

    if (remote?.user) {
      const user = this.normalizeRemoteUser(remote.user);
      this.upsertLocalUser(user);
      await this.hydrateFromDatabase(user.id);
      return this.users.get(user.id) || user;
    }

    return this.loginWithGoogle(params);
  }

  public loginWithGoogle(params: {
    email: string;
    name: string;
    username?: string;
    avatarUrl?: string;
    googleId?: string;
  }): DbUser {
    const normalizedEmail = params.email.trim().toLowerCase();
    if (!normalizedEmail || !normalizedEmail.includes('@')) {
      throw new Error('Please enter a valid Google email address.');
    }

    // Reuse existing account for this email if already registered
    for (const existing of this.users.values()) {
      if (existing.email.toLowerCase() === normalizedEmail) {
        const updated: DbUser = {
          ...existing,
          name: params.name.trim() || existing.name,
          avatarUrl: params.avatarUrl || existing.avatarUrl,
          authProvider: 'google',
        };
        this.users.set(updated.id, updated);
        this.saveUsers();
        this.setCurrentUser(updated.id);
        return updated;
      }
    }

    let uniqueUsername: string;
    const requested = params.username?.trim() || '';
    if (requested) {
      if (!USERNAME_REGEX.test(requested)) {
        throw new Error("Username must be 3-50 characters (letters, numbers, '.', '_' or '-').");
      }
      if (this.isUsernameTakenLocally(requested)) {
        throw new Error(`Username "${requested}" is already taken. Please choose a unique username.`);
      }
      uniqueUsername = requested;
    } else {
      uniqueUsername = this.generateUniqueUsernameLocally(normalizedEmail);
    }

    const displayName = params.name.trim() || uniqueUsername;
    const avatar =
      params.avatarUrl ||
      `https://ui-avatars.com/api/?name=${encodeURIComponent(displayName)}&background=4285F4&color=ffffff&bold=true`;

    const newUser: DbUser = {
      id: params.googleId ? `google_${params.googleId}` : `google_${Date.now()}_${Math.random().toString(36).substring(2, 7)}`,
      username: uniqueUsername,
      email: normalizedEmail,
      passwordHash: '',
      name: displayName,
      avatarUrl: avatar,
      authProvider: 'google',
      level: 1,
      xp: 0,
      xpToNextLevel: 500,
      streakDays: 1,
      problemsSolved: 0,
      totalLearningMinutes: 0,
      completionPercentage: 0,
      joinedAt: new Date().toISOString().split('T')[0],
    };

    this.users.set(newUser.id, newUser);
    this.saveUsers();

    const initProg: DbUserProgress = {
      userId: newUser.id,
      solvedProblemIds: [],
      completedTopicIds: [],
      bookmarkedProblemIds: [],
      unlockedBadgeIds: ['badge_first_spark'],
      notes: {},
    };
    this.progress.set(newUser.id, initProg);
    this.saveProgress();

    this.setCurrentUser(newUser.id);
    return newUser;
  }

  public logout() {
    this.currentUserId = null;
    localStorage.removeItem(STORAGE_KEYS.CURRENT_USER_ID);
    void fetchBackendJson('/api/auth/logout', { method: 'POST' }).catch(() => {});
  }

  public getAllUsers(): DbUser[] {
    return Array.from(this.users.values());
  }

  public async getLeaderboard(): Promise<DbLeaderboardUser[]> {
    const data = await fetchBackendJson('/api/leaderboard');
    if (!Array.isArray(data?.users)) {
      throw new Error('Unable to load the leaderboard. Please try again.');
    }
    return data.users;
  }

  public async toggleBookmark(
    userId: string,
    problemId: string
  ): Promise<{ bookmarkedProblemIds: string[]; bookmarked: boolean }> {
    const data = await fetchBackendJson(`/api/users/${encodeURIComponent(userId)}/bookmarks`, {
      method: 'POST',
      body: JSON.stringify({ problemId }),
    });
    if (!Array.isArray(data?.bookmarkedProblemIds) || typeof data.bookmarked !== 'boolean') {
      throw new Error('Unable to update the bookmark. Please try again.');
    }
    const prog = this.getUserProgress(userId);
    prog.bookmarkedProblemIds = data.bookmarkedProblemIds.map(String);
    this.saveProgress();
    return {
      bookmarkedProblemIds: data.bookmarkedProblemIds,
      bookmarked: data.bookmarked,
    };
  }

  public updateUser(updatedUser: DbUser) {
    this.users.set(updatedUser.id, updatedUser);
    this.saveUsers();

    if (isRemoteDbId(updatedUser.id)) {
      void fetchBackendJson(`/api/users/${encodeURIComponent(updatedUser.id)}/profile`, {
        method: 'PUT',
        body: JSON.stringify({
          level: updatedUser.level,
          xp: updatedUser.xp,
          streakDays: updatedUser.streakDays,
          problemsSolved: updatedUser.problemsSolved,
          totalLearningMinutes: updatedUser.totalLearningMinutes,
          completionPercentage: updatedUser.completionPercentage,
        }),
      }).catch(() => {});
    }
  }

  // Progress Methods
  public getUserProgress(userId: string): DbUserProgress {
    let p = this.progress.get(userId);
    if (!p) {
      p = {
        userId,
        solvedProblemIds: [],
        completedTopicIds: [],
        bookmarkedProblemIds: [],
        unlockedBadgeIds: [],
        notes: {},
      };
      this.progress.set(userId, p);
      this.saveProgress();
    }
    return p;
  }

  public recordProblemSolved(userId: string, problemId: string, xpEarned: number) {
    const prog = this.getUserProgress(userId);
    if (!prog.solvedProblemIds.includes(problemId)) {
      prog.solvedProblemIds.push(problemId);
      this.saveProgress();

      const user = this.users.get(userId);
      if (user) {
        user.problemsSolved += 1;
        user.xp += xpEarned;
        user.totalLearningMinutes += 15;
        const nextLevel = Math.floor(user.xp / 500) + 1;
        user.level = nextLevel;
        user.xpToNextLevel = nextLevel * 500;
        this.users.set(user.id, user);
        this.saveUsers();
      }
    }

    if (isRemoteDbId(userId)) {
      void fetchBackendJson(`/api/users/${encodeURIComponent(userId)}/solved`, {
        method: 'POST',
        body: JSON.stringify({ problemId, xpEarned }),
      }).catch(() => {});
    }
  }

  public saveSubmission(submission: Omit<DbSubmission, 'id' | 'submittedAt'>): DbSubmission {
    const fullSub: DbSubmission = {
      ...submission,
      id: `sub_${Date.now()}_${Math.random().toString(36).substring(2, 6)}`,
      submittedAt: new Date().toISOString(),
    };
    this.submissions.unshift(fullSub);
    this.saveSubmissions();

    if (isRemoteDbId(submission.userId)) {
      void fetchBackendJson(`/api/users/${encodeURIComponent(submission.userId)}/submissions`, {
        method: 'POST',
        body: JSON.stringify({
          problemId: submission.problemId,
          problemTitle: submission.problemTitle,
          language: submission.language,
          code: submission.code,
          status: submission.status,
          executionTimeMs: submission.executionTimeMs,
          memoryMb: submission.memoryMb,
        }),
      }).catch(() => {});
    }

    return fullSub;
  }

  public syncCodeDraft(userId: string | null | undefined, problemId: string, language: ProgrammingLanguage, code: string) {
    if (!userId || !isRemoteDbId(userId)) return;
    const timerKey = `${userId}::${problemId}::${language}`;
    const existingTimer = this.draftSyncTimers.get(timerKey);
    if (existingTimer) clearTimeout(existingTimer);

    const timer = setTimeout(() => {
      this.draftSyncTimers.delete(timerKey);
      void fetchBackendJson(`/api/users/${encodeURIComponent(userId)}/drafts`, {
        method: 'PUT',
        body: JSON.stringify({ problemId, language, code }),
      }).catch(() => {});
    }, 600);
    this.draftSyncTimers.set(timerKey, timer);
  }

  public deleteCodeDraft(userId: string | null | undefined, problemId: string, language: ProgrammingLanguage) {
    if (!userId || !isRemoteDbId(userId)) return;
    void fetchBackendJson(
      `/api/users/${encodeURIComponent(userId)}/drafts?problemId=${encodeURIComponent(problemId)}&language=${encodeURIComponent(language)}`,
      { method: 'DELETE' }
    ).catch(() => {});
  }

  public getSubmissionsForUser(userId: string): DbSubmission[] {
    return this.submissions.filter((s) => s.userId === userId);
  }
}

export const dbService = new DatabaseService();
