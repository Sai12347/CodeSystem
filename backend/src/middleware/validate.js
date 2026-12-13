import { z } from 'zod';

export const SUPPORTED_LANGUAGES = [
  'java',
  'python',
  'cpp',
  'c',
  'javascript',
  'typescript',
  'go',
  'rust',
  'csharp',
  'kotlin',
  'swift',
  'ruby',
  'php',
];

export const SUBMISSION_STATUSES = [
  'ACCEPTED',
  'WRONG_ANSWER',
  'TIME_LIMIT_EXCEEDED',
  'RUNTIME_ERROR',
  'COMPILATION_ERROR',
];

export const MAX_SOURCE_CODE_LENGTH = 65_536;

const USERNAME_REGEX = /^[a-zA-Z0-9._-]{3,50}$/;
const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

const languageSchema = z
  .string({ error: 'Language is required.' })
  .trim()
  .toLowerCase()
  .refine((val) => SUPPORTED_LANGUAGES.includes(val), {
    message: `Unsupported language. Supported: ${SUPPORTED_LANGUAGES.join(', ')}.`,
  });

const problemIdSchema = z
  .string({ error: 'A non-empty problemId is required.' })
  .trim()
  .min(1, 'A non-empty problemId is required.')
  .max(120, 'problemId must be 120 characters or fewer.');

const safeDraftProblemIdSchema = problemIdSchema.refine((val) => !/[.$]/.test(val), {
  message: 'Invalid problemId format (cannot contain "." or "$").',
});

const safeAvatarUrlSchema = z
  .string()
  .trim()
  .max(500, 'avatarUrl must be 500 characters or fewer.')
  .refine(
    (urlStr) => {
      if (!urlStr || urlStr.startsWith('/')) return true;
      try {
        const parsed = new URL(urlStr);
        return parsed.protocol === 'https:' || parsed.protocol === 'http:';
      } catch {
        return false;
      }
    },
    { message: 'avatarUrl must use http(s) or a relative path.' }
  );

export const registerSchema = z.object({
  username: z
    .string({ error: "Username must be 3-50 characters (letters, numbers, '.', '_' or '-')." })
    .trim()
    .regex(USERNAME_REGEX, "Username must be 3-50 characters (letters, numbers, '.', '_' or '-')."),
  email: z
    .string({ error: 'Please provide a valid email address.' })
    .trim()
    .toLowerCase()
    .regex(EMAIL_REGEX, 'Please provide a valid email address.'),
  password: z
    .string({ error: 'Password must be at least 6 characters long.' })
    .min(6, 'Password must be at least 6 characters long.')
    .max(128, 'Password must be 128 characters or fewer.'),
  name: z
    .string()
    .trim()
    .max(100, 'Name must be 100 characters or fewer.')
    .optional(),
});

export const loginSchema = z
  .object({
    username: z.string().trim().optional(),
    email: z.string().trim().optional(),
    password: z.string({ error: 'Username/email and password are required.' }).min(1, 'Username/email and password are required.'),
  })
  .refine((data) => Boolean((data.username && data.username.trim()) || (data.email && data.email.trim())), {
    message: 'Username/email and password are required.',
    path: ['username'],
  });

export const googleAuthSchema = z.object({
  credential: z
    .string({ error: 'Missing Google ID token credential.' })
    .trim()
    .min(1, 'Missing Google ID token credential.')
    .max(8192, 'Google ID token credential is too large.'),
});

export const updateProfileSchema = z
  .object({
    name: z.string().trim().min(1, 'Name cannot be empty.').max(100, 'Name must be 100 characters or fewer.').optional(),
    avatarUrl: safeAvatarUrlSchema.optional(),
    level: z.coerce.number().finite().min(1, 'level must be at least 1.').max(1000).optional(),
    xp: z.coerce.number().finite().min(0, 'xp must be a non-negative number.').max(10_000_000).optional(),
    streakDays: z.coerce.number().finite().min(0, 'streakDays must be a non-negative number.').max(10_000).optional(),
    problemsSolved: z.coerce.number().finite().min(0, 'problemsSolved must be a non-negative number.').max(100_000).optional(),
    totalLearningMinutes: z.coerce.number().finite().min(0, 'totalLearningMinutes must be a non-negative number.').max(10_000_000).optional(),
    completionPercentage: z.coerce
      .number()
      .finite()
      .min(0, 'completionPercentage must be a non-negative number.')
      .transform((val) => Math.min(100, val))
      .optional(),
  })
  .strict();

