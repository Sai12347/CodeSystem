export interface OnlineCompilerConfig {
  configured: boolean;
  apiKey: string;
  apiUrl: string;
  mode: 'auto' | 'onlinecompiler' | 'remote-only' | 'local';
  localDisabled: boolean;
  compilers: Record<string, string>;
}

export interface OnlineCompilerOutcome {
  rawResults: Map<string, any>;
  outcome: {
    timedOut: boolean;
    compileError: string | null;
    stderr: string;
  };
}

export function validateOnlineCompilerUrl(rawUrl?: string): string;
export function getOnlineCompilerConfig(env?: NodeJS.ProcessEnv): OnlineCompilerConfig;
export function resetOnlineCompilerCache(): void;
export function parseJsonlResultsText(text: string): Map<string, any>;
export function executeOnOnlineCompiler(
  params: { language: string; code: string; input?: string },
  opts?: { env?: NodeJS.ProcessEnv; fetchImpl?: typeof fetch; timeoutMs?: number }
): Promise<{
  compiler: string;
  stdout: string;
  stderr: string;
  exitCode: number;
  timedOut: boolean;
  timeMs: number;
}>;
export function runProblemOnOnlineCompiler(
  params: {
    harnessDir: string;
    language: string;
    problem: Record<string, any>;
    tests: ReadonlyArray<Record<string, any>>;
    userCode: string;
    adapterCode: string | null;
    jsSourceForTs?: string;
  },
  opts?: { env?: NodeJS.ProcessEnv; fetchImpl?: typeof fetch; timeoutMs?: number }
): Promise<OnlineCompilerOutcome>;
