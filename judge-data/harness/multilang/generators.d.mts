export function generateCppHarness(
  signature: Record<string, unknown>,
  tests: ReadonlyArray<Record<string, unknown>>,
  userCode: string,
  resultsPath: string
): string;

export function generateCHarness(
  signature: Record<string, unknown>,
  tests: ReadonlyArray<Record<string, unknown>>,
  userCode: string,
  resultsPath: string
): string;

export function generateGoHarness(
  signature: Record<string, unknown>,
  tests: ReadonlyArray<Record<string, unknown>>,
  userCode: string,
  resultsPath: string
): string;
