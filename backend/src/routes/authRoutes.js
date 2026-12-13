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
import {
  googleAuthSchema,
  loginSchema,
  registerSchema,
  validateBody,
} from '../middleware/validate.js';

const router = Router();

router.get('/check-username', checkUsername);
router.post('/register', validateBody(registerSchema), register);
router.post('/login', validateBody(loginSchema), login);
router.post('/google', validateBody(googleAuthSchema), googleAuth);
router.get('/me', optionalAuth, me);
router.post('/logout', logout);

export default router;
