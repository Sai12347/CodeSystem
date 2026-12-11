# CodeSystem — Interactive DSA Learning Platform (MERN Stack)

> A full-stack **MERN (MongoDB, Express.js, React.js, Node.js)** web application built to help students learn and practice Data Structures & Algorithms through interactive step-by-step visualizations, a coding practice arena with visible and hidden test cases, gamified progress tracking, and an AI DSA tutor.

---

## 1. Problem Statement & Core Workflows

### Problem Solved
Students learning Data Structures & Algorithms often struggle to connect abstract theory with how algorithms mutate memory step-by-step, and lack a unified workspace that combines visual dry runs, coding practice, progress persistence, and guided hints.

### Core Features & User Workflows
1. **Authentication & Session Management:** Register with unique username/email validation, sign in with email/username + `bcryptjs`-hashed password or verified Google Sign-In, and persist sessions via HttpOnly JWT cookies (`codesystem_session`) with owner-verified account routes (`requireSelf`).
2. **Learn & Interactive Visualizer:** Browse categorized DSA topics, step through algorithms with synchronized Java/Python code highlighting, live variable inspection, playback speed controls, and Predict mode.
3. **Practice Arena & Live Code Judge:** Solve 1,500+ topic-wise problems with visible and hidden test cases, run/submit solutions against the built-in judge (`/api/judge/*`), auto-save code drafts per problem/language in MongoDB, and track submission history.
4. **Gamified Progress, Bookmarks & Leaderboard:** Earn XP, level up, track streaks, bookmark problems directly from the Practice Arena (stored in MongoDB), and compare rankings on the public `/api/leaderboard`.
5. **AI DSA Tutor:** Ask conceptual or debugging questions powered by the Google Gemini API (`gemini-2.5-flash`) with an automatic structured fallback when `GEMINI_API_KEY` is unset.

---

## 2. Technology Stack (MERN)

| Layer | Technology |
|---|---|
| Database | **MongoDB** (Mongoose ODM, with graceful in-memory fallback when offline) |
| Backend | **Node.js 22**, **Express.js**, JWT (`jsonwebtoken`), `bcryptjs`, `cookie-parser`, `cors` |
| Frontend | **React 18**, TypeScript, Vite, Tailwind CSS, Framer Motion, Vitest |
| Code Judge | Built-in local Python 3 / Java 21 execution harness (`/api/judge/*`) |
| AI | Google Gemini API (server-side, optional) |
| Infra & CI | Docker Compose (MongoDB 7 + Express API + React/Nginx), GitHub Actions |

---

## 3. Project Architecture

```text
CodeSystem/
├── package.json                      # Root npm workspaces (frontend + backend) & unified scripts
├── backend/                          # Node.js + Express.js + MongoDB API
│   ├── src/
│   │   ├── config/
│   │   │   ├── db.js                 # Mongoose MongoDB connection (fail-fast bufferCommands: false)
│   │   │   └── memoryStore.js        # In-memory fallback store when MongoDB is unavailable
│   │   ├── models/
│   │   │   ├── User.js               # User profile, stats, solved/bookmarked IDs, codeDrafts Map
│   │   │   └── Submission.js         # Code submission history linked to User via ObjectId
│   │   ├── middleware/
│   │   │   └── authMiddleware.js     # JWT cookie/Bearer auth, requireSelf ownership guard, global error handler
│   │   ├── controllers/
│   │   │   ├── authController.js     # Register, login, verified Google OAuth, me, logout, username check
│   │   │   ├── userController.js     # Profile, solved problems, submissions, drafts, bookmarks
│   │   │   └── aiTutorController.js  # Gemini AI DSA tutor endpoint
│   │   ├── routes/
│   │   │   ├── authRoutes.js
│   │   │   ├── userRoutes.js         # Protected by requireSelf
│   │   │   ├── aiTutorRoutes.js
│   │   │   ├── leaderboardRoutes.js
│   │   │   └── judgeRoutes.js        # /api/judge/{health,run,submit}
│   │   ├── app.js                    # Express app factory (CORS allowlist, JSON, API routes, SPA static serve)
│   │   └── server.js                 # Entry point (loads .env, connects MongoDB or fallback, listens :3000)
│   ├── tests/api.test.js             # Node test suite for Express endpoints, auth, and validation
│   ├── Dockerfile
│   └── package.json
├── frontend/                         # React 18 + TypeScript + Vite + Tailwind
│   ├── judge/localJudge.ts           # Deterministic Java/Python test runner & output comparator
│   ├── src/
│   │   ├── components/               # Dashboard, Learn, Visualizer, Practice, Companies, AI Tutor, Profile
│   │   ├── context/                  # ThemeContext, UserContext, VisualizerContext
│   │   ├── engine/                   # Deterministic algorithm execution & dry-run engine
│   │   ├── services/                 # databaseService (REST API + cache), codeDraftService, judgeService
│   │   └── tests/                    # Vitest unit tests
│   └── package.json
├── problems/                         # Topic-wise practice problem definitions
├── judge-data/
│   ├── harness/                      # Java/Python judge execution harness
│   └── problems/                     # Generated judge problem bank incl. hidden tests
├── docs/screenshots/                 # Captured application screenshots
├── .code0/                           # Code0 task plans recorded during development
├── CODE0_TASKS.md                    # Scoped Code0 VS Code Extension development tasks
├── docker-compose.yml                # MongoDB + Express Backend + React Frontend
├── .env.example                      # Environment variable template
└── README.md
```

