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

const router = Router();

router.get('/:id/bookmarks', requireSelf, getBookmarks);
router.post('/:id/bookmarks', requireSelf, toggleBookmark);
router.get('/:id', requireSelf, getUserBundle);
router.put('/:id/profile', requireSelf, updateProfile);
router.post('/:id/solved', requireSelf, recordSolved);
router.post('/:id/submissions', requireSelf, saveSubmission);
router.put('/:id/drafts', requireSelf, saveDraft);
router.delete('/:id/drafts', requireSelf, deleteDraft);

export default router;
