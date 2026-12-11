const Problem = require('../models/Problem');
const asyncHandler = require('../middleware/asyncHandler');

const escapeRegex = (value) =>
  value.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

const listProblems = asyncHandler(async (req, res) => {
  const filter = {};

  if (req.query.difficulty) {
    filter.difficulty = req.query.difficulty;
  }
  if (req.query.status) {
    filter.status = req.query.status;
  }
  if (req.query.tag) {
    filter.tags = req.query.tag;
  }
  if (req.query.search) {
    const search = escapeRegex(req.query.search.trim());
    if (search) {
      const pattern = new RegExp(search, 'i');
      filter.$or = [{ title: pattern }, { notes: pattern }];
    }
  }

  const problems = await Problem.find(filter).sort({ createdAt: -1 });
  res.json(problems);
});

const getProblemStats = asyncHandler(async (req, res) => {
  const [byStatus, byDifficulty, total] = await Promise.all([
    Problem.aggregate([{ $group: { _id: '$status', count: { $sum: 1 } } }]),
    Problem.aggregate([{ $group: { _id: '$difficulty', count: { $sum: 1 } } }]),
    Problem.countDocuments(),
  ]);

  res.json({
    total,
    byStatus,
    byDifficulty,
  });
});

const getProblem = asyncHandler(async (req, res) => {
  const problem = await Problem.findById(req.params.id);
  if (!problem) {
    res.status(404);
    throw new Error('Problem not found');
  }
  res.json(problem);
});

const createProblem = asyncHandler(async (req, res) => {
  const problem = await Problem.create(req.body);
  res.status(201).json(problem);
});

const updateProblem = asyncHandler(async (req, res) => {
  const problem = await Problem.findByIdAndUpdate(req.params.id, req.body, {
    new: true,
    runValidators: true,
  });
  if (!problem) {
    res.status(404);
    throw new Error('Problem not found');
  }
  res.json(problem);
});

const deleteProblem = asyncHandler(async (req, res) => {
  const problem = await Problem.findByIdAndDelete(req.params.id);
  if (!problem) {
    res.status(404);
    throw new Error('Problem not found');
  }
  res.status(204).send();
});

module.exports = {
  listProblems,
  getProblemStats,
  getProblem,
  createProblem,
  updateProblem,
  deleteProblem,
};