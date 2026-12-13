import { Difficulty, QuestionItem, loadAllQuestions } from './questionBank';

export type CompanyName =
  | 'Google'
  | 'Amazon'
  | 'Microsoft'
  | 'Meta'
  | 'Apple'
  | 'Netflix'
  | 'Uber'
  | 'Goldman Sachs'
  | 'Adobe'
  | 'Atlassian'
  | 'Salesforce'
  | 'Oracle';

export interface CompanyMeta {
  name: CompanyName;
  slug: string;
  logo: string;
  color: string;
}

export interface CompanyQuestionItem {
  id: string;
  number: number;
  company: CompanyName;
  title: string;
  slug: string;
  topic: string;
  subtopic: string;
  difficulty: Difficulty;
  description: string;
  realWorldAnalogy: string;
  constraints: string[];
  examples: QuestionItem['examples'];
  starterCode: QuestionItem['starterCode'];
  timeComplexity: string;
  spaceComplexity: string;
  sampleArray: number[];
}

export const TOP_MNCS: CompanyMeta[] = [
  { name: 'Google', slug: 'google', logo: 'G', color: 'from-blue-500 to-red-500' },
  { name: 'Amazon', slug: 'amazon', logo: 'A', color: 'from-amber-500 to-orange-600' },
  { name: 'Microsoft', slug: 'microsoft', logo: 'M', color: 'from-blue-600 to-cyan-500' },
  { name: 'Meta', slug: 'meta', logo: 'M', color: 'from-blue-600 to-indigo-700' },
  { name: 'Apple', slug: 'apple', logo: 'A', color: 'from-zinc-700 to-zinc-950' },
  { name: 'Netflix', slug: 'netflix', logo: 'N', color: 'from-red-600 to-rose-900' },
  { name: 'Uber', slug: 'uber', logo: 'U', color: 'from-zinc-800 to-black' },
  { name: 'Goldman Sachs', slug: 'goldman-sachs', logo: 'GS', color: 'from-blue-700 to-sky-900' },
  { name: 'Adobe', slug: 'adobe', logo: 'A', color: 'from-red-500 to-rose-700' },
  { name: 'Atlassian', slug: 'atlassian', logo: 'At', color: 'from-blue-500 to-indigo-600' },
  { name: 'Salesforce', slug: 'salesforce', logo: 'S', color: 'from-sky-500 to-blue-600' },
  { name: 'Oracle', slug: 'oracle', logo: 'O', color: 'from-red-600 to-orange-700' },
];

/**
 * Curated target question counts per company — strictly balanced between
 * 201 and 499 questions so every company track is substantive yet consistent.
 */
const COMPANY_TARGET_COUNTS: Record<CompanyName, number> = {
  Amazon: 460,
  Google: 450,
  Microsoft: 410,
  Meta: 390,
  Apple: 320,
  Uber: 310,
  'Goldman Sachs': 280,
  Adobe: 270,
  Oracle: 260,
  Atlassian: 240,
  Salesforce: 235,
  Netflix: 220,
};

const COMPANY_QUESTIONS_CACHE: Partial<Record<CompanyName, CompanyQuestionItem[]>> = {};

export function getCompanyQuestionCount(company: CompanyName): number {
  return COMPANY_TARGET_COUNTS[company];
}

export function getCachedQuestionsForCompany(company: CompanyName): CompanyQuestionItem[] | null {
  return COMPANY_QUESTIONS_CACHE[company] ?? null;
}

function stableHash(input: string): number {
  let hash = 2166136261;
  for (let i = 0; i < input.length; i++) {
    hash ^= input.charCodeAt(i);
    hash = Math.imul(hash, 16777619);
  }
  return hash >>> 0;
}

/**
 * Picks up to `limit` unique problems using deterministic topic round-robin
 * so every company track gets broad topic and difficulty coverage.
 */
function pickBalancedQuestions(
  pool: QuestionItem[],
  limit: number,
  seed: string,
  excludeSlugs: Set<string>
): QuestionItem[] {
  if (limit <= 0 || pool.length === 0) return [];

  const byTopic = new Map<string, QuestionItem[]>();
  for (const q of pool) {
    if (excludeSlugs.has(q.slug)) continue;
    const list = byTopic.get(q.topicId) ?? [];
    list.push(q);
    byTopic.set(q.topicId, list);
  }

  const topicKeys = [...byTopic.keys()].sort(
    (a, b) => stableHash(`${seed}:topic:${a}`) - stableHash(`${seed}:topic:${b}`)
  );

  for (const key of topicKeys) {
    byTopic.get(key)!.sort(
      (a, b) => stableHash(`${seed}:${a.slug}`) - stableHash(`${seed}:${b.slug}`)
    );
  }

  const picked: QuestionItem[] = [];
  const cursors = new Map<string, number>(topicKeys.map((k) => [k, 0]));

  while (picked.length < limit) {
    let addedInRound = false;
    for (const key of topicKeys) {
      if (picked.length >= limit) break;
      const bucket = byTopic.get(key)!;
      let idx = cursors.get(key)!;
      while (idx < bucket.length && excludeSlugs.has(bucket[idx].slug)) {
        idx += 1;
      }
      if (idx < bucket.length) {
        const item = bucket[idx];
        excludeSlugs.add(item.slug);
        picked.push(item);
        cursors.set(key, idx + 1);
        addedInRound = true;
      } else {
        cursors.set(key, idx);
      }
    }
    if (!addedInRound) break;
  }

  return picked;
}

function mapCompanyProblem(company: CompanyName, problem: QuestionItem, number: number): CompanyQuestionItem {
  return {
    ...problem,
    id: `${company.toLowerCase().replace(/[^a-z0-9]+/g, '_')}_${problem.slug}`,
    number,
    company,
  };
}

export async function loadQuestionsForCompany(company: CompanyName): Promise<CompanyQuestionItem[]> {
  if (!COMPANY_QUESTIONS_CACHE[company]) {
    const allQuestions = await loadAllQuestions();
    const targetCount = COMPANY_TARGET_COUNTS[company];
    const usedSlugs = new Set<string>();

    const nativeMatches = allQuestions.filter((question) =>
      question.companyTag.split(', ').includes(company)
    );

    let selected: QuestionItem[];
    if (nativeMatches.length > targetCount) {
      selected = pickBalancedQuestions(nativeMatches, targetCount, company, usedSlugs);
    } else {
      selected = [];
      for (const q of nativeMatches) {
        if (!usedSlugs.has(q.slug)) {
          usedSlugs.add(q.slug);
          selected.push(q);
        }
      }
      const remainingNeeded = targetCount - selected.length;
      if (remainingNeeded > 0) {
        const supplemental = pickBalancedQuestions(allQuestions, remainingNeeded, company, usedSlugs);
        selected.push(...supplemental);
      }
    }

    COMPANY_QUESTIONS_CACHE[company] = selected.map((question, index) =>
      mapCompanyProblem(company, question, index + 1)
    );
  }
  return COMPANY_QUESTIONS_CACHE[company]!;
}