### Request Flow

```mermaid
flowchart LR
  UI["React UI (SPA)"] -->|"/api/*"| API["Express Server (:3000)"]
  API --> MW["authMiddleware (JWT cookie/Bearer + requireSelf)"]
  MW --> Ctrl["Controllers & Judge Routes"]
  Ctrl --> Models["Mongoose Models (User, Submission)"]
  Models --> DB[("MongoDB / In-Memory Fallback")]
  Ctrl --> Judge["Local Judge (Python 3 / Java 21)"]
  Ctrl -->|optional| Gemini["Gemini API"]
```

---

## 4. REST API Endpoints (Express.js)

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `GET` | `/api/health` | Public | Server, database, and integration health check |
| `GET` | `/api/auth/check-username` | Public | Validate username format & uniqueness |
| `POST` | `/api/auth/register` | Public | Register user (`bcryptjs` hash + JWT HttpOnly cookie) |
| `POST` | `/api/auth/login` | Public | Authenticate user and issue JWT session cookie |
| `POST` | `/api/auth/google` | Public | Verify Google ID token (`aud`, `iss`, `email_verified`) and sign in |
| `GET` | `/api/auth/me` | Cookie/JWT | Restore authenticated user from session |
| `POST` | `/api/auth/logout` | Public | Clear session cookie |
| `GET` | `/api/users/:id` | `requireSelf` | Fetch user profile, solved IDs, bookmarks, submissions & drafts |
| `PUT` | `/api/users/:id/profile` | `requireSelf` | Update validated user stats (XP, level, streak, learning time) |
| `POST` | `/api/users/:id/solved` | `requireSelf` | Record solved problem and award XP |
| `POST` | `/api/users/:id/submissions` | `requireSelf` | Validate & persist code submission in MongoDB |
| `PUT` | `/api/users/:id/drafts` | `requireSelf` | Save code draft for a problem & language |
| `DELETE` | `/api/users/:id/drafts` | `requireSelf` | Clear saved code draft |
| `GET` | `/api/users/:id/bookmarks` | `requireSelf` | List bookmarked problem IDs *(Code0 Task 1)* |
| `POST` | `/api/users/:id/bookmarks` | `requireSelf` | Toggle bookmarked problem *(Code0 Task 1)* |
| `GET` | `/api/leaderboard` | Public | Top 20 learners by XP with public-only fields *(Code0 Task 2)* |
| `POST` | `/api/ai-tutor/explain` | Public | DSA explanation via Gemini API (with local fallback) |
| `GET` | `/api/judge/health` | Public | Loaded problem count and Python/Java toolchain status |
| `POST` | `/api/judge/run` | Public | Execute code against visible sample tests |
| `POST` | `/api/judge/submit` | Public | Execute code against all visible + hidden tests |

---

## 5. Setup & Running Locally

### Prerequisites
- **Node.js 22+** and **npm 10+**
- **MongoDB** running locally (`mongodb://127.0.0.1:27017/codesystem`) or a MongoDB Atlas URI *(optional — if `MONGODB_URI` is unset or unreachable, the server automatically starts with an in-memory fallback store so all features remain testable)*
- **Python 3** (and optionally **Java 21 JDK**) on `PATH` for the Practice Arena code judge

### 1. Configure Environment
Copy `.env.example` to `.env` in the repository root and set `MONGODB_URI` and a cryptographically random 256-bit `JWT_SECRET` (generate one with `node -e "console.log(require('crypto').randomBytes(32).toString('base64'))"`), plus optional `GEMINI_API_KEY` and `GOOGLE_CLIENT_ID`.

