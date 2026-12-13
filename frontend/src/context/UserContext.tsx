import React, { createContext, useContext, useState, useRef, useCallback, useEffect } from 'react';
import { AchievementBadge, DailyChallenge } from '../types/user';
import { dbService, DbUser } from '../services/databaseService';

export interface AuthModalOptions {
  reason?: string;
  onSuccess?: (user: DbUser) => void;
}

interface UserContextType {
  user: DbUser | null;
  isLoggedIn: boolean;
  achievements: AchievementBadge[];
  dailyChallenge: DailyChallenge;
  allRegisteredUsers: DbUser[];
  isAuthModalOpen: boolean;
  authPromptReason: string | null;
  openAuthModal: (options?: AuthModalOptions) => void;
  closeAuthModal: () => void;
  awardXp: (amount: number, reason: string) => void;
  recordTopicCompletion: (topicId: string) => void;
  recordProblemSolved: (problemId: string, xpEarned: number) => void;
  completeDailyChallenge: () => void;
  loginWithGoogleIdToken: (credential: string) => Promise<DbUser>;
  loginWithGoogle: (params: {
    email: string;
    name: string;
    username?: string;
    avatarUrl?: string;
    googleId?: string;
  }) => Promise<DbUser>;
  login: (usernameOrEmail: string, pass: string) => Promise<DbUser>;
  register: (params: {
    username: string;
    email: string;
    password: string;
    name: string;
    avatarUrl?: string;
  }) => Promise<DbUser>;
  logout: () => void;
  switchUser: (userId: string) => Promise<void>;
}

const initialBadges: AchievementBadge[] = [
  {
    id: 'badge_first_spark',
    title: 'First Spark',
    description: 'Visualized your first algorithm',
    icon: 'Sparkles',
    category: 'MASTERY',
    unlockedAt: '2026-01-11',
    progressPercent: 100,
  },
  {
    id: 'badge_week_streak',
    title: 'Relentless Flow',
    description: 'Maintained a 7-day learning streak',
    icon: 'Flame',
    category: 'STREAK',
    unlockedAt: null,
    progressPercent: 15,
  },
  {
    id: 'badge_binary_master',
    title: 'Logarithmic Thinker',
    description: 'Completed all Binary Search interactive challenges',
    icon: 'Target',
    category: 'MASTERY',
    unlockedAt: null,
    progressPercent: 0,
  },
  {
    id: 'badge_sorter',
    title: 'Sorting Sensei',
    description: 'Dry-run 5 different sorting algorithms',
    icon: 'Layers',
    category: 'PRACTICE',
    unlockedAt: null,
    progressPercent: 0,
  },
  {
    id: 'badge_predictor',
    title: 'Oracle Mind',
    description: 'Get 10 predictions correct in Predict Mode',
    icon: 'HelpCircle',
    category: 'SPEED',
    unlockedAt: null,
    progressPercent: 0,
  },
];

const initialDailyChallenge: DailyChallenge = {
  id: 'dc_today',
  date: new Date().toISOString().split('T')[0],
  title: 'Binary Search Edge Condition',
  algorithmId: 'binary-search',
  difficulty: 'Easy',
  rewardXp: 50,
  isCompleted: false,
  question: 'Observe what happens when target is larger than all elements in the array.',
};

const UserContext = createContext<UserContextType | undefined>(undefined);

