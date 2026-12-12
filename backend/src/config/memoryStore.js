import crypto from 'node:crypto';
import { User } from '../models/User.js';
import { Submission } from '../models/Submission.js';

let fallbackActive = false;

const usersById = new Map();
const submissionsList = [];

function newObjectId() {
  return crypto.randomBytes(12).toString('hex');
}

function makeUserRecord(data) {
  const now = new Date();
  const level = Math.max(1, Number(data.level ?? 1));
  const record = {
    _id: String(data._id || newObjectId()),
    username: String(data.username),
    usernameLower: String(data.usernameLower || data.username).toLowerCase(),
    email: String(data.email).toLowerCase(),
    passwordHash: String(data.passwordHash || ''),
    googleId: data.googleId || undefined,
    authProvider: data.authProvider === 'google' ? 'google' : 'local',
    name: String(data.name || data.username),
    avatarUrl: String(data.avatarUrl || ''),
    level,
    xp: Number(data.xp ?? 0),
    xpToNextLevel: Number(data.xpToNextLevel ?? level * 500),
    streakDays: Number(data.streakDays ?? 1),
    problemsSolved: Number(data.problemsSolved ?? 0),
    totalLearningMinutes: Number(data.totalLearningMinutes ?? 0),
    completionPercentage: Number(data.completionPercentage ?? 0),
    solvedProblemIds: Array.isArray(data.solvedProblemIds) ? [...data.solvedProblemIds] : [],
    bookmarkedProblemIds: Array.isArray(data.bookmarkedProblemIds) ? [...data.bookmarkedProblemIds] : [],
    codeDrafts: data.codeDrafts instanceof Map ? data.codeDrafts : new Map(Object.entries(data.codeDrafts || {})),
    createdAt: data.createdAt instanceof Date ? data.createdAt : now,
    updatedAt: now,
    async save() {
      this.updatedAt = new Date();
      usersById.set(String(this._id), this);
      return this;
    },
    toClientDTO() {
      return {
        id: String(this._id),
        username: this.username,
        email: this.email,
        name: this.name,
        avatarUrl: this.avatarUrl || '',
        authProvider: this.authProvider || 'local',
        level: this.level,
        xp: this.xp,
        xpToNextLevel: this.xpToNextLevel,
        streakDays: this.streakDays,
        problemsSolved: this.problemsSolved,
        totalLearningMinutes: this.totalLearningMinutes,
        completionPercentage: this.completionPercentage,
        joinedAt: this.createdAt
          ? this.createdAt.toISOString().split('T')[0]
          : new Date().toISOString().split('T')[0],
      };
    },
  };
  return record;
}

function makeSubmissionRecord(data) {
  const now = new Date();
  return {
    _id: String(data._id || newObjectId()),
    userId: String(data.userId),
    problemId: String(data.problemId),
    problemTitle: String(data.problemTitle || ''),
    language: [
      'java', 'python', 'cpp', 'c', 'javascript', 'typescript', 'go',
      'rust', 'csharp', 'kotlin', 'swift', 'ruby', 'php',
    ].includes(data.language)
      ? data.language
      : 'java',
    code: String(data.code),
    status: data.status,
    executionTimeMs: Number(data.executionTimeMs ?? 0),
    memoryMb: data.memoryMb ?? null,
    createdAt: data.createdAt instanceof Date ? data.createdAt : now,
    toClientDTO() {
      return {
        id: String(this._id),
        userId: String(this.userId),
        problemId: this.problemId,
        problemTitle: this.problemTitle,
        language: this.language,
        code: this.code,
        status: this.status,
        executionTimeMs: this.executionTimeMs,
        memoryMb: this.memoryMb,
        submittedAt: this.createdAt ? this.createdAt.toISOString() : new Date().toISOString(),
      };
    },
  };
}

