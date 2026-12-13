import { Router } from 'express';
import { explain } from '../controllers/aiTutorController.js';
import { aiTutorExplainSchema, validateBody } from '../middleware/validate.js';

const router = Router();

router.post('/explain', validateBody(aiTutorExplainSchema), explain);

export default router;
