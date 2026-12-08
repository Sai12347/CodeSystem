/**
 * Persists user-typed compiler code and workspace selections across page refreshes
 * and authentication transitions using localStorage.
 */

const CODE_DRAFTS_KEY = 'algoplay_compiler_code_drafts';

function readDraftMap(): Record<string, string> {
  try {
    const raw = localStorage.getItem(CODE_DRAFTS_KEY);
    if (!raw) return {};
    const parsed = JSON.parse(raw);
    return parsed && typeof parsed === 'object' ? parsed : {};
  } catch {
    return {};
  }
}

function writeDraftMap(map: Record<string, string>) {
  try {
    localStorage.setItem(CODE_DRAFTS_KEY, JSON.stringify(map));
  } catch (e) {
    console.warn('Failed to persist compiler code draft:', e);
  }
}

function draftKey(problemId: string, language: 'java' | 'python'): string {
  return `${problemId}::${language}`;
}

export const codeDraftService = {
  getCodeDraft(problemId: string, language: 'java' | 'python'): string | null {
    const map = readDraftMap();
    const key = draftKey(problemId, language);
    return Object.prototype.hasOwnProperty.call(map, key) ? map[key] : null;
  },

  saveCodeDraft(problemId: string, language: 'java' | 'python', code: string): void {
    const map = readDraftMap();
    map[draftKey(problemId, language)] = code;
    writeDraftMap(map);
  },

  clearCodeDraft(problemId: string, language: 'java' | 'python'): void {
    const map = readDraftMap();
    const key = draftKey(problemId, language);
    if (Object.prototype.hasOwnProperty.call(map, key)) {
      delete map[key];
      writeDraftMap(map);
    }
  },

  getStoredState<T>(key: string, fallback: T): T {
    try {
      const raw = localStorage.getItem(key);
      if (raw === null) return fallback;
      return JSON.parse(raw) as T;
    } catch {
      return fallback;
    }
  },

  setStoredState(key: string, value: unknown): void {
    try {
      localStorage.setItem(key, JSON.stringify(value));
    } catch {
      // Ignore storage quota errors
    }
  },
};