### 2. Install Dependencies & Build (Root Workspace)
```bash
npm install
npm run build
```

### 3. Start the Full-Stack Application
```bash
npm run dev
```
This serves both the built React frontend and the Express API on `http://localhost:3000` (`GET http://localhost:3000/api/health`).

### 4. Alternative: Run with Docker Compose (MongoDB + Backend + Frontend)
```bash
docker compose up --build
```

---

## 6. Testing & Verification

```bash
# Backend Express API tests (Node built-in test runner)
npm test --workspace=codesystem-backend

# Frontend Vitest unit tests
npm test --workspace=codesystem-frontend

# TypeScript type-check & production bundle build
npm run lint
npm run build
```

### Verification Coverage
- **Backend (`backend/tests/api.test.js`, 8/8 passing):** Health check; register `201` / duplicate `409` / invalid email, username, short password `400`; login `200` / wrong password `401`; `requireSelf` auth enforcement (`401` unauthenticated, `403` cross-user access); bookmark list & toggle add/remove with whitespace trimming and invalid input `400`; submission language validation (`400` on unsupported language); Google auth rejection of unverified email-only payloads (`400`); leaderboard sort order, limit, public-field projection (no `email`/`passwordHash`), and `500` error forwarding; unknown API route JSON `404`.
- **Frontend (Vitest):** Algorithm execution engine, auth & code draft persistence, leaderboard & bookmark API client tests, and dynamic dry-run validation across all 1,580 problems.
- **TypeScript & Build:** `tsc --noEmit` and `vite build` pass with 0 errors.

### Bugs Found & Fixed During Testing
1. **Unauthenticated user routes & spoofable Google fallback:** Added `requireSelf` JWT + ownership middleware to all `/api/users/:id/*` endpoints, enforced `credential` verification (`iss`, `aud`, `email_verified`) on `/api/auth/google`, tightened CORS origin validation, and rejected invalid submission languages instead of silently coercing them to `java`.
2. **Broken local code judge after Node/Express migration:** Relocated judge harness and problem bank to `judge-data/` and exposed `/api/judge/*` directly on Express so Python/Java execution works reliably in both dev and production builds.
3. **Bookmarks were API-only:** Connected `toggleBookmark` to the Practice Arena UI with loading/error/signed-out states and MongoDB hydration on login.
4. **Render Docker build context failure:** Fixed Render deployment configuration by setting Root Directory to `backend` and Dockerfile Path to `Dockerfile` (resolving `COPY src ./src` failure) and added a `GET /` JSON response when running backend-only.

---

## 7. Screenshots

| Dashboard | Algorithm Visualizer |
|---|---|
| ![Dashboard](docs/screenshots/dashboard.png) | ![Visualizer](docs/screenshots/visualizer.png) |

| Practice Arena (Live Judge Verdict) | Profile & Leaderboard |
|---|---|
| ![Practice Arena](docs/screenshots/practice.png) | ![Profile & Leaderboard](docs/screenshots/profile.png) |

---

## 8. Known Limitations
- **Local Code Judge Runtime:** Code execution in Practice Arena runs locally via Node child processes (`python3` and `javac`/`java` on `PATH`) rather than an isolated container sandbox. Environments without a JDK installed support Python execution only.
- **Offline / In-Memory Fallback:** If `MONGODB_URI` is not configured or MongoDB is unreachable, the server uses an in-memory fallback store so all workflows remain functional, but data resets on server restart until connected to a live MongoDB instance.
- **AI Tutor:** Live AI explanations require a valid `GEMINI_API_KEY` in `.env`; without it, the endpoint returns a structured fallback response.
- **Test Mocking:** Backend unit tests stub Mongoose static methods so CI runs without requiring a live MongoDB daemon; adding a MongoDB Memory Server integration suite is a logical next step.
- **Bundle Size:** The problem bank JSON files are bundled into the frontend; lazy-loading topic files per route would reduce initial JS download size.

---

## 9. AI Development Experience — Code0 VS Code Extension

