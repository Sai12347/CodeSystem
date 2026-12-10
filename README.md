# CodeSystem — Interactive DSA Learning Platform (MERN Stack)

> A full-stack **MERN (MongoDB, Express.js, React.js, Node.js)** web application built to help students learn and practice Data Structures & Algorithms through interactive step-by-step visualizations, a coding practice arena with hidden test cases, gamified progress tracking, and an AI DSA tutor.

---

## 1. Problem Statement & Core Workflows

### Problem Solved
Students learning Data Structures & Algorithms often struggle to connect abstract theory with how algorithms mutate memory step-by-step, and lack a unified workspace that combines visual dry runs, coding practice, progress persistence, and guided hints.

### Core Features & User Workflows
1. **Authentication & Session Management:** Register with unique username/email validation, sign in with email/username + bcrypt-hashed password or Google OAuth, and maintain sessions via HttpOnly JWT cookies.
2. **Learn & Interactive Visualizer:** Browse categorized DSA topics, step through algorithms with synchronized Java/Python code highlighting, live variable inspection, speed controls, and Predict mode.
3. **Practice Arena & Auto-Saved Drafts:** Solve topic-wise problems with sample/hidden tests, save code drafts per problem/language in MongoDB, and track submission history.
4. **Gamified Progress & Profile:** Earn XP, level up, track streaks, view solved problems, bookmark problems from the Practice Arena (saved in MongoDB), and compare rankings on the leaderboard.
5. **AI DSA Tutor:** Ask conceptual or debugging questions powered by Google Gemini (with automatic offline fallback when `GEMINI_API_KEY` is unset).

---

## 2. Technology Stack (MERN)

| Layer    | Technology                                                      |
|----------|-----------------------------------------------------------------|
| Database | **MongoDB** (Mongoose ODM)                                      |
| Backend  | **Node.js**, **Express.js**, JWT (`jsonwebtoken`), `bcryptjs`, `cookie-parser`, `cors` |
| Frontend | **React 18**, TypeScript, Vite, Tailwind CSS, Framer Motion, Vitest |
| AI       | Google Gemini API (optional, server-side)                       |
| Infra    | Docker Compose (MongoDB 7 + Express API + React/Nginx)          |

---

## 3. Project Architecture

```text
CodeSystem/
├── backend/                          # Node.js + Express.js + MongoDB API
│   ├── src/
│   │   ├── config/db.js              # Mongoose MongoDB connection
│   │   ├── models/
│   │   │   ├── User.js               # User, profile stats, solved/bookmarked IDs, drafts
│   │   │   └── Submission.js         # Code submission history linked to User
│   │   ├── middleware/
│   │   │   └── authMiddleware.js     # JWT cookie/Bearer verification & global error handler
│   │   ├── controllers/
│   │   │   ├── authController.js     # Register, login, Google OAuth, me, logout, username check
│   │   │   ├── userController.js     # Profile, solved problems, submissions, drafts, bookmarks
│   │   │   └── aiTutorController.js  # Gemini AI DSA tutor endpoint
│   │   ├── routes/
│   │   │   ├── authRoutes.js
│   │   │   ├── userRoutes.js
│   │   │   ├── aiTutorRoutes.js
│   │   │   └── leaderboardRoutes.js
│   │   ├── app.js                    # Express app factory (CORS, JSON, routes, error handler)
│   │   └── server.js                 # Entry point (loads .env, connects MongoDB, listens :8080)
│   ├── tests/api.test.js             # Node test suite for Express endpoints
│   ├── Dockerfile
│   └── package.json
├── frontend/                         # React 18 + TypeScript + Vite + Tailwind
│   ├── src/
│   │   ├── components/               # Dashboard, Learn, Visualizer, Practice, AI Tutor, Profile
│   │   ├── context/                  # ThemeContext, UserContext, VisualizerContext
│   │   ├── engine/                   # Deterministic algorithm execution & dry-run engine
│   │   ├── services/                 # databaseService (REST API + cache), codeDraftService, judgeService
│   │   └── tests/                    # Vitest unit tests
│   └── package.json
├── problems/                         # Topic-wise practice problem bank (source of truth)
├── judge-data/
│   ├── harness/                      # Java/Python judge harness used by the local code judge
│   └── problems/                     # Generated problem bank incl. hidden tests (built by tools/problems/build.py)
├── tools/problems/                   # Problem bank build + validation scripts
├── .code0/                           # Code0 task notes written when Code0 plans were approved
├── CODE0_TASKS.md                    # 4 scoped Code0 VS Code Extension development tasks
├── docker-compose.yml                # MongoDB + Express Backend + React Frontend
├── .env.example                      # Environment variable template
└── README.md
```