export const UserProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [currentUser, setCurrentUser] = useState<DbUser | null>(() => dbService.getCurrentUser());
  const [allRegisteredUsers, setAllRegisteredUsers] = useState<DbUser[]>(() => dbService.getAllUsers());
  const [achievements] = useState<AchievementBadge[]>(initialBadges);
  const [dailyChallenge, setDailyChallenge] = useState<DailyChallenge>(initialDailyChallenge);

  const [isAuthModalOpen, setIsAuthModalOpen] = useState<boolean>(false);
  const [authPromptReason, setAuthPromptReason] = useState<string | null>(null);
  const onAuthSuccessRef = useRef<((user: DbUser) => void) | null>(null);

  // Restore returning user session from HttpOnly cookie (/api/auth/me) or hydrate DB state on mount
  useEffect(() => {
    let mounted = true;
    void dbService.restoreSessionFromServer().then((restored) => {
      if (mounted && restored) {
        setCurrentUser({ ...restored });
        setAllRegisteredUsers(dbService.getAllUsers());
      }
    });
    return () => {
      mounted = false;
    };
  }, []);

  const openAuthModal = useCallback((options?: AuthModalOptions) => {
    setAuthPromptReason(options?.reason ?? null);
    onAuthSuccessRef.current = options?.onSuccess ?? null;
    setIsAuthModalOpen(true);
  }, []);

  const closeAuthModal = useCallback(() => {
    setIsAuthModalOpen(false);
    setAuthPromptReason(null);
    onAuthSuccessRef.current = null;
  }, []);

  const completeAuthFlow = useCallback((loggedInUser: DbUser) => {
    const callback = onAuthSuccessRef.current;
    onAuthSuccessRef.current = null;
    setIsAuthModalOpen(false);
    setAuthPromptReason(null);
    if (callback) {
      setTimeout(() => callback(loggedInUser), 0);
    }
  }, []);

  const syncUserFromDb = () => {
    const u = dbService.getCurrentUser();
    setCurrentUser(u ? { ...u } : null);
    setAllRegisteredUsers(dbService.getAllUsers());
  };

  const loginWithGoogleIdToken = async (credential: string): Promise<DbUser> => {
    const loggedIn = await dbService.loginWithGoogleIdTokenAsync(credential);
    setCurrentUser({ ...loggedIn });
    setAllRegisteredUsers(dbService.getAllUsers());
    completeAuthFlow(loggedIn);
    return loggedIn;
  };

  const loginWithGoogle = async (params: {
    email: string;
    name: string;
    username?: string;
    avatarUrl?: string;
    googleId?: string;
  }): Promise<DbUser> => {
    const loggedIn = await dbService.loginWithGoogleAsync(params);
    setCurrentUser({ ...loggedIn });
    setAllRegisteredUsers(dbService.getAllUsers());
    completeAuthFlow(loggedIn);
    return loggedIn;
  };

  const login = async (usernameOrEmail: string, pass: string): Promise<DbUser> => {
    const loggedIn = await dbService.loginAsync(usernameOrEmail, pass);
    setCurrentUser({ ...loggedIn });
    setAllRegisteredUsers(dbService.getAllUsers());
    completeAuthFlow(loggedIn);
    return loggedIn;
  };

  const register = async (params: {
    username: string;
    email: string;
    password: string;
    name: string;
    avatarUrl?: string;
  }): Promise<DbUser> => {
    const registered = await dbService.registerAsync(params);
    setCurrentUser({ ...registered });
    setAllRegisteredUsers(dbService.getAllUsers());
    completeAuthFlow(registered);
    return registered;
  };

  const logout = () => {
    // Prevent GIS from immediately auto-re-selecting the previous Google account
    (window as any).google?.accounts?.id?.disableAutoSelect?.();
    dbService.logout();
    setCurrentUser(null);
    setAllRegisteredUsers(dbService.getAllUsers());
  };

  const switchUser = async (userId: string): Promise<void> => {
    const switched = dbService.setCurrentUser(userId);
    const hydrated = await dbService.hydrateFromDatabase(switched.id);
    const active = hydrated || switched;
    setCurrentUser({ ...active });
    setAllRegisteredUsers(dbService.getAllUsers());
    completeAuthFlow(active);
  };

  const awardXp = (amount: number, _reason: string) => {
    if (!currentUser) return;
    const u = { ...currentUser };
    u.xp += amount;
    const nextLevel = Math.floor(u.xp / 500) + 1;
    u.level = nextLevel;
    u.xpToNextLevel = nextLevel * 500;
    dbService.updateUser(u);
    setCurrentUser(u);
    setAllRegisteredUsers(dbService.getAllUsers());
  };

  const recordTopicCompletion = (topicId: string) => {
    if (!currentUser) return;
    const u = { ...currentUser };
    u.xp += 100;
    const nextLevel = Math.floor(u.xp / 500) + 1;
    u.level = nextLevel;
    u.xpToNextLevel = nextLevel * 500;
    u.completionPercentage = Math.min(100, u.completionPercentage + 3);
    u.totalLearningMinutes += 25;
    dbService.updateUser(u);
    setCurrentUser(u);
    setAllRegisteredUsers(dbService.getAllUsers());
    void topicId;
  };

  const recordProblemSolved = (problemId: string, xpEarned: number) => {
    const active = dbService.getCurrentUser();
    if (!active) return;
    dbService.recordProblemSolved(active.id, problemId, xpEarned);
    syncUserFromDb();
  };

  const completeDailyChallenge = () => {
    if (!dailyChallenge.isCompleted) {
      setDailyChallenge((prev) => ({ ...prev, isCompleted: true }));
      if (currentUser) {
        awardXp(dailyChallenge.rewardXp, 'Completed Daily Challenge');
      }
    }
  };

  return (
    <UserContext.Provider
      value={{
        user: currentUser,
        isLoggedIn: !!currentUser,
        achievements,
        dailyChallenge,
        allRegisteredUsers,
        isAuthModalOpen,
        authPromptReason,
        openAuthModal,
        closeAuthModal,
        awardXp,
        recordTopicCompletion,
        recordProblemSolved,
        completeDailyChallenge,
        loginWithGoogleIdToken,
        loginWithGoogle,
        login,
        register,
        logout,
        switchUser,
      }}
    >
      {children}
    </UserContext.Provider>
  );
};

export const useUser = () => {
  const context = useContext(UserContext);
  if (!context) throw new Error('useUser must be used within UserProvider');
  return context;
};
