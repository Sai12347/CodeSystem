# Code0 VS Code Extension — Development Tasks Guide

Use the **Code0 VS Code Extension** (`frigga.code0`) to complete these **4 scoped development activities** in this MERN project, independently verify each one, and record your findings in `README.md` (Section 8: *AI Development Tool — Code0 Activities*).

---

## Task 1 — Backend API + MongoDB: Problem Bookmarks
- **Files:**
  - `backend/src/controllers/userController.js` (`toggleBookmark` — look for `TODO (Code0 Task 1)`)
  - `backend/src/routes/userRoutes.js`
- **What to build with Code0:**
  1. Add `GET /api/users/:id/bookmarks` returning `{ bookmarkedProblemIds: user.bookmarkedProblemIds }`.
  2. Implement `POST /api/users/:id/bookmarks` accepting `{ problemId }`, validating the ObjectId and non-empty `problemId`, toggling it in `user.bookmarkedProblemIds` in MongoDB, and returning `{ bookmarkedProblemIds, bookmarked: boolean }`.
- **How to verify independently:**
  - Call `POST /api/users/<id>/bookmarks` twice with the same `problemId` (via `curl` or Thunder Client / Postman) and confirm it adds on the first call, removes on the second call, and persists in MongoDB.

---

## Task 2 — Backend API + MongoDB Query: Public Leaderboard
- **Files:**
  - `backend/src/routes/leaderboardRoutes.js` (look for `TODO (Code0 Task 2)`)
- **What to build with Code0:**
  1. Implement `GET /api/leaderboard` using Mongoose: query `User.find()`, sort by `{ xp: -1, problemsSolved: -1 }`, limit to `20`.
  2. Return only public fields (`id`, `username`, `name`, `avatarUrl`, `level`, `xp`, `problemsSolved`, `streakDays`) — **never** expose `passwordHash` or `email`.
- **How to verify independently:**
  - Register 2–3 users with different XP values, call `GET /api/leaderboard`, and confirm ordering + zero sensitive fields in the JSON response.

---

## Task 3 — Frontend React Component: Leaderboard & Bookmarks UI
- **Files:**
  - `frontend/src/components/profile/ProgressProfileView.tsx` (or a new component under `frontend/src/components/profile/`)
  - `frontend/src/services/databaseService.ts`
- **What to build with Code0:**
  1. Add a **Leaderboard** card in `ProgressProfileView.tsx` that fetches `GET /api/leaderboard` with loading & error states.
  2. Wire problem bookmark toggling in the Practice Arena / Profile to `POST /api/users/:id/bookmarks`.
- **How to verify independently:**
  - Run `npm run dev` in `frontend/`, test loading/empty/error states in the browser, and run `npm run build` to confirm zero TypeScript errors.

---

## Task 4 — Testing & Debugging: Express + MongoDB Integration Tests
- **Files:**
  - `backend/tests/api.test.js` (look for `TODO (Code0 Task 4)`)
- **What to build with Code0:**
  1. Add automated tests using Node's built-in `node:test` runner for:
     - `POST /api/auth/register` (`201 Created` + duplicate username `409 Conflict` + invalid email `400 Bad Request`)
     - `POST /api/auth/login` (`200 OK` + wrong password `401 Unauthorized`)
     - `POST /api/users/:id/bookmarks` (toggle add/remove)
     - `GET /api/leaderboard` (sorted order + no `passwordHash`/`email` leaked)
- **How to verify independently:**
  - Run `cd backend && npm test` and confirm every test passes.

---

## Documentation Checklist (Copy into `README.md` Section 8)
For each of the 4 tasks above, fill in:
1. **Activity & Goal**
2. **How Code0 Helped** (e.g., code generation, debugging, refactoring, test scaffolding)
3. **What You Independently Verified** (commands run, edge cases tested, API responses checked)
4. **Final Outcome**
