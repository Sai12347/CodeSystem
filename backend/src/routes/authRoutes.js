import { Router } from 'express';
import {
  checkUsername,
  googleAuth,
  login,
  logout,
  me,
  register,
} from '../controllers/authController.js';
import { optionalAuth } from '../middleware/authMiddleware.js';

const router = Router();

router.get('/check-username', checkUsername);
router.post('/register', register);
router.post('/login', login);
router.post('/google', googleAuth);
router.get('/me', optionalAuth, me);
router.post('/logout', logout);

export default router;
