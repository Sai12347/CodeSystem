import { Router } from 'express';
import {
  deleteDraft,
  getBookmarks,
  getUserBundle,
  recordSolved,
  saveDraft,
  saveSubmission,
  toggleBookmark,
  updateProfile,
} from '../controllers/userController.js';
import { requireSelf } from '../middleware/authMiddleware.js';
import {
  bookmarkSchema,
  deleteDraftQuerySchema,
  recordSolvedSchema,
  saveDraftSchema,
  submissionSchema,
  updateProfileSchema,
  validateBody,
  validateQuery,
} from '../middleware/validate.js';

const router = Router();

router.get('/:id/bookmarks', requireSelf, getBookmarks);
router.post('/:id/bookmarks', requireSelf, validateBody(bookmarkSchema), toggleBookmark);
router.get('/:id', requireSelf, getUserBundle);
router.put('/:id/profile', requireSelf, validateBody(updateProfileSchema), updateProfile);
router.post('/:id/solved', requireSelf, validateBody(recordSolvedSchema), recordSolved);
router.post('/:id/submissions', requireSelf, validateBody(submissionSchema), saveSubmission);
router.put('/:id/drafts', requireSelf, validateBody(saveDraftSchema), saveDraft);
router.delete('/:id/drafts', requireSelf, validateQuery(deleteDraftQuerySchema), deleteDraft);

export default router;
