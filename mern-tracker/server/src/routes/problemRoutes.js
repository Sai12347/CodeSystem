const express = require('express');
const {
  listProblems,
  getProblemStats,
  getProblem,
  createProblem,
  updateProblem,
  deleteProblem,
} = require('../controllers/problemController');

const router = express.Router();

router.get('/stats', getProblemStats);
router.route('/')
  .get(listProblems)
  .post(createProblem);
router.route('/:id')
  .get(getProblem)
  .put(updateProblem)
  .delete(deleteProblem);

module.exports = router;