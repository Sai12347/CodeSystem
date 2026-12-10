import { Router } from 'express';
import { User } from '../models/User.js';

const router = Router();

router.get('/', async (_req, res, next) => {
  try {
    const users = await User.find()
      .sort({ xp: -1, problemsSolved: -1 })
      .limit(20)
      .select('_id username name avatarUrl level xp problemsSolved streakDays');

    return res.json({
      users: users.map((user) => ({
        id: String(user._id),
        username: user.username,
        name: user.name,
        avatarUrl: user.avatarUrl,
        level: user.level,
        xp: user.xp,
        problemsSolved: user.problemsSolved,
        streakDays: user.streakDays,
      })),
    });
  } catch (err) {
    return next(err);
  }
});

export default router;
