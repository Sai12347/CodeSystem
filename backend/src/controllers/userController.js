import mongoose from 'mongoose';
import { User } from '../models/User.js';
import { Submission } from '../models/Submission.js';

function isValidObjectId(id) {
  return mongoose.Types.ObjectId.isValid(id);
}

export async function getUserBundle(req, res, next) {
  try {
    const { id } = req.params;
    if (!isValidObjectId(id)) {
      return res.status(400).json({ error: 'Invalid user ID format.' });
    }

    const user = await User.findById(id);
    if (!user) {
      return res.status(404).json({ error: 'User not found.' });
    }

    const submissions = await Submission.find({ userId: user._id })
      .sort({ createdAt: -1 })
      .limit(100);

    const drafts = {};
    if (user.codeDrafts) {
      for (const [k, v] of user.codeDrafts.entries()) {
        drafts[k] = v;
      }
    }

    return res.json({
      user: user.toClientDTO(),
      solvedProblemIds: user.solvedProblemIds || [],
      bookmarkedProblemIds: user.bookmarkedProblemIds || [],
      submissions: submissions.map((s) => s.toClientDTO()),
      drafts,
    });
  } catch (err) {
    return next(err);
  }
}

export async function updateProfile(req, res, next) {
  try {
    const { id } = req.params;
    if (!isValidObjectId(id)) {
      return res.status(400).json({ error: 'Invalid user ID format.' });
    }

    const allowedFields = [
      'name',
      'avatarUrl',
      'level',
      'xp',
      'streakDays',
      'problemsSolved',
      'totalLearningMinutes',
      'completionPercentage',
    ];
    const numericFields = new Set([
      'level',
      'xp',
      'streakDays',
      'problemsSolved',
      'totalLearningMinutes',
      'completionPercentage',
    ]);
    const updates = {};
    for (const key of allowedFields) {
      if (req.body[key] !== undefined) {
        if (numericFields.has(key)) {
          const val = Number(req.body[key]);
          if (!Number.isFinite(val) || val < 0) {
            return res.status(400).json({ error: `Invalid numeric value for ${key}.` });
          }
          updates[key] = key === 'completionPercentage' ? Math.min(100, val) : val;
        } else if (key === 'avatarUrl') {
          const urlStr = String(req.body[key]).trim();
          if (urlStr && !urlStr.startsWith('/')) {
            try {
              const parsed = new URL(urlStr);
              if (parsed.protocol !== 'https:' && parsed.protocol !== 'http:') {
                return res.status(400).json({ error: 'avatarUrl must use http(s) or a relative path.' });
              }
            } catch {
              return res.status(400).json({ error: 'Invalid avatarUrl format.' });
            }
          }
          updates[key] = urlStr;
        } else {
          updates[key] = String(req.body[key]).trim();
        }
      }
    }

    if (typeof updates.xp === 'number') {
      const nextLevel = Math.floor(updates.xp / 500) + 1;
      updates.level = Math.max(updates.level || 1, nextLevel);
      updates.xpToNextLevel = updates.level * 500;
    }

    const user = await User.findByIdAndUpdate(id, { $set: updates }, { new: true, runValidators: true });
    if (!user) return res.status(404).json({ error: 'User not found.' });

    return res.json({ user: user.toClientDTO() });
  } catch (err) {
    return next(err);
  }
}

export async function recordSolved(req, res, next) {
  try {
    const { id } = req.params;
    const problemId = String(req.body.problemId || '').trim();
    const xpEarned = Math.max(0, Number(req.body.xpEarned) || 0);

    if (!isValidObjectId(id) || !problemId) {
      return res.status(400).json({ error: 'Valid userId and problemId are required.' });
    }

    const user = await User.findById(id);
    if (!user) return res.status(404).json({ error: 'User not found.' });

    if (!user.solvedProblemIds.includes(problemId)) {
      user.solvedProblemIds.push(problemId);
      user.problemsSolved += 1;
      user.xp += xpEarned;
      user.totalLearningMinutes += 15;
      const nextLevel = Math.floor(user.xp / 500) + 1;
      user.level = nextLevel;
      user.xpToNextLevel = nextLevel * 500;
      await user.save();
    }

    return res.json({
      user: user.toClientDTO(),
      solvedProblemIds: user.solvedProblemIds,
    });
  } catch (err) {
    return next(err);
  }
}

const VALID_LANGUAGES = new Set([
  'java', 'python', 'cpp', 'c', 'javascript', 'typescript', 'go',
  'rust', 'csharp', 'kotlin', 'swift', 'ruby', 'php',
]);
const VALID_STATUSES = new Set([
  'ACCEPTED',
  'WRONG_ANSWER',
  'TIME_LIMIT_EXCEEDED',
  'RUNTIME_ERROR',
  'COMPILATION_ERROR',
]);

export async function saveSubmission(req, res, next) {
  try {
    const { id } = req.params;
    if (!isValidObjectId(id)) {
      return res.status(400).json({ error: 'Invalid user ID format.' });
    }

    const { problemId, problemTitle, language, code, status, executionTimeMs, memoryMb } = req.body;
    const trimmedProblemId = typeof problemId === 'string' ? problemId.trim() : '';
    const trimmedCode = typeof code === 'string' ? code.trim() : '';
    const normalizedLang = typeof language === 'string' ? language.trim().toLowerCase() : '';

    if (!trimmedProblemId || !normalizedLang || !trimmedCode || !status) {
      return res.status(400).json({ error: 'problemId, language, code, and status are required.' });
    }
    if (!VALID_LANGUAGES.has(normalizedLang)) {
      return res.status(400).json({
        error: `Unsupported language. Supported: ${Array.from(VALID_LANGUAGES).join(', ')}.`,
      });
    }
    if (!VALID_STATUSES.has(status)) {
      return res.status(400).json({ error: 'Invalid submission status.' });
    }

    const execMs = executionTimeMs === undefined ? 0 : Number(executionTimeMs);
    if (!Number.isFinite(execMs) || execMs < 0) {
      return res.status(400).json({ error: 'executionTimeMs must be a non-negative number.' });
    }

    const submission = await Submission.create({
      userId: id,
      problemId: trimmedProblemId,
      problemTitle: String(problemTitle || '').trim(),
      language: normalizedLang,
      code: String(code),
      status,
      executionTimeMs: execMs,
      memoryMb: memoryMb ?? null,
    });

    return res.status(201).json({ submission: submission.toClientDTO() });
  } catch (err) {
    return next(err);
  }
}

export async function saveDraft(req, res, next) {
  try {
    const { id } = req.params;
    const problemId = typeof req.body.problemId === 'string' ? req.body.problemId.trim() : '';
    const language = typeof req.body.language === 'string' ? req.body.language.trim().toLowerCase() : '';
    const { code } = req.body;
    if (!isValidObjectId(id) || !problemId || !language) {
      return res.status(400).json({ error: 'Valid userId, problemId, and language are required.' });
    }
    if (!VALID_LANGUAGES.has(language)) {
      return res.status(400).json({ error: `Unsupported draft language '${language}'.` });
    }
    if (/[.$]/.test(problemId)) {
      return res.status(400).json({ error: 'Invalid problemId format.' });
    }

    const user = await User.findById(id);
    if (!user) return res.status(404).json({ error: 'User not found.' });

    if (!user.codeDrafts) user.codeDrafts = new Map();
    const key = `${problemId}::${language}`;
    user.codeDrafts.set(key, String(code || ''));
    await user.save();

    return res.json({ ok: true, key });
  } catch (err) {
    return next(err);
  }
}

export async function deleteDraft(req, res, next) {
  try {
    const { id } = req.params;
    const sourceQuery = req.validatedQuery || req.query || {};
    const problemId = String(sourceQuery.problemId || '').trim();
    const language = String(sourceQuery.language || '').trim().toLowerCase();
    if (!isValidObjectId(id) || !problemId || !language) {
      return res.status(400).json({ error: 'Valid userId, problemId, and language are required.' });
    }
    if (!VALID_LANGUAGES.has(language)) {
      return res.status(400).json({ error: `Unsupported draft language '${language}'.` });
    }

    const user = await User.findById(id);
    if (!user) return res.status(404).json({ error: 'User not found.' });

    const key = `${problemId}::${language}`;
    if (user.codeDrafts) {
      user.codeDrafts.delete(key);
      await user.save();
    }

    return res.json({ ok: true });
  } catch (err) {
    return next(err);
  }
}

export async function getBookmarks(req, res, next) {
  try {
    const { id } = req.params;
    if (!isValidObjectId(id)) {
      return res.status(400).json({ error: 'Invalid user ID format.' });
    }

    const user = await User.findById(id);
    if (!user) return res.status(404).json({ error: 'User not found.' });

    const bookmarkedProblemIds = user.bookmarkedProblemIds || [];
    return res.json({ bookmarkedProblemIds });
  } catch (err) {
    return next(err);
  }
}

export async function toggleBookmark(req, res, next) {
  try {
    const { id } = req.params;
    const { problemId } = req.body;

    if (!isValidObjectId(id)) {
      return res.status(400).json({ error: 'Invalid user ID format.' });
    }
    if (typeof problemId !== 'string' || !problemId.trim()) {
      return res.status(400).json({ error: 'A non-empty problemId is required.' });
    }

    const user = await User.findById(id);
    if (!user) return res.status(404).json({ error: 'User not found.' });

    if (!user.bookmarkedProblemIds) user.bookmarkedProblemIds = [];
    const normalizedProblemId = problemId.trim();
    const existingIndex = user.bookmarkedProblemIds.indexOf(normalizedProblemId);
    const bookmarked = existingIndex === -1;
    if (bookmarked) {
      user.bookmarkedProblemIds.push(normalizedProblemId);
    } else {
      user.bookmarkedProblemIds.splice(existingIndex, 1);
    }
    await user.save();

    return res.json({
      bookmarkedProblemIds: user.bookmarkedProblemIds,
      bookmarked,
    });
  } catch (err) {
    return next(err);
  }
}
