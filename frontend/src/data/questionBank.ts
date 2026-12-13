/// <reference types="vite/client" />

/**
 * Practice questions are loaded lazily per topic from the curated problem bank in
 * `frontend/src/data/problems`. Static topic counts keep initial navigation light
 * while each topic JSON is fetched on demand and cached in memory.
 */

export type Difficulty = 'Easy' | 'Medium' | 'Hard' | 'Expert';

export interface VisualElementFrame {
  id: string;
  value: number | string;
  state: 'default' | 'comparing' | 'swapping' | 'sorted' | 'active' | 'found' | 'eliminated' | 'pivot' | 'window';
  label?: string;
  subLabel?: string;
}

export interface QuestionAnimationStep {
  stepIndex: number;
  description: string;
  elements: VisualElementFrame[];
  variables: Record<string, string | number | boolean | null>;
  explanation: string;
}

export interface QuestionItem {
  id: string;
  number: number;
  topic: string;
  topicId: string;
  subtopic: string;
  title: string;
  slug: string;
  difficulty: Difficulty;
  companyTag: string;
  description: string;
  realWorldAnalogy: string;
  constraints: string[];
  examples: { input: string; output: string; explanation?: string }[];
  starterCode: { java: string; python: string };
  solutionCode: { java: string; python: string };
  hints: string[];
  timeComplexity: string;
  spaceComplexity: string;
  sampleArray: number[];
  animationSteps: QuestionAnimationStep[];
  visibleTestCount: number;
  hiddenTestCount: number;
}

interface PublicProblem {
  id: string;
  order: number;
  topicId: string;
  topic: string;
  title: string;
  slug: string;
  difficulty: 'Easy' | 'Medium' | 'Hard';
  subtopic: string;
  companies: string[];
  description: string;
  constraints: string[];
  hints: string[];
  timeComplexity: string;
  spaceComplexity: string;
  examples: QuestionItem['examples'];
  starterCode: QuestionItem['starterCode'];
  solutionCode: QuestionItem['solutionCode'];
  sampleArray?: number[];
  visibleTestCount: number;
  hiddenTestCount: number;
  number: number;
}

const TOPIC_QUESTION_COUNTS: Record<string, number> = {
  'advanced-trees': 10,
  arrays: 100,
  'binary-search': 100,
  'binary-trees': 17,
  'bit-manipulation': 100,
  bst: 12,
  'dp-1d': 11,
  'dp-2d': 10,
  'dp-knapsack': 13,
  'dp-trees': 10,
  dsu: 9,
  graphs: 12,
  greedy: 10,
  'hash-tables': 10,
  heaps: 11,
  'linked-lists': 100,
  matrices: 100,
  'monotonic-stack': 100,
  mst: 11,
  'prefix-sums': 100,
  'queues-deques': 100,
  'recursion-backtracking': 100,
  'shortest-paths': 14,
  'sliding-window': 100,
  sorting: 100,
  stacks: 100,
  strings: 100,
  'topological-sort': 10,
  tries: 10,
  'two-pointers': 100,
};

const AVAILABLE_TOPIC_IDS = Object.keys(TOPIC_QUESTION_COUNTS);
const TOTAL_QUESTIONS_COUNT = Object.values(TOPIC_QUESTION_COUNTS).reduce((sum, count) => sum + count, 0);

const problemLoaders = import.meta.glob('./problems/*.json', {
  import: 'default',
}) as Record<string, () => Promise<PublicProblem[]>>;

const QUESTIONS_BY_TOPIC = new Map<string, QuestionItem[]>();
const IN_FLIGHT_TOPIC_LOADS = new Map<string, Promise<QuestionItem[]>>();
let allQuestionsCache: QuestionItem[] | null = null;
let allQuestionsPromise: Promise<QuestionItem[]> | null = null;

function mapPublicProblem(problem: PublicProblem): QuestionItem {
  return {
    ...problem,
    id: `${problem.topicId}_${problem.slug}`,
    companyTag: problem.companies.length ? problem.companies.join(', ') : 'Practice',
    realWorldAnalogy: '',
    sampleArray: problem.sampleArray ?? [],
    animationSteps: [],
  };
}

export function getAvailableQuestionTopicIds(): string[] {
  return AVAILABLE_TOPIC_IDS;
}

export function getQuestionCountForTopic(topicId: string): number {
  if (topicId === 'All') return TOTAL_QUESTIONS_COUNT;
  return TOPIC_QUESTION_COUNTS[topicId] ?? 0;
}

export function getTotalQuestionsCount(): number {
  return TOTAL_QUESTIONS_COUNT;
}

export function getCachedQuestionsForTopic(topicId: string): QuestionItem[] {
  if (topicId === 'All') return allQuestionsCache ?? [];
  return QUESTIONS_BY_TOPIC.get(topicId) ?? [];
}

export async function loadQuestionsForTopic(topicId: string): Promise<QuestionItem[]> {
  if (topicId === 'All') {
    return loadAllQuestions();
  }
  const cached = QUESTIONS_BY_TOPIC.get(topicId);
  if (cached) return cached;

  const existingPromise = IN_FLIGHT_TOPIC_LOADS.get(topicId);
  if (existingPromise) return existingPromise;

  const loader = problemLoaders[`./problems/${topicId}.json`];
  if (!loader) return [];

  const loadPromise = loader()
    .then((rawProblems) => {
      const mapped = (rawProblems || [])
        .map(mapPublicProblem)
        .sort((a, b) => a.number - b.number);
      QUESTIONS_BY_TOPIC.set(topicId, mapped);
      return mapped;
    })
    .finally(() => {
      IN_FLIGHT_TOPIC_LOADS.delete(topicId);
    });

  IN_FLIGHT_TOPIC_LOADS.set(topicId, loadPromise);
  return loadPromise;
}

export async function loadAllQuestions(): Promise<QuestionItem[]> {
  if (allQuestionsCache) return allQuestionsCache;
  if (allQuestionsPromise) return allQuestionsPromise;

  allQuestionsPromise = Promise.all(AVAILABLE_TOPIC_IDS.map((id) => loadQuestionsForTopic(id)))
    .then((groups) => {
      const merged = groups
        .flat()
        .sort((a, b) => a.topicId.localeCompare(b.topicId) || a.number - b.number);
      allQuestionsCache = merged;
      return merged;
    })
    .finally(() => {
      allQuestionsPromise = null;
    });

  return allQuestionsPromise;
}

/** Synchronous cache lookup kept for backwards compatibility with callers after preloading. */
export function getQuestionsForTopic(topicId: string): QuestionItem[] {
  return getCachedQuestionsForTopic(topicId);
}

export function getAllQuestions(): QuestionItem[] {
  return allQuestionsCache ?? [];
}