### Request Flow

```mermaid
flowchart LR
  UI["React UI (Vite :3000)"] -->|"/api/* (proxy)"| API["Express API (:8080)"]
  UI -->|"/api/judge/*"| Judge["Local judge (Vite plugin)"]
  API --> MW["authMiddleware (JWT cookie / Bearer)"]
  MW --> Ctrl["Controllers"]
  Ctrl --> Models["Mongoose models"]
  Models --> DB[("MongoDB")]
  Ctrl -->|optional| Gemini["Gemini API"]
```

---

## 4. REST API Endpoints (Express.js)

| Method   | Endpoint                     | Description                                          |
|----------|------------------------------|------------------------------------------------------|
| `GET`    | `/api/health`                | Server & MongoDB connection health check             |
| `GET`    | `/api/auth/check-username`   | Validate username format & uniqueness in MongoDB     |
| `POST`   | `/api/auth/register`         | Register user (bcrypt hash + JWT HttpOnly cookie)    |
| `POST`   | `/api/auth/login`            | Authenticate user and issue JWT session              |
| `POST`   | `/api/auth/google`           | Verify Google ID token and sign in / create user     |
| `GET`    | `/api/auth/me`               | Restore authenticated user from session cookie/JWT   |
| `POST`   | `/api/auth/logout`           | Clear session cookie                                 |
| `GET`    | `/api/users/:id`             | Fetch user profile, solved IDs, submissions & drafts |
| `PUT`    | `/api/users/:id/profile`     | Update user stats (XP, level, streak, learning time) |
| `POST`   | `/api/users/:id/solved`      | Record solved problem and award XP                   |
| `POST`   | `/api/users/:id/submissions` | Persist code submission in MongoDB                   |
| `PUT`    | `/api/users/:id/drafts`      | Save code draft for a problem & language             |
| `DELETE` | `/api/users/:id/drafts`      | Clear saved code draft                               |
| `GET`    | `/api/users/:id/bookmarks`   | List bookmarked problem IDs *(Code0 Task 1)*         |
| `POST`   | `/api/users/:id/bookmarks`   | Toggle bookmarked problem *(Code0 Task 1)*           |
| `GET`    | `/api/leaderboard`           | Top 20 learners by XP *(Code0 Task 2)*               |
| `POST`   | `/api/ai-tutor/explain`      | DSA explanation via Gemini API (with local fallback) |

---

## 5. How to Run Locally

### Prerequisites
- Node.js 20+ (22+ recommended)
- MongoDB running locally (`mongodb://127.0.0.1:27017/codesystem`) or a free MongoDB Atlas URI

### 1. Configure Environment
Copy `.env.example` to `.env` in the repository root and set `MONGODB_URI` and `JWT_SECRET` (plus optional `GEMINI_API_KEY` / `GOOGLE_CLIENT_ID`).

### 2. Start Backend (Express + MongoDB)
```bash
cd backend
npm install
npm run dev
```
Backend runs at `http://localhost:8080` (`GET http://localhost:8080/api/health`).

### 3. Start Frontend (React + Vite)
```bash
cd frontend
npm install
npm run dev
```
Frontend runs at `http://localhost:3000` (proxies `/api` to `http://localhost:8080`).

