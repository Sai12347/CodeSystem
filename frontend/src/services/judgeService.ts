import type { ProgrammingLanguage } from '../utils/languageSupport';

export type JudgeStatus =
  | 'ACCEPTED'
  | 'WRONG_ANSWER'
  | 'TIME_LIMIT_EXCEEDED'
  | 'RUNTIME_ERROR'
  | 'COMPILATION_ERROR';

export interface TestCaseVerdict {
  id: string;
  hidden: boolean;
  passed: boolean;
  status: 'PASSED' | 'WRONG_ANSWER' | 'TIME_LIMIT_EXCEEDED' | 'RUNTIME_ERROR';
  timeMs: number;
  input: string | null;
  expected: string | null;
  actual: string | null;
  stdout: string | null;
  error: string | null;
}

export interface JudgeResponse {
  problemId: string;
  language: ProgrammingLanguage;
  mode: 'run' | 'submit';
  status: JudgeStatus;
  passedCount: number;
  totalCount: number;
  visiblePassed: number;
  visibleTotal: number;
  hiddenPassed: number;
  hiddenTotal: number;
  executionTimeMs: number;
  compileError: string | null;
  error: string | null;
  results: TestCaseVerdict[];
}

export interface JudgeHealth {
  status: string;
  engine?: string;
  onlineCompilerConfigured?: boolean;
  loadedProblems: number;
  totalVisibleTests: number;
  totalHiddenTests: number;
  javaAvailable: boolean;
  pythonAvailable: boolean;
  cppAvailable?: boolean;
  cAvailable?: boolean;
  javascriptAvailable?: boolean;
  typescriptAvailable?: boolean;
  goAvailable?: boolean;
  rustAvailable?: boolean;
  csharpAvailable?: boolean;
  kotlinAvailable?: boolean;
  swiftAvailable?: boolean;
  rubyAvailable?: boolean;
  phpAvailable?: boolean;
  languages?: Partial<Record<ProgrammingLanguage, boolean>>;
}

const API_BASE = (import.meta as any).env?.VITE_API_BASE_URL || '';

async function postJudge(
  endpoint: '/api/judge/run' | '/api/judge/submit',
  problemId: string,
  language: ProgrammingLanguage,
  code: string
): Promise<JudgeResponse> {
  let response: Response;
  try {
    response = await fetch(`${API_BASE}${endpoint}`, {
      method: 'POST',
      credentials: 'include',
      headers: {
        'Content-Type': 'application/json',
        'X-Requested-With': 'XMLHttpRequest',
      },
      body: JSON.stringify({ problemId, language, code }),
    });
  } catch {
    throw new Error(
      'Unable to reach the code judge (/api/judge). Start the CodeSystem server to execute code.'
    );
  }

  if (!response.ok) {
    let errorMessage = '';
    try {
      const errJson = await response.json();
      if (errJson && typeof errJson.error === 'string') {
        errorMessage = errJson.error;
      }
    } catch {
      errorMessage = await response.text().catch(() => '');
    }
    throw new Error(errorMessage || `Judge server error (${response.status}): ${response.statusText}`);
  }

  return (await response.json()) as JudgeResponse;
}

export const judgeService = {
  runSampleTests(problemId: string, language: ProgrammingLanguage, code: string): Promise<JudgeResponse> {
    return postJudge('/api/judge/run', problemId, language, code);
  },

  submitSolution(problemId: string, language: ProgrammingLanguage, code: string): Promise<JudgeResponse> {
    return postJudge('/api/judge/submit', problemId, language, code);
  },

  async checkHealth(): Promise<JudgeHealth | null> {
    try {
      const res = await fetch(`${API_BASE}/api/judge/health`);
      if (!res.ok) return null;
      return (await res.json()) as JudgeHealth;
    } catch {
      return null;
    }
  },
};
