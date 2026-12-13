import React, { useCallback, useEffect, useState } from 'react';
import { AlertCircle, Flame, RefreshCw, Trophy } from 'lucide-react';
import { dbService, type DbLeaderboardUser } from '../../services/databaseService';

export const LeaderboardCard: React.FC = () => {
  const [users, setUsers] = useState<DbLeaderboardUser[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const loadLeaderboard = useCallback(async () => {
    setIsLoading(true);
    setError(null);
    try {
      setUsers(await dbService.getLeaderboard());
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unable to load the leaderboard. Please try again.');
    } finally {
      setIsLoading(false);
    }
  }, []);

  useEffect(() => {
    void loadLeaderboard();
  }, [loadLeaderboard]);

  return (
    <section
      aria-labelledby="leaderboard-heading"
      className="p-6 rounded-3xl bg-white dark:bg-zinc-900 border border-zinc-200/80 dark:border-zinc-800/80 shadow-apple-sm"
    >
      <div className="flex items-center justify-between gap-4 mb-5">
        <div>
          <div className="flex items-center gap-2">
            <Trophy className="w-5 h-5 text-amber-500" aria-hidden="true" />
            <h2 id="leaderboard-heading" className="text-base font-bold text-zinc-900 dark:text-white">
              Leaderboard
            </h2>
          </div>
          <p className="text-xs text-zinc-500 dark:text-zinc-400 mt-1">
            Top learners ranked by XP and problems solved.
          </p>
        </div>
        {error && (
          <button
            type="button"
            onClick={() => void loadLeaderboard()}
            disabled={isLoading}
            className="inline-flex items-center gap-1.5 px-3 py-2 rounded-full text-xs font-semibold text-blue-600 dark:text-blue-400 hover:bg-blue-50 dark:hover:bg-zinc-800 disabled:opacity-50 transition-colors"
          >
            <RefreshCw className="w-3.5 h-3.5" aria-hidden="true" />
            Retry
          </button>
        )}
      </div>

      {isLoading ? (
        <p role="status" className="py-8 text-center text-sm text-zinc-500 dark:text-zinc-400">
          Loading leaderboard…
        </p>
      ) : error ? (
        <div role="alert" className="flex items-center justify-center gap-2 py-8 text-sm text-red-600 dark:text-red-400">
          <AlertCircle className="w-4 h-4 flex-shrink-0" aria-hidden="true" />
          <span>{error}</span>
        </div>
      ) : users.length === 0 ? (
        <p className="py-8 text-center text-sm text-zinc-500 dark:text-zinc-400">
          No learners on the leaderboard yet.
        </p>
      ) : (
        <ol className="divide-y divide-zinc-100 dark:divide-zinc-800">
          {users.map((user, index) => (
            <li key={user.id} className="flex items-center gap-3 py-3 first:pt-0 last:pb-0">
              <span className="w-7 text-center text-xs font-bold text-zinc-400 dark:text-zinc-500">
                {index + 1}
              </span>
              {user.avatarUrl ? (
                <img
                  src={user.avatarUrl}
                  alt=""
                  className="w-10 h-10 rounded-xl object-cover bg-zinc-100 dark:bg-zinc-800"
                />
              ) : (
                <div
                  aria-hidden="true"
                  className="w-10 h-10 rounded-xl bg-blue-500/10 text-blue-600 dark:text-blue-400 flex items-center justify-center text-sm font-bold"
                >
                  {user.name.charAt(0).toUpperCase()}
                </div>
              )}
              <div className="min-w-0 flex-1">
                <p className="truncate text-sm font-semibold text-zinc-900 dark:text-white">{user.name}</p>
                <p className="truncate text-xs text-zinc-500 dark:text-zinc-400">@{user.username}</p>
              </div>
              <div className="text-right">
                <p className="text-sm font-bold text-zinc-900 dark:text-white">{user.xp.toLocaleString()} XP</p>
                <p className="flex items-center justify-end gap-1 text-[11px] text-zinc-500 dark:text-zinc-400">
                  <span>{user.problemsSolved} solved</span>
                  <span aria-hidden="true">·</span>
                  <Flame className="w-3 h-3 text-amber-500" aria-hidden="true" />
                  <span>{user.streakDays}</span>
                </p>
              </div>
            </li>
          ))}
        </ol>
      )}
    </section>
  );
};