Throughout development, I used the [Code0 VS Code Extension](https://marketplace.visualstudio.com/items?itemName=frigga.code0) to analyze the MERN codebase, plan and implement backend and frontend features, and troubleshoot production deployment. Below are **5 specific activities** where I used Code0, what I independently verified, and the final outcome:

### Activity 1: End-to-End MERN Architecture & Security/Validation Audit
- **How Code0 helped:** Asked Code0 to trace the full request lifecycle across `frontend/src/services/databaseService.ts`, `backend/src/app.js`, `backend/src/middleware/authMiddleware.js`, and the Mongoose `User`/`Submission` models, and to identify validation and error-handling gaps. Code0 surfaced concrete issues including unauthenticated `/api/users/:id/*` routes, the unverified email-only fallback in `/api/auth/google`, the permissive CORS callback, and silent language coercion in `saveSubmission`.
- **Independent verification:** Reviewed each flagged file directly against the audit report, then implemented `requireSelf` ownership checks on `/api/users/:id/*`, enforced Google ID token verification (`iss`, `aud`, `email_verified`), fixed CORS allowlist enforcement, and added strict submission language validation with new `401`/`403`/`400` test cases in `backend/tests/api.test.js`.
- **Final outcome:** Closed the major authorization and input-validation gaps across the Express API and verified every new guard with automated tests.

### Activity 2: Problem Bookmarks API (`GET`/`POST /api/users/:id/bookmarks`)
- **How Code0 helped:** Used Code0 on Task 1 (`CODE0_TASKS.md`) to inspect `userController.js` and `userRoutes.js`, implement `getBookmarks` and `toggleBookmark` with MongoDB ObjectId and non-empty `problemId` validation, and scaffold automated HTTP tests in `backend/tests/api.test.js`.
- **Independent verification:** Verified route ordering (`/:id/bookmarks` registered before `/:id`), ran `npm test` in `backend/`, and confirmed via automated tests and browser testing that toggling the same `problemId` adds then removes it, trims whitespace, and returns `400`/`401`/`403` appropriately.
- **Final outcome:** Persistent bookmarking on the `User` document working end-to-end from Practice Arena to the backend API.

### Activity 3: Public Leaderboard Endpoint (`GET /api/leaderboard`)
- **How Code0 helped:** Used Code0 on Task 2 to implement `backend/src/routes/leaderboardRoutes.js` querying `User.find().sort({ xp: -1, problemsSolved: -1 }).limit(20)` with an explicit projection returning only public profile fields and forwarding database errors via `next(err)`.
- **Independent verification:** Checked the response schema and ran `npm test` in `backend/` to verify sorting order, limit of 20, strict exclusion of `email` and `passwordHash`, and JSON `500` error handling on database failures.
- **Final outcome:** A safe, sorted public leaderboard API ready for consumption by the React profile view.

### Activity 4: Frontend Leaderboard Card & Bookmarks Service Integration (Plan `6b1aeca1cefa7ecc43662f7a`)
- **How Code0 helped:** Used Code0's planning workflow (`.code0/tasks/6b1aeca1cefa7ecc43662f7a.md`) to review and approve a scoped plan before edits. Code0 added `getLeaderboard()` and `toggleBookmark()` to `databaseService.ts`, built `LeaderboardCard.tsx` with loading, empty, error, and retry states matching the Tailwind light/dark theme, mounted it in `ProgressProfileView.tsx`, and wrote Vitest tests in `databaseServiceLeaderboard.test.ts`.
- **Independent verification:** Ran `npm --prefix frontend test` and `npm --prefix frontend run build` (`tsc` + `vite build`), verified the rendered leaderboard in the browser, and wired the Practice Arena bookmark button plus login hydration so bookmarks work end-to-end in the UI.
- **Final outcome:** Profile Leaderboard and Practice Arena bookmarks fully integrated with zero TypeScript errors and passing unit tests.

### Activity 5: Production Deployment, JWT Secret Hardening & Docker Troubleshooting
- **How Code0 helped:** Used Code0 interactively while deploying the Express backend on Render—confirming 256-bit random `JWT_SECRET` generation (`crypto.randomBytes(32)`), diagnosing a Docker build failure on `COPY src ./src` caused by mismatched build context (`Root Directory` vs `Dockerfile Path`), and clarifying why visiting `/` on a backend-only deploy showed `Cannot GET /`.
- **Independent verification:** Updated deployment settings (`Root Directory: backend`, `Dockerfile Path: Dockerfile`), tested `/api/health`, added a friendly `GET /` JSON status fallback in `backend/src/app.js` for backend-only deployments, and updated `.github/workflows/ci.yml` to run the Node 22 MERN test and build pipeline.
- **Final outcome:** Resolved Docker build and routing issues and ensured the repository builds and boots cleanly both locally and in cloud deployments.
