import { describe, it, expect, beforeEach } from 'vitest';
import { codeDraftService } from '../services/codeDraftService';

// Minimal localStorage shim for Node Vitest environment
const createMemoryStorage = () => {
  const store = new Map<string, string>();
  return {
    getItem: (key: string) => (store.has(key) ? store.get(key)! : null),
    setItem: (key: string, value: string) => {
      store.set(key, String(value));
    },
    removeItem: (key: string) => {
      store.delete(key);
    },
    clear: () => {
      store.clear();
    },
  };
};

describe('Auth (no default user + Google login) and Compiler Draft Persistence', () => {
  beforeEach(() => {
    (globalThis as any).localStorage = createMemoryStorage();
  });

  it('persists typed compiler code across reloads and isolates by problem and language', () => {
    const javaDraft = '// custom user java code\nclass Solution { int x = 42; }';
    const pythonDraft = '# custom user python code\nclass Solution:\n    pass';

    codeDraftService.saveCodeDraft('arrays_q_1', 'java', javaDraft);
    codeDraftService.saveCodeDraft('arrays_q_1', 'python', pythonDraft);

    expect(codeDraftService.getCodeDraft('arrays_q_1', 'java')).toBe(javaDraft);
    expect(codeDraftService.getCodeDraft('arrays_q_1', 'python')).toBe(pythonDraft);
    expect(codeDraftService.getCodeDraft('arrays_q_2', 'java')).toBeNull();

    codeDraftService.clearCodeDraft('arrays_q_1', 'java');
    expect(codeDraftService.getCodeDraft('arrays_q_1', 'java')).toBeNull();
    expect(codeDraftService.getCodeDraft('arrays_q_1', 'python')).toBe(pythonDraft);
  });

  it('does not seed a default user and supports Google sign-in and sign-out', async () => {
    // Seed legacy default user in storage before importing databaseService
    localStorage.setItem(
      'codesystem_db_users',
      JSON.stringify([{ id: 'usr_alex_rivera', username: 'alex_code', email: 'alex@example.com' }])
    );
    localStorage.setItem('codesystem_db_current_user_id', 'usr_alex_rivera');

    // Dynamic import with cache-busting query is not needed via vi.resetModules
    const { vi } = await import('vitest');
    vi.resetModules();
    const { dbService } = await import('../services/databaseService');

    expect(dbService.getCurrentUser()).toBeNull();
    expect(dbService.getAllUsers()).toHaveLength(0);

    const user = dbService.loginWithGoogle({
      email: 'student@gmail.com',
      name: 'Student One',
    });

    expect(user.email).toBe('student@gmail.com');
    expect(user.authProvider).toBe('google');
    expect(dbService.getCurrentUser()?.id).toBe(user.id);

    // Re-login with same Google email reuses the same user record
    const sameUser = dbService.loginWithGoogle({
      email: 'STUDENT@gmail.com',
      name: 'Student One',
    });
    expect(sameUser.id).toBe(user.id);
    expect(dbService.getAllUsers()).toHaveLength(1);

    // Logout leaves user null (no default user fallback)
    dbService.logout();
    expect(dbService.getCurrentUser()).toBeNull();
  });

  it('enforces unique usernames case-insensitively across manual and Google accounts', async () => {
    const { vi } = await import('vitest');
    vi.resetModules();
    const { dbService } = await import('../services/databaseService');

    const first = dbService.register({
      username: 'Krishna_Dev',
      email: 'krishna1@example.com',
      password: 'secret',
      name: 'Krishna',
    });
    expect(first.username).toBe('Krishna_Dev');

    // Duplicate manual username (different case) must be rejected
    expect(() =>
      dbService.register({
        username: 'krishna_dev',
        email: 'krishna2@example.com',
        password: 'secret',
        name: 'Krishna 2',
      })
    ).toThrow(/already taken/i);

    // Duplicate explicit username via Google sign-in must also be rejected
    expect(() =>
      dbService.loginWithGoogle({
        email: 'krishna3@gmail.com',
        name: 'Krishna 3',
        username: 'KRISHNA_DEV',
      })
    ).toThrow(/already taken/i);

    // Auto-generated Google username collides with existing prefix -> auto-suffixed to stay unique
    const autoGoogle = dbService.loginWithGoogle({
      email: 'krishna_dev@gmail.com',
      name: 'Krishna Google',
    });
    expect(autoGoogle.username.toLowerCase()).not.toBe('krishna_dev');
    expect(autoGoogle.username).toBe('krishna_dev1');
  });
});