function matchesFilter(doc, filter) {
  if (!filter || typeof filter !== 'object') return true;
  for (const [key, value] of Object.entries(filter)) {
    if (key === '$or' && Array.isArray(value)) {
      if (!value.some((sub) => matchesFilter(doc, sub))) return false;
      continue;
    }
    if (String(doc[key] ?? '') !== String(value ?? '')) {
      return false;
    }
  }
  return true;
}

function createQueryChain(items) {
  let list = [...items];
  const chain = {
    sort(spec) {
      if (spec && typeof spec === 'object') {
        const entries = Object.entries(spec);
        list.sort((a, b) => {
          for (const [field, dir] of entries) {
            const av = a[field] instanceof Date ? a[field].getTime() : a[field] ?? 0;
            const bv = b[field] instanceof Date ? b[field].getTime() : b[field] ?? 0;
            if (av !== bv) {
              return (av < bv ? -1 : 1) * (dir < 0 ? -1 : 1);
            }
          }
          return 0;
        });
      }
      return chain;
    },
    limit(n) {
      if (typeof n === 'number' && n >= 0) {
        list = list.slice(0, n);
      }
      return chain;
    },
    select() {
      return chain;
    },
    then(resolve, reject) {
      return Promise.resolve(list).then(resolve, reject);
    },
    catch(reject) {
      return Promise.resolve(list).catch(reject);
    },
  };
  return chain;
}

function seedSampleLeaderboardUsers() {
  if (usersById.size > 0) return;
  const seeds = [
    {
      _id: '65a1b2c3d4e5f60000000001',
      username: 'maya.lin',
      email: 'maya.lin@example.com',
      name: 'Maya Lin',
      level: 5,
      xp: 2350,
      problemsSolved: 42,
      streakDays: 14,
      totalLearningMinutes: 630,
      completionPercentage: 48,
    },
    {
      _id: '65a1b2c3d4e5f60000000002',
      username: 'arjun.patel',
      email: 'arjun.patel@example.com',
      name: 'Arjun Patel',
      level: 4,
      xp: 1840,
      problemsSolved: 31,
      streakDays: 9,
      totalLearningMinutes: 465,
      completionPercentage: 36,
    },
    {
      _id: '65a1b2c3d4e5f60000000003',
      username: 'elena.vance',
      email: 'elena.vance@example.com',
      name: 'Elena Vance',
      level: 3,
      xp: 1290,
      problemsSolved: 22,
      streakDays: 6,
      totalLearningMinutes: 330,
      completionPercentage: 25,
    },
  ];
  for (const seed of seeds) {
    const rec = makeUserRecord(seed);
    usersById.set(rec._id, rec);
  }
}

export function isInMemoryFallbackActive() {
  return fallbackActive;
}

export function enableInMemoryFallback() {
  if (fallbackActive) return;
  fallbackActive = true;
  seedSampleLeaderboardUsers();

  User.exists = async (filter) => {
    for (const user of usersById.values()) {
      if (matchesFilter(user, filter)) return { _id: user._id };
    }
    return null;
  };

  User.findOne = async (filter) => {
    for (const user of usersById.values()) {
      if (matchesFilter(user, filter)) return user;
    }
    return null;
  };

  User.findById = async (id) => {
    return usersById.get(String(id)) || null;
  };

  User.create = async (data) => {
    const record = makeUserRecord(data);
    usersById.set(record._id, record);
    return record;
  };

  User.findByIdAndUpdate = async (id, update) => {
    const user = usersById.get(String(id));
    if (!user) return null;
    const setFields = update?.$set || update || {};
    Object.assign(user, setFields);
    user.updatedAt = new Date();
    return user;
  };

  User.find = (filter = {}) => {
    const matched = Array.from(usersById.values()).filter((u) => matchesFilter(u, filter));
    return createQueryChain(matched);
  };

  Submission.create = async (data) => {
    const record = makeSubmissionRecord(data);
    submissionsList.unshift(record);
    return record;
  };

  Submission.find = (filter = {}) => {
    const matched = submissionsList.filter((s) => matchesFilter(s, filter));
    return createQueryChain(matched);
  };
}