### 4. Run with Docker Compose (MongoDB + Backend + Frontend)
```bash
docker compose up --build
```

---

## 6. Testing & Verification

```bash
# Backend API tests
cd backend && npm test

# Frontend Vitest unit tests
cd frontend && npm run test

# Frontend TypeScript check & production build
cd frontend && npm run build
```

### Latest Results
| Suite | Result |
|-------|--------|
| Backend (`node:test`, 8 tests) | ✅ 8 / 8 passing |
| Frontend (Vitest, 25 tests) | ✅ 25 / 25 passing |
| Frontend `tsc && vite build` | ✅ 0 TypeScript errors |

**Backend coverage:** health check; register `201` / duplicate `409` / invalid email, username, short password `400`; login `200` / wrong password `401`; bookmark list + toggle add/remove + invalid ID `400` + missing user `404`; leaderboard sort, limit, public-field projection (no `email`/`passwordHash`) and `500` error forwarding; unknown route JSON `404`. Mongoose model methods are stubbed so tests run without a live database.

### Bugs Found & Fixed During Testing
- **Local judge broken after the backend migration to Node/Express:** the judge harness and generated problem bank lived under the removed Spring Boot folder (`backend/src/main/resources`), so `localJudge.test.ts` failed with `loadedProblems = 0` and `RUNTIME_ERROR` on reference solutions. Moved them to `judge-data/` and updated `localJudge.ts`, `tools/problems/build.py` and `judgekit.py`.
- **Bookmarks were API-only:** `toggleBookmark` existed in `databaseService.ts` but no UI called it and bookmarks were not hydrated from MongoDB. Added a bookmark button to the Practice Arena (loading, error and signed-out states) and hydration on login.
- **Missing `.env.example`:** the README referenced it but it had been deleted; recreated it with all backend variables (`MONGODB_URI`, `JWT_SECRET`, `CORS_ORIGINS`, ...).

---

## 7. Screenshots / Demo

> Add images to `docs/screenshots/` and they will render below.

| Dashboard | Visualizer | Practice Arena | Profile & Leaderboard |
|-----------|------------|----------------|-----------------------|
| ![Dashboard](docs/screenshots/dashboard.png) | ![Visualizer](docs/screenshots/visualizer.png) | ![Practice](docs/screenshots/practice.png) | ![Profile](docs/screenshots/profile.png) |

**Demo video:** _add link here_

---

