# CodeSystem — Interactive DSA Learning & Multi-Language Coding Platform (MERN Stack)

> A full-stack **MERN (MongoDB, Express.js, React.js, Node.js)** web application that helps students learn and practice Data Structures & Algorithms through interactive step-by-step visualizations, a 13-language coding practice arena with visible and hidden test cases, MongoDB-backed progress tracking, a public leaderboard, and a live Gemini AI DSA Tutor.
>
> **Live Demo:** [https://codesystem.onrender.com](https://codesystem.onrender.com)

---

## 1. Problem Statement & Core Workflows

### Practical Problem Solved
Students preparing for technical interviews and university DSA coursework often jump between disconnected tools: textbook notes, static visualizations, separate online compilers, spreadsheets to track solved problems, and external AI chat windows. **CodeSystem** unifies these workflows into a single full-stack MERN workspace where learners can visualize algorithms step-by-step, write and run solutions in 13 languages against automated test suites, save drafts and bookmarks to MongoDB, track XP and streaks, and ask an AI tutor for conceptual hints.

### Core Features & User Workflows
1. **Authentication & Account Management**
   - Register with validated username/email rules and `bcryptjs`-hashed passwords, or sign in with verified Google OAuth.
   - Sessions are persisted via `HttpOnly` JWT cookies (`codesystem_session`) and Bearer headers, with strict ownership verification (`requireSelf`) on all `/api/users/:id/*` endpoints.
2. **Learn DSA & Interactive Algorithm Visualizer**
   - Study structured DSA modules and step forward/backward through deterministic algorithm dry runs with synchronized code highlighting, live variable inspection, custom test inputs, playback speed controls, and Predict Mode.
3. **Practice Arena, Company Practice & 13-Language Code Judge**
   - Practice 1,500+ curated topic-wise and company-tagged DSA problems with visible sample tests and hidden evaluation suites via `/api/judge/run` and `/api/judge/submit`.
   - Switch smoothly across **13 languages** (**Java 21, Python 3, C++ 17, C 11, JavaScript, TypeScript, Go, Rust, C# (.NET), Kotlin, Swift, Ruby, PHP**) using a scrollable vertical language dropdown with one-by-one Previous/Next steppers and auto-generated idiomatic starter code.
   - Code drafts are auto-saved per problem and language, and submission history is persisted in MongoDB.
4. **Bookmarks, Progress Tracking & Public Leaderboard**
   - Bookmark problems directly from the Practice Arena (`GET`/`POST /api/users/:id/bookmarks`), earn XP and streaks upon solving problems, and view top learners via `GET /api/leaderboard` (returning strictly public fields—never emails or password hashes).
5. **Live Gemini AI DSA Tutor**
   - Ask conceptual, complexity, or debugging questions via `POST /api/ai-tutor/explain`, backed by the official server-side `@google/genai` SDK (`gemini-4-hydrogen`).

---

## 2. Technologies Used

| Layer | Technologies |
|---|---|
| **Database** | **MongoDB** & **Mongoose ODM** (`User` and `Submission` schemas, with automatic in-memory fallback if `MONGODB_URI` is unset/unreachable) |
| **Backend** | **Node.js 22**, **Express.js**, `jsonwebtoken`, `bcryptjs`, `cookie-parser`, `cors`, `dotenv` |
| **Frontend** | **React 18**, TypeScript, Vite, Tailwind CSS, Framer Motion, Lucide Icons |
| **Code Execution** | Hybrid multi-language judge (`localJudge.ts`) combining local toolchains (`python3`, `g++`, `gcc`, `node`, `tsx`) with **OnlineCompiler.io** (`ONLINECOMPILER_API_KEY`) for all 13 languages |
| **AI Integration** | **Google Gemini API** via `@google/genai` (`gemini-4-hydrogen`, server-side only) |
| **Testing & Tooling** | Node built-in test runner (`node:test`), **Vitest**, TypeScript (`tsc --noEmit`), Docker Compose, GitHub Actions CI |

---

## 3. Application Architecture

### Directory Structure
```text
CodeSystem/
├── package.json                                # Root npm workspaces (frontend + backend) & scripts
├── backend/                                    # Node.js + Express.js + MongoDB API
│   ├── src/
│   │   ├── config/
│   │   │   ├── db.js                           # Mongoose MongoDB Atlas/local connection (5s timeout, fail-fast)
│   │   │   └── memoryStore.js                  # In-memory fallback store when MongoDB is unavailable
│   │   ├── models/
│   │   │   ├── User.js                         # User profile, stats, solved/bookmarked IDs, codeDrafts Map
│   │   │   └── Submission.js                   # Code submission history linked to User via ObjectId
│   │   ├── middleware/
│   │   │   └── authMiddleware.js               # JWT cookie/Bearer auth, requireSelf ownership guard, error handler
│   │   ├── controllers/
│   │   │   ├── authController.js               # Register, login, verified Google OAuth, me, logout, username check
│   │   │   ├── userController.js               # Profile, solved problems, submissions, drafts, bookmarks
│   │   │   └── aiTutorController.js            # Server-side @google/genai AI Tutor controller
│   │   ├── routes/
│   │   │   ├── authRoutes.js
│   │   │   ├── userRoutes.js                   # Protected by requireSelf
│   │   │   ├── aiTutorRoutes.js
│   │   │   ├── leaderboardRoutes.js
│   │   │   └── judgeRoutes.js                  # /api/judge/{health,run,submit}
│   │   ├── app.js                              # Express app factory (CORS allowlist, JSON, routes, SPA static serve)
│   │   └── server.js                           # Entry point (loads .env, connects MongoDB, listens on :3000)
│   ├── tests/
│   │   ├── api.test.js                         # Express API, auth, validation, bookmarks & leaderboard tests
│   │   └── onlineCompiler.test.js              # Multi-language harness, SSRF guard, secret redaction & health tests
│   ├── Dockerfile
│   └── package.json
├── frontend/                                   # React 18 + TypeScript + Vite + Tailwind CSS
│   ├── judge/localJudge.ts                     # Hybrid 13-language judge orchestrator & output comparator
│   ├── src/
│   │   ├── components/                         # Dashboard, Learn, Visualizer, Practice, Company Practice, AI Tutor, Profile
│   │   │   └── common/LanguageSelector.tsx     # Scrollable 13-language vertical dropdown + one-by-one steppers
│   │   ├── context/                            # ThemeContext, UserContext, VisualizerContext
│   │   ├── engine/                             # Deterministic algorithm execution & dry-run engine
│   │   ├── services/                           # databaseService, codeDraftService, judgeService
│   │   ├── utils/languageSupport.ts            # 13-language registry & idiomatic starter-code generators
│   │   └── tests/                              # Vitest unit test suites
│   └── package.json
├── judge-data/
│   ├── harness/                                # Single-file execution harnesses & OnlineCompiler.io client
│   │   └── multilang/                          # Generators for C++, C, JS, TS, Go, Rust, C#, Kotlin, Swift, Ruby, PHP
│   └── problems/                               # Problem bank with visible & hidden test suites
├── problems/                                   # Topic-wise practice problem definitions
├── docs/screenshots/                           # Application UI screenshots
├── .code0/                                     # Code0 task plans recorded during development
├── CODE0_TASKS.md                              # Scoped Code0 VS Code Extension development tasks
├── docker-compose.yml                          # MongoDB 7 + Express Backend + React Frontend
├── .env.example                                # Environment variable template (no secrets committed)
└── README.md
```

### Request & Data Flow
```mermaid
flowchart LR
  UI["React 18 SPA (Vite + Tailwind)"] -->|"/api/*"| API["Express.js Server (:3000)"]
  API --> MW["authMiddleware (JWT Cookie/Bearer + requireSelf)"]
  MW --> Ctrl["Controllers & Judge Routes"]
  Ctrl --> Models["Mongoose Models (User, Submission)"]
  Models --> DB[("MongoDB Atlas / Local DB")]
  Ctrl --> Judge["Hybrid Judge (Local + OnlineCompiler.io: 13 Languages)"]
  Ctrl --> Gemini["Google Gemini API (@google/genai)"]
```

### REST API Reference (Express.js)

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `GET` | `/api/health` | Public | Server stack, MongoDB connection mode, Gemini & Google OAuth status |
| `GET` | `/api/auth/check-username` | Public | Validate username format & availability |
| `POST` | `/api/auth/register` | Public | Register user (`bcryptjs` hash + `HttpOnly` JWT cookie) |
| `POST` | `/api/auth/login` | Public | Authenticate user and issue JWT session cookie |
| `POST` | `/api/auth/google` | Public | Verify Google ID token (`aud`, `iss`, `email_verified`) and sign in |
| `GET` | `/api/auth/me` | Cookie/JWT | Restore authenticated user session |
| `POST` | `/api/auth/logout` | Public | Clear session cookie |
| `GET` | `/api/users/:id` | `requireSelf` | Fetch profile, solved problems, bookmarks, submissions, and saved drafts |
| `PUT` | `/api/users/:id/profile` | `requireSelf` | Update validated stats (XP, level, streak, learning time) |
| `POST` | `/api/users/:id/solved` | `requireSelf` | Mark problem solved and award XP |
| `POST` | `/api/users/:id/submissions` | `requireSelf` | Validate against 13-language allowlist and save submission to MongoDB |
| `PUT` | `/api/users/:id/drafts` | `requireSelf` | Auto-save code draft per problem and language |
| `DELETE` | `/api/users/:id/drafts` | `requireSelf` | Clear saved code draft |
| `GET` | `/api/users/:id/bookmarks` | `requireSelf` | List bookmarked problem IDs *(Code0 Task 1)* |
| `POST` | `/api/users/:id/bookmarks` | `requireSelf` | Toggle bookmarked problem in MongoDB *(Code0 Task 1)* |
| `GET` | `/api/leaderboard` | Public | Top 20 learners by XP with public-only projection *(Code0 Task 2)* |
| `POST` | `/api/ai-tutor/explain` | Public | Live DSA explanation powered by `@google/genai` (`gemini-4-hydrogen`) |
| `GET` | `/api/judge/health` | Public | Loaded problem count and availability across all 13 languages |
| `POST` | `/api/judge/run` | Public | Run user code against visible sample tests |
| `POST` | `/api/judge/submit` | Public | Evaluate user code against all visible + hidden tests |

---

## 4. Setup & Installation Instructions

### Prerequisites
- **Node.js 22+** and **npm 10+**
- **MongoDB** (a free [MongoDB Atlas](https://www.mongodb.com/atlas) cluster `mongodb+srv://...` or local MongoDB at `mongodb://127.0.0.1:27017/codesystem`)
- **Optional external API keys** (all kept strictly server-side in `.env` or deployment secrets):
  - `GEMINI_API_KEY` from [Google AI Studio](https://aistudio.google.com/apikey) to enable the live Gemini AI Tutor
  - `ONLINECOMPILER_API_KEY` from [OnlineCompiler.io](https://onlinecompiler.io/) to enable cloud execution across all 13 languages (local `python3`, `g++`, `gcc`, `node` runtimes also work out of the box)
  - `GOOGLE_CLIENT_ID` / `VITE_GOOGLE_CLIENT_ID` if enabling Google Sign-In

### Step 1: Clone & Install Dependencies
```bash
git clone https://github.com/Sai12347/CodeSystem.git
cd CodeSystem
npm install
```

### Step 2: Configure Environment Variables
Copy `.env.example` to `.env` in the repository root:
```bash
cp .env.example .env
```
Populate `.env`:
```env
PORT=3000
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
MONGODB_URI=mongodb+srv://<user>:<password>@<cluster>.mongodb.net/codesystem?retryWrites=true&w=majority
JWT_SECRET=<generate-with-crypto-randomBytes-32>
GEMINI_API_KEY=<your-google-ai-studio-api-key>
GEMINI_MODEL=gemini-4-hydrogen
ONLINECOMPILER_API_KEY=<your-onlinecompiler-api-key>
ONLINECOMPILER_API_URL=https://api.onlinecompiler.io/api/run-code-sync/
JUDGE_EXECUTION_MODE=auto
GOOGLE_CLIENT_ID=
VITE_GOOGLE_CLIENT_ID=
```
Generate a strong 256-bit `JWT_SECRET`:
```bash
node -e "console.log(require('crypto').randomBytes(32).toString('base64'))"
```

> **Security note:** Never commit `.env` or expose `GEMINI_API_KEY`, `ONLINECOMPILER_API_KEY`, `MONGODB_URI`, or `JWT_SECRET` in client-side code (`VITE_*`). All secrets are read exclusively on the Node/Express server.

### Step 3: Build & Run the Application
```bash
# Build the React frontend bundle
npm run build

# Start the unified full-stack server (serves React SPA + Express API on port 3000)
npm run dev
```
Open **`http://localhost:3000`** in your browser.
- Verify backend + MongoDB + Gemini status: `GET http://localhost:3000/api/health`
- Verify 13-language judge status: `GET http://localhost:3000/api/judge/health`

### Alternative: Run with Docker Compose (MongoDB + Backend + Frontend)
```bash
docker compose up --build
```

---

## 5. Testing, Debugging & Known Limitations

### Running Automated Tests & Checks
```bash
# Run all backend & frontend automated tests
npm test

# TypeScript type-check & production bundle build
npm run lint
npm run build
```

### Verification Coverage
- **Backend (`backend/tests/api.test.js` & `backend/tests/onlineCompiler.test.js` — 13/13 passing):**
  - Health endpoint MERN metadata and CORS allowlist enforcement.
  - Registration (`201 Created`, duplicate `409 Conflict`, invalid email/username/password `400 Bad Request`) and login (`200 OK`, wrong password `401 Unauthorized`).
  - `requireSelf` authorization (`401` unauthenticated, `403` cross-user access), bookmark list & toggle persistence, safe `avatarUrl` validation, and strict 13-language submission & draft allowlist (`400` on unsupported languages such as `cobol`).
  - Public leaderboard sort order (`xp: -1, problemsSolved: -1`), limit of 20, zero sensitive fields (`email`/`passwordHash` excluded), and `500` error forwarding.
  - OnlineCompiler HTTPS-only host blocking, secret redaction on upstream errors, single-file harness bundling across languages, and 13-language judge health checks.
- **Frontend (Vitest — 29/29 passing across 7 suites):**
  - 13-language registry validation & starter generation (`languageSupport.test.ts`), balanced company tracks with 220–460 unique problems per company (`companyCatalog.test.ts`), and local judge execution (`localJudge.test.ts`).
  - Deterministic algorithm engine, auth & code draft persistence, leaderboard/bookmark API client tests, and dynamic dry-run validation across all 1,580 problems.
- **TypeScript & Build:** `tsc --noEmit` and `vite build` pass with zero errors.

### Bugs Identified & Fixed During Development
1. **Authorization & Input-Validation Gaps:** Added `requireSelf` JWT + ownership enforcement on `/api/users/:id/*`, verified Google ID tokens (`iss`, `aud`, `email_verified`), tightened CORS allowlist handling, and rejected invalid submission languages with HTTP `400` instead of silently coercing them to `java`.
2. **Unified Judge Integration:** Relocated the judge harnesses and problem bank to `judge-data/` and wired `/api/judge/*` on Express with hybrid local + OnlineCompiler.io routing so all 13 languages execute cleanly in both development and production builds.
3. **Bookmarks End-to-End Wiring:** Connected the Practice Arena bookmark button to `POST /api/users/:id/bookmarks` with loading/error/signed-out states and MongoDB hydration on login.
4. **Docker Build Context & Deployment Routing:** Fixed Docker build context (`backend/Dockerfile`) and added a friendly root JSON status fallback when running backend-only deployments.

### Known Limitations
- **Offline / In-Memory Fallback:** If `MONGODB_URI` is unset or MongoDB is unreachable, the server falls back to an in-memory store so the UI remains testable, but data resets on restart until connected to a live MongoDB instance.
- **AI Tutor Configuration:** `POST /api/ai-tutor/explain` requires a valid server-side `GEMINI_API_KEY`; without it, the endpoint intentionally returns HTTP `503` with setup guidance rather than fabricating an AI response.
- **Cloud vs. Local Language Runtimes:** Local execution supports `python`, `cpp`, `c`, `javascript`, and `typescript` out of the box when their system binaries are installed; executing `java`, `go`, `rust`, `csharp`, `kotlin`, `swift`, `ruby`, and `php` requires `ONLINECOMPILER_API_KEY` (or the corresponding local compilers) and currently targets function-style problems for the 6 newest languages.
- **Unit Test Mocking:** Backend tests stub Mongoose static methods so CI runs without requiring a live MongoDB daemon; adding an ephemeral MongoDB Memory Server integration suite is a clear next step.
- **Initial Bundle Size:** Problem bank JSON datasets are currently bundled into the frontend; route-level lazy loading per topic would further reduce initial JavaScript payload size.

---

## 6. Screenshots & Demonstration

| Dashboard | Algorithm Visualizer |
|---|---|
| ![Dashboard](docs/screenshots/dashboard.png) | ![Visualizer](docs/screenshots/visualizer.png) |

| Practice Arena (Live Judge Verdict) | Profile & Leaderboard |
|---|---|
| ![Practice Arena](docs/screenshots/practice.png) | ![Profile & Leaderboard](docs/screenshots/profile.png) |

> **Live Deployment & Links:**
> - **Live Demo URL:** [https://codesystem.onrender.com](https://codesystem.onrender.com)
> - **Live API Health:** [https://codesystem.onrender.com/api/health](https://codesystem.onrender.com/api/health)
> - **GitHub Repository:** [https://github.com/Sai12347/CodeSystem](https://github.com/Sai12347/CodeSystem)

---

## 7. AI Development Experience — Code0 VS Code Extension

Throughout development, I used the **[Code0 VS Code Extension](https://marketplace.visualstudio.com/items?itemName=frigga.code0)** (`frigga.code0`) to analyze the MERN codebase, plan and implement backend APIs and React components, write tests, and troubleshoot deployment issues. Below are **5 specific tasks** where I used Code0, what I independently verified, and the final outcome:

### Task 1: End-to-End MERN Architecture & Security/Validation Audit
- **How Code0 helped:** Asked Code0 to trace the full request lifecycle across `frontend/src/services/databaseService.ts`, `backend/src/app.js`, `backend/src/middleware/authMiddleware.js`, and the Mongoose `User` / `Submission` models to uncover validation and security gaps. Code0 flagged unauthenticated `/api/users/:id/*` routes, an unverified email-only Google auth fallback, permissive CORS handling, and silent language coercion in `saveSubmission`.
- **Independent verification:** Audited every flagged file directly, implemented `requireSelf` ownership checks on `/api/users/:id/*`, enforced Google ID token verification (`iss`, `aud`, `email_verified`), tightened CORS origin validation, and wrote automated `401`/`403`/`400` test cases in `backend/tests/api.test.js`.
- **Final outcome:** Closed the key authorization and input-validation gaps across the Express API with automated regression tests.

### Task 2: Problem Bookmarks API (`GET`/`POST /api/users/:id/bookmarks`)
- **How Code0 helped:** Used Code0 on Task 1 (`CODE0_TASKS.md`) to inspect `userController.js` and `userRoutes.js`, implement `getBookmarks` and `toggleBookmark` with ObjectId and non-empty `problemId` validation, and scaffold HTTP tests in `backend/tests/api.test.js`.
- **Independent verification:** Verified route registration order (`/:id/bookmarks` before `/:id`), ran `npm test --workspace=codesystem-backend`, and confirmed via tests and browser walkthroughs that toggling the same `problemId` adds then removes it, trims whitespace, and returns `400`/`401`/`403` on invalid or unauthorized requests.
- **Final outcome:** Persistent problem bookmarking on the MongoDB `User` document working end-to-end.

### Task 3: Public Leaderboard Endpoint (`GET /api/leaderboard`)
- **How Code0 helped:** Used Code0 on Task 2 to create `backend/src/routes/leaderboardRoutes.js` querying `User.find().sort({ xp: -1, problemsSolved: -1 }).limit(20)` with a public-only field projection and Express `next(err)` error forwarding.
- **Independent verification:** Inspected the projection fields and executed `backend/tests/api.test.js` to confirm descending XP/solved ordering, the 20-user cap, complete exclusion of `email` and `passwordHash`, and JSON `500` error handling on database failures.
- **Final outcome:** Safe, sorted public leaderboard API powering the React profile view.

### Task 4: Frontend Leaderboard Card & Bookmarks UI Integration (Plan `6b1aeca1cefa7ecc43662f7a`)
- **How Code0 helped:** Used Code0's planning workflow (`.code0/tasks/6b1aeca1cefa7ecc43662f7a.md`) to review and approve a scoped implementation plan before editing. Code0 added `getLeaderboard()` and `toggleBookmark()` to `databaseService.ts`, built `LeaderboardCard.tsx` with loading/empty/error/retry states for light and dark themes, mounted it in `ProgressProfileView.tsx`, and added Vitest coverage in `databaseServiceLeaderboard.test.ts`.
- **Independent verification:** Ran `npm test --workspace=codesystem-frontend`, `npm run lint`, and `npm run build`, checked the rendered UI in the browser, and wired Practice Arena bookmark toggling plus login state hydration.
- **Final outcome:** Profile Leaderboard and Practice Arena bookmarks fully integrated with zero TypeScript errors and all Vitest checks passing.

### Task 5: Production Deployment, JWT Secret Hardening & Docker Debugging
- **How Code0 helped:** Used Code0 interactively while configuring cloud deployment—verifying cryptographically random 256-bit `JWT_SECRET` generation (`crypto.randomBytes(32)`), diagnosing a Docker build error on `COPY src ./src` caused by build-context mismatch, and explaining `Cannot GET /` on backend-only deploys.
- **Independent verification:** Corrected deployment settings (`Root Directory: backend`, `Dockerfile Path: Dockerfile`), tested `/api/health`, added a `GET /` JSON status fallback in `backend/src/app.js`, and verified the GitHub Actions CI workflow builds and passes tests on Node 22.
- **Final outcome:** Clean local and containerized builds with reliable startup and health checks.
