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

const router = Router();

router.get('/:id/bookmarks', getBookmarks);
router.post('/:id/bookmarks', toggleBookmark);
router.get('/:id', getUserBundle);
router.put('/:id/profile', updateProfile);
router.post('/:id/solved', recordSolved);
router.post('/:id/submissions', saveSubmission);
router.put('/:id/drafts', saveDraft);
router.delete('/:id/drafts', deleteDraft);

export default router;