## 8. Known Limitations
- **Local Code Judge:** Code execution in Practice Arena runs via the local Vite dev judge middleware (requires `javac`/`java` and Python 3 on PATH) rather than an isolated cloud container sandbox. It is not available in the Docker/Nginx production build.
- **Offline Fallback:** If MongoDB / Express is not running, `databaseService.ts` falls back to browser `localStorage` so the UI remains usable, but cross-device sync requires the Express + MongoDB backend. Bookmarks require the backend.
- **AI Tutor:** Live AI responses require a valid `GEMINI_API_KEY` in `.env`; without it, the endpoint returns a structured fallback message.
- **Authorization:** `/api/users/:id/*` routes validate the ID but do not yet check that the signed-in user owns that ID (`requireAuth` exists but isn't applied to them).
- **Bundle size:** the production JS bundle is ~5.9 MB (problem bank is bundled); route-level code splitting would improve load time.
- **Tests use stubbed Mongoose models:** they validate routes, validation and responses, not real database writes; an in-memory MongoDB integration suite would be the next step.

---

## 9. AI Development Experience — Code0 VS Code Extension

I used the [Code0 VS Code Extension](https://marketplace.visualstudio.com/items?itemName=frigga.code0) on the scoped tasks in [CODE0_TASKS.md](CODE0_TASKS.md). For each task I gave Code0 the goal and the files, reviewed the plan it proposed before approving it, and then checked the result myself with tests, builds and manual API calls. Code0 writes a note to `.code0/tasks/` when a plan is approved (for example, `.code0/tasks/6b1aeca1cefa7ecc43662f7a.md` for Task 3).

> ✏️ **Author note:** before submitting, rewrite the "How Code0 helped" lines below in your own words so they match exactly what you did in Code0.

### Activity 1: Problem Bookmarks API (`GET`/`POST /api/users/:id/bookmarks`)
- **How Code0 helped:** Read `userController.js` and `userRoutes.js` to follow the existing controller and validation pattern, then generated `getBookmarks` and `toggleBookmark` (ObjectId check, non-empty trimmed `problemId`, add/remove on `user.bookmarkedProblemIds`, `{ bookmarkedProblemIds, bookmarked }` response).
- **Independent verification:** Checked that `GET /:id/bookmarks` is registered before `GET /:id`. Confirmed that two `POST` calls with the same `problemId` add and then remove it, that `' arrays '` is stored trimmed, and that a bad ID returns `400`, a blank `problemId` returns `400`, and a missing user returns `404`. All of these are covered by the `bookmark endpoints…` test.
- **Final outcome:** Bookmarks are saved on the MongoDB `User` document and covered by automated tests.

### Activity 2: Public Leaderboard (`GET /api/leaderboard`)
- **How Code0 helped:** Generated the Mongoose query `User.find().sort({ xp: -1, problemsSolved: -1 }).limit(20).select(...)`, mapped the results to a public DTO, and passed errors to the global error handler.
- **Independent verification:** Reviewed the output to make sure `email` and `passwordHash` are never returned. The leaderboard test checks the sort order, the limit of 20, the projection string, the exact response shape, and that a database failure becomes a JSON `500`.
- **Final outcome:** A safe public leaderboard endpoint that is used by the Profile page.

### Activity 3: Frontend Leaderboard Card & Bookmarks UI
- **How Code0 helped:** With an approved plan (`6b1aeca1…`), Code0 added the `getLeaderboard` / `toggleBookmark` helpers to `databaseService.ts`, built a themed `LeaderboardCard.tsx` with loading, empty, error and retry states, rendered it in `ProgressProfileView.tsx`, and added `databaseServiceLeaderboard.test.ts`.
- **Independent verification:** Ran `npm run test` (Vitest) and `npm run build` (`tsc`, 0 errors). During review I found that `toggleBookmark` was never called from the UI, so I added a bookmark button to the Practice Arena (with pending, error and signed-out handling) and loaded bookmarks from MongoDB on login.
- **Final outcome:** The leaderboard and bookmarks both work end to end in the React UI.

### Activity 4: API Testing & Debugging (`backend/tests/api.test.js`)
- **How Code0 helped:** Code0 laid out the test plan for auth (register `201`/`409`/`400`, login `200`/`401`) and pointed out that Mongoose static methods (`User.exists`, `User.create`, `User.findOne`) could be stubbed so the tests run without a database. When Code0 tried to write the file, it refused because the project folder was not a checkout it recognized ("CodeZero edits the organisation's repositories and not home directories"). I worked around this by writing the tests outside Code0, in the same folder.
- **Independent verification:** `cd backend && npm test` passes 8/8. I checked that registration stores a bcrypt hash (not the plain password), that the `codesystem_session` cookie is set, that the duplicate-username path never calls `User.create`, and that validation rejects bad input before any database query.
- **Final outcome:** Automated coverage of the main API workflows, plus a lesson learned: Code0 must be opened on a proper repository checkout.

### Activity 5: Debugging the Broken Local Judge
- **How Code0 helped:** Helped trace where `localJudge.ts` loads its problem bank and harness from, and found that both pointed at the removed Spring Boot `backend/src/main/resources` folder.
- **Independent verification:** Before the fix, `localJudge.test.ts` failed (`loadedProblems = 0`, `RUNTIME_ERROR`). After moving the assets to `judge-data/` and updating `localJudge.ts`, `build.py` and `judgekit.py`, all 25 Vitest tests pass, and Java and Python reference solutions for *Two Sum* are `ACCEPTED`.
- **Final outcome:** Run and Submit work again in the Practice Arena.
