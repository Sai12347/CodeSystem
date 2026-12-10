import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

const createMemoryStorage = () => {
  const store = new Map<string, string>();
  return {
    getItem: (key: string) => store.get(key) ?? null,
    setItem: (key: string, value: string) => store.set(key, String(value)),
    removeItem: (key: string) => store.delete(key),
  };
};

describe('databaseService leaderboard and bookmark methods', () => {
  beforeEach(() => {
    vi.stubGlobal('localStorage', createMemoryStorage());
  });

  afterEach(() => {
    vi.unstubAllGlobals();
    vi.resetModules();
  });

  it('gets leaderboard users from the API', async () => {
    const users = [
      {
        id: 'user-1',
        username: 'learner',
        name: 'Learner',
        avatarUrl: '',
        level: 2,
        xp: 750,
        problemsSolved: 4,
        streakDays: 3,
      },
    ];
    const fetchMock = vi.fn().mockResolvedValue(
      new Response(JSON.stringify({ users }), {
        status: 200,
        headers: { 'Content-Type': 'application/json' },
      })
    );
    vi.stubGlobal('fetch', fetchMock);
    const { dbService } = await import('../services/databaseService');

    await expect(dbService.getLeaderboard()).resolves.toEqual(users);
    expect(fetchMock).toHaveBeenCalledWith(
      '/api/leaderboard',
      expect.objectContaining({ credentials: 'include' })
    );
  });

  it('posts bookmark toggles and returns the updated state', async () => {
    const result = { bookmarkedProblemIds: ['arrays'], bookmarked: true };
    const fetchMock = vi.fn().mockResolvedValue(
      new Response(JSON.stringify(result), {
        status: 200,
        headers: { 'Content-Type': 'application/json' },
      })
    );
    vi.stubGlobal('fetch', fetchMock);
    const { dbService } = await import('../services/databaseService');

    await expect(dbService.toggleBookmark('user/1', 'arrays')).resolves.toEqual(result);
    expect(fetchMock).toHaveBeenCalledWith(
      '/api/users/user%2F1/bookmarks',
      expect.objectContaining({
        method: 'POST',
        body: JSON.stringify({ problemId: 'arrays' }),
        credentials: 'include',
      })
    );
  });
});