export const recordSolvedSchema = z.object({
  problemId: problemIdSchema,
  xpEarned: z.coerce
    .number()
    .finite('xpEarned must be a valid number.')
    .min(0, 'xpEarned must be non-negative.')
    .max(1000, 'xpEarned exceeds maximum allowed.')
    .optional()
    .default(0),
});

export const submissionSchema = z.object({
  problemId: problemIdSchema,
  problemTitle: z.string().trim().max(200, 'problemTitle must be 200 characters or fewer.').optional().default(''),
  language: languageSchema,
  code: z
    .string({ error: 'Source code is required.' })
    .refine((val) => val.trim().length > 0, { message: 'Source code cannot be empty.' })
    .refine((val) => val.length <= MAX_SOURCE_CODE_LENGTH, {
      message: `Source code must be ${MAX_SOURCE_CODE_LENGTH} characters or fewer.`,
    }),
  status: z.enum(SUBMISSION_STATUSES, {
    error: 'Invalid submission status.',
  }),
  executionTimeMs: z.coerce
    .number()
    .finite('executionTimeMs must be a non-negative number.')
    .min(0, 'executionTimeMs must be a non-negative number.')
    .optional()
    .default(0),
  memoryMb: z.union([z.coerce.number().finite().min(0), z.null()]).optional().default(null),
});

export const saveDraftSchema = z.object({
  problemId: safeDraftProblemIdSchema,
  language: languageSchema,
  code: z
    .string({ error: 'Draft code must be a string.' })
    .max(MAX_SOURCE_CODE_LENGTH, `Draft code must be ${MAX_SOURCE_CODE_LENGTH} characters or fewer.`)
    .optional()
    .default(''),
});

export const deleteDraftQuerySchema = z.object({
  problemId: safeDraftProblemIdSchema,
  language: languageSchema,
});

export const bookmarkSchema = z.object({
  problemId: problemIdSchema,
});

export const judgeRequestSchema = z.object({
  problemId: problemIdSchema,
  language: languageSchema,
  code: z
    .string({ error: 'Source code is required.' })
    .refine((val) => val.trim().length > 0, { message: 'Submission code cannot be empty.' })
    .refine((val) => val.length <= MAX_SOURCE_CODE_LENGTH, {
      message: `Source code must be ${MAX_SOURCE_CODE_LENGTH} characters or fewer.`,
    }),
});

export const aiTutorExplainSchema = z.object({
  query: z
    .string({ error: 'Please enter a DSA question or topic to explain.' })
    .trim()
    .min(1, 'Please enter a DSA question or topic to explain.')
    .max(4000, 'Question must be 4,000 characters or fewer.'),
  topic: z.string().trim().max(200, 'Topic must be 200 characters or fewer.').optional(),
  userLevel: z.string().trim().max(50, 'userLevel must be 50 characters or fewer.').optional(),
});

function formatZodError(zodError) {
  const details = zodError.issues.map((issue) => ({
    field: issue.path.length > 0 ? issue.path.join('.') : 'body',
    message: issue.message,
  }));
  return {
    error: details[0]?.message || 'Validation failed.',
    details,
  };
}

export function validateBody(schema) {
  return (req, res, next) => {
    const parsed = schema.safeParse(req.body ?? {});
    if (!parsed.success) {
      return res.status(400).json(formatZodError(parsed.error));
    }
    req.body = parsed.data;
    return next();
  };
}

export function validateQuery(schema) {
  return (req, res, next) => {
    const parsed = schema.safeParse(req.query ?? {});
    if (!parsed.success) {
      return res.status(400).json(formatZodError(parsed.error));
    }
    req.validatedQuery = parsed.data;
    return next();
  };
}
