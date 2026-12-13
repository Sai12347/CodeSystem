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
   - Register with Zod-validated username/email rules and `bcryptjs`-hashed passwords, or sign in with verified Google OAuth.
   - Sessions are persisted via `HttpOnly` JWT cookies (`codesystem_session`) and Bearer headers, with strict ownership verification (`requireSelf`) on all `/api/users/:id/*` endpoints and authentication (`requireAuth`) on `/api/judge/run` and `/api/judge/submit`.
2. **Learn DSA & Interactive Algorithm Visualizer**
   - Study structured DSA modules and step forward/backward through deterministic algorithm dry runs with synchronized code highlighting, live variable inspection, custom test inputs, playback speed controls, and Predict Mode.
3. **Practice Arena, Company Practice & 13-Language Code Judge**
   - Practice 1,580 curated topic-wise and company-tagged DSA problems (lazy-loaded on demand per topic) with visible sample tests and hidden evaluation suites via `/api/judge/run` and `/api/judge/submit`.
   - Switch smoothly across **13 languages** (**Java 21, Python 3, C++ 17, C 11, JavaScript, TypeScript, Go, Rust, C# (.NET), Kotlin, Swift, Ruby, PHP**) using a scrollable vertical language dropdown with one-by-one Previous/Next steppers and auto-generated idiomatic starter code.
   - Code drafts are auto-saved per problem and language, and submission history is persisted in MongoDB.
4. **Bookmarks, Progress Tracking & Public Leaderboard**
   - Bookmark problems directly from the Practice Arena (`GET`/`POST /api/users/:id/bookmarks`), earn XP and streaks upon solving problems, and view top learners via `GET /api/leaderboard` (returning strictly public fields—never emails or password hashes).
5. **Live Gemini AI DSA Tutor**
   - Ask conceptual, complexity, or debugging questions via `POST /api/ai-tutor/explain`, backed by the official server-side `@google/genai` SDK with a configurable model (`process.env.GEMINI_MODEL`, defaulting safely to `gemini-4-hydrogen`).

---

## 2. Technologies Used

| Layer | Technologies |
|---|---|
| **Database** | **MongoDB** & **Mongoose ODM** (`User` and `Submission` schemas; fails fast in `NODE_ENV=production` if `MONGODB_URI` is missing/unreachable, with dev/test in-memory fallback) |
| **Backend** | **Node.js 22**, **Express.js**, `helmet`, `express-rate-limit`, `zod`, `jsonwebtoken`, `bcryptjs`, `cookie-parser`, `cors`, `dotenv` |
| **Frontend** | **React 18**, TypeScript, Vite (with route-level `React.lazy`/`Suspense` & per-topic JSON code splitting), Tailwind CSS, Framer Motion, Lucide Icons |
| **Code Execution** | Hybrid multi-language judge (`localJudge.ts`) combining time- & output-capped local dev toolchains with **OnlineCompiler.io** (`ONLINECOMPILER_API_KEY`); defaults to `JUDGE_EXECUTION_MODE=remote-only` in production |
| **AI Integration** | **Google Gemini API** via `@google/genai` (`process.env.GEMINI_MODEL`, server-side only) |
| **Testing & Tooling** | Node built-in test runner (`node:test`), **`mongodb-memory-server`** (real Mongoose integration tests), **Vitest**, TypeScript (`tsc --noEmit`), Docker Compose, GitHub Actions CI |

---

## 3. Application Architecture

### Directory Structure
```text
CodeSystem/
├── package.json                                # Root npm workspaces (frontend + backend) & scripts
├── backend/                                    # Node.js + Express.js + MongoDB API
│   ├── src/
│   │   ├── config/
│   │   │   ├── db.js                           # Mongoose connection (fail-fast in production, fallback in dev/test)
│   │   │   └── memoryStore.js                  # Dev/test-only in-memory fallback store
│   │   ├── models/
│   │   │   ├── User.js                         # User profile, stats, solved/bookmarked IDs, codeDrafts Map
│   │   │   └── Submission.js                   # Code submission history linked to User via ObjectId
│   │   ├── middleware/
│   │   │   ├── authMiddleware.js               # JWT cookie/Bearer auth, requireAuth, requireSelf, JSON error handler
│   │   │   └── validate.js                     # Centralized Zod schemas & validateBody/validateQuery middleware
│   │   ├── controllers/
│   │   │   ├── authController.js               # Register, login, verified Google OAuth, me, logout, username check
│   │   │   ├── userController.js               # Profile, solved problems, submissions, drafts, bookmarks
│   │   │   └── aiTutorController.js            # Server-side @google/genai AI Tutor (configurable GEMINI_MODEL)
│   │   ├── routes/
│   │   │   ├── authRoutes.js                   # Rate-limited & Zod-validated auth routes
│   │   │   ├── userRoutes.js                   # Protected by requireSelf & Zod validation
│   │   │   ├── aiTutorRoutes.js                # Rate-limited & Zod-validated AI Tutor route
│   │   │   ├── leaderboardRoutes.js            # Public sorted leaderboard projection
│   │   │   └── judgeRoutes.js                  # Authenticated, rate-limited & Zod-validated /api/judge/{run,submit}
│   │   ├── app.js                              # Express app factory (Helmet, CORS, tiered rate limiters, 100kb limit)
│   │   └── server.js                           # Entry point (loads .env, initializes DB fail-fast in prod, serves SPA)
│   ├── tests/
│   │   ├── api.test.js                         # Unit/HTTP API, auth, validation, bookmarks & leaderboard tests
│   │   ├── integration.test.js                 # Real Mongoose + mongodb-memory-server end-to-end integration suite
│   │   ├── security.test.js                    # Helmet, 429 rate limits, judge 401, Zod 400, remote-only & fail-fast tests
│   │   └── onlineCompiler.test.js              # Multi-language harness, SSRF guard, secret redaction & health tests
│   ├── Dockerfile
│   └── package.json
├── frontend/                                   # React 18 + TypeScript + Vite + Tailwind CSS
│   ├── judge/localJudge.ts                     # Hybrid / remote-only 13-language judge with timeouts & output caps
│   ├── src/
│   │   ├── App.tsx                             # Route-level React.lazy + Suspense code splitting
│   │   ├── components/                         # Dashboard, Learn, Visualizer, Practice, Company Practice, AI Tutor, Profile
│   │   ├── context/                            # ThemeContext, UserContext, VisualizerContext
│   │   ├── data/                               # Lazy per-topic questionBank.ts, companyCatalog.ts, problem JSON chunks
│   │   ├── engine/                             # Deterministic algorithm execution & dry-run engine
│   │   ├── services/                           # databaseService, codeDraftService, judgeService (with credentials)
│   │   ├── utils/languageSupport.ts            # 13-language registry & idiomatic starter-code generators
│   │   └── tests/                              # Vitest unit test suites
│   ├── Dockerfile                              # Node 22 build stage + Nginx Alpine SPA/API proxy
│   ├── nginx.conf                              # Clean MERN SPA + Express API reverse proxy
│   └── package.json
├── judge-data/
│   ├── harness/                                # Single-file execution harnesses & OnlineCompiler.io client
│   │   └── multilang/                          # Generators for C++, C, JS, TS, Go, Rust, C#, Kotlin, Swift, Ruby, PHP
│   └── problems/                               # Problem bank with visible & hidden test suites
├── problems/                                   # Topic-wise practice problem definitions
├── docs/screenshots/                           # Application UI screenshots
├── .code0/                                     # Code0 task plans recorded during development
├── CODE0_TASKS.md                              # Scoped Code0 VS Code Extension development tasks
├── docker-compose.yml                          # MERN-only stack: MongoDB 7 + Express Backend + React Frontend
├── .env.example                                # Environment variable template (no secrets committed)
└── README.md
```

### Request & Data Flow
```mermaid
flowchart LR
  UI["React 18 SPA (Lazy Routes + Topic Chunks)"] -->|"/api/*"| API["Express.js Server (:3000)"]
  API --> SEC["Helmet + CORS Allowlist + Tiered Rate Limiters (429)"]
  SEC --> MW["JWT Auth (requireAuth / requireSelf) + Zod Validation (400)"]
  MW --> Ctrl["Controllers & Judge Routes"]
  Ctrl --> Models["Mongoose Models (User, Submission)"]
  Models --> DB[("MongoDB Atlas / Local DB")]
  Ctrl --> Judge["Judge (remote-only in prod via OnlineCompiler.io)"]
  Ctrl --> Gemini["Google Gemini API (@google/genai, GEMINI_MODEL)"]
```

### REST API Reference (Express.js)

| Method | Endpoint | Auth | Rate Limit | Description |
|---|---|---|---|---|
| `GET` | `/api/health` | Public | Global | Server stack, `mongo` (`connected \| memory-fallback \| disconnected`), `database`, Gemini & Google status |
| `GET` | `/api/auth/check-username` | Public | 10 / 15m | Validate username format & availability |
| `POST` | `/api/auth/register` | Public | 10 / 15m | Register user (`bcryptjs` hash + `HttpOnly` JWT cookie + Zod validation) |
| `POST` | `/api/auth/login` | Public | 10 / 15m | Authenticate user and issue JWT session cookie |
| `POST` | `/api/auth/google` | Public | 10 / 15m | Verify Google ID token (`aud`, `iss`, `email_verified`) and sign in |
| `GET` | `/api/auth/me` | Cookie/JWT | 10 / 15m | Restore authenticated user session |
| `POST` | `/api/auth/logout` | Public | 10 / 15m | Clear session cookie |
| `GET` | `/api/users/:id` | `requireSelf` | Global | Fetch profile, solved problems, bookmarks, submissions, and saved drafts |
| `PUT` | `/api/users/:id/profile` | `requireSelf` | Global | Update strict Zod-validated profile fields (including safe `avatarUrl` schemes) |
| `POST` | `/api/users/:id/solved` | `requireSelf` | Global | Mark problem solved and award XP |
| `POST` | `/api/users/:id/submissions` | `requireSelf` | Global | Validate against 13-language allowlist and save submission to MongoDB |
| `PUT` | `/api/users/:id/drafts` | `requireSelf` | Global | Auto-save code draft per problem and language (rejects `.` / `$` keys) |
| `DELETE` | `/api/users/:id/drafts` | `requireSelf` | Global | Clear saved code draft |
| `GET` | `/api/users/:id/bookmarks` | `requireSelf` | Global | List bookmarked problem IDs *(Code0 Task 1)* |
| `POST` | `/api/users/:id/bookmarks` | `requireSelf` | Global | Toggle bookmarked problem in MongoDB *(Code0 Task 1)* |
| `GET` | `/api/leaderboard` | Public | Global | Top 20 learners by XP with public-only projection *(Code0 Task 2)* |
| `POST` | `/api/ai-tutor/explain` | Public | 10 / 1m | Live DSA explanation powered by `@google/genai` (`process.env.GEMINI_MODEL`) |
| `GET` | `/api/judge/health` | Public | 20 / 1m | Loaded problem count, execution mode, and availability across all 13 languages |
| `POST` | `/api/judge/run` | `requireAuth` | 20 / 1m | Run authenticated user code against visible sample tests |
| `POST` | `/api/judge/submit` | `requireAuth` | 20 / 1m | Evaluate authenticated user code against all visible + hidden tests |

---

## 4. Security

CodeSystem implements defense-in-depth protections across transport headers, authentication, request parsing, rate limiting, and code execution:

- **HTTP Security Headers (`helmet`)**: Applied globally in `backend/src/app.js` to set `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Cross-Origin-Opener-Policy`, and strip `X-Powered-By`, while remaining compatible with SPA modules and Google OAuth popups.
- **Tiered Rate Limiting (`express-rate-limit`)**: Every limiter returns a clear JSON `429` (`{ error }`) response:
  - **Global `/api/*`**: `100` requests per `15` minutes per IP.
  - **Auth `/api/auth/*`**: `10` requests per `15` minutes per IP to mitigate credential stuffing and brute-force attempts.
  - **AI Tutor `/api/ai-tutor/explain`**: `10` requests per `1` minute per IP to protect Gemini API quota.
  - **Code Judge `/api/judge/*`**: `20` requests per `1` minute per IP to bound execution load.
- **Authentication & Ownership Guards**: Passwords are hashed with `bcryptjs`; JWT sessions use `HttpOnly` cookies (`SameSite=None; Secure` over HTTPS) or `Authorization: Bearer` headers. Every `/api/users/:id/*` route enforces `requireSelf` (returning `401`/`403` on missing/cross-user tokens), and `/api/judge/run` + `/api/judge/submit` require authentication (`requireAuth`).
- **Centralized Request Validation (`zod`)**: `backend/src/middleware/validate.js` validates auth, profile, solved, submission, bookmark, draft, judge, and AI Tutor payloads before controllers run, returning consistent `400` responses in the `{ error, details }` format. Unsafe URL schemes (`javascript:`, `data:`), MongoDB operator characters (`.`, `$`) in draft keys, unknown profile fields (`.strict()`), and unsupported languages are rejected immediately.
- **Code Execution Hardening**:
  - Express enforces a `100kb` JSON request body limit (returning JSON `413` when exceeded), Zod enforces a `65,536`-character source code limit and 13-language allowlist, and local dev executions enforce compile/run timeouts (`30s` / `12s`), per-test time limits (`2.5s`), stdout/stderr byte caps (`64 KB`), runaway-output process termination (`1 MB`), and result file caps (`2 MB`).
  - `JUDGE_EXECUTION_MODE=remote-only` disables all local toolchains and is the **automatic default when `NODE_ENV=production`**, ensuring untrusted code only executes inside OnlineCompiler.io's remote sandbox.
- **Production Fail-Fast Persistence & Secret Hygiene**: When `NODE_ENV=production`, startup fails immediately if `MONGODB_URI` is missing or unreachable rather than silently falling back to memory. All secrets (`MONGODB_URI`, `JWT_SECRET`, `GEMINI_API_KEY`, `ONLINECOMPILER_API_KEY`) live strictly server-side in `process.env` and are redacted from upstream error logs/responses.

---

## 5. Setup & Installation Instructions

### Prerequisites
- **Node.js 22+** and **npm 10+**
- **MongoDB** (a free [MongoDB Atlas](https://www.mongodb.com/atlas) cluster `mongodb+srv://...` or local MongoDB at `mongodb://127.0.0.1:27017/codesystem`)
- **Optional external API keys** (all kept strictly server-side in `.env` or deployment secrets):
  - `GEMINI_API_KEY` from [Google AI Studio](https://aistudio.google.com/apikey) to enable the live Gemini AI Tutor
  - `ONLINECOMPILER_API_KEY` from [OnlineCompiler.io](https://onlinecompiler.io/) to enable cloud execution across all 13 languages (required in `NODE_ENV=production` where `JUDGE_EXECUTION_MODE` defaults to `remote-only`)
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
NODE_ENV=development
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
# Build the code-split React frontend bundle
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

## 6. Testing, Performance & Known Limitations

### Running Automated Tests & Checks
```bash
# Run all 54 tests (backend unit, real MongoDB integration, security, and frontend Vitest)
npm test

# Run only the backend tests (including real Mongoose mongodb-memory-server integration tests)
npm test --workspace=codesystem-backend

# Run only the MongoDB integration suite
node --test backend/tests/integration.test.js

# Run only the security & validation suite
node --test backend/tests/security.test.js

# TypeScript type-check & production bundle build
npm run lint
npm run build
```

### Verification Coverage (**54 / 54 Tests Passing**)
- **Backend (`node:test` — 25/25 passing across 4 suites):**
  - **`backend/tests/api.test.js` (9 tests):** Health endpoint MERN metadata, CORS allowlist enforcement, register (`201`, `409`, `400`), login (`200`, `401`), bookmark auth/ownership/toggle, leaderboard projection & error forwarding, and JSON `404` on unknown routes.
  - **`backend/tests/integration.test.js` (5 real MongoDB integration tests via `mongodb-memory-server`):** Runs the real Mongoose `User` and `Submission` models end-to-end against an ephemeral MongoDB instance for `GET /api/health` (`mongo: "connected"`), register/duplicate `409`/login/wrong password `401`, bookmarks, code drafts (`PUT`/`DELETE`), solved problems & XP leveling, submission persistence, sorted public leaderboard without sensitive fields, and cross-user `403 Forbidden` isolation across all user endpoints.
  - **`backend/tests/security.test.js` (7 tests):** Helmet headers & `X-Powered-By` removal, JSON `429` rate limit enforcement on `/api/auth/*` and `/api/ai-tutor/explain`, `401` auth requirement on `/api/judge/run` and `/api/judge/submit`, centralized Zod `400 { error, details }` responses across routes, `413` oversized payload rejection, `JUDGE_EXECUTION_MODE=remote-only` production default & local toolchain lockout, configurable `GEMINI_MODEL` + `503` missing-key response, and production fail-fast MongoDB startup.
  - **`backend/tests/onlineCompiler.test.js` (4 tests):** HTTPS-only SSRF host blocking, secret redaction on upstream errors, single-file harness bundling across languages, and 13-language judge health checks.
- **Frontend (`Vitest` — 29/29 passing across 7 suites):**
  - 13-language registry & starter generation (`languageSupport.test.ts`), lazy-loaded balanced company tracks with 220–460 unique problems per company (`companyCatalog.test.ts`), and local judge execution (`localJudge.test.ts`).
  - Deterministic algorithm engine, auth & code draft persistence, leaderboard/bookmark API client tests, and dynamic dry-run validation across all 1,580 problems.
- **TypeScript & Build:** `tsc --noEmit` and `vite build` pass with zero errors.

### Frontend Bundle Optimization (Route & Topic Lazy Loading)
Heavy views (`AlgorithmVisualizer`, `LearnCatalogView`, `PracticeArenaView`, `CompanyPrepView`, `AiTutorChatView`, `ProgressProfileView`) use `React.lazy` + `Suspense`, and the 30 topic problem bank JSON files are dynamically imported on demand instead of eagerly bundled:

| Metric | Before | After | Reduction |
|---|---|---|---|
| Initial main JS bundle (`index-*.js`) | **6,272.79 kB** | **629.35 kB** | **-90.0%** (-5,643.44 kB) |
| Initial main JS bundle (gzipped) | **1,313.04 kB** | **179.84 kB** | **-86.3%** (-1,133.20 kB) |
| Output chunks | 1 monolithic JS bundle | 43 code-split route & topic chunks | Loaded on demand |

### Known Limitations
- **Free-Tier Hosting Cold Starts:** On Render's free tier, the web service sleeps after 15 minutes of inactivity; the first request after idle takes ~30–50s to wake unless kept warm via an external ping to `/api/health`.
- **Production Remote Judge Dependency:** Because `NODE_ENV=production` defaults to `JUDGE_EXECUTION_MODE=remote-only` (disabling local server toolchains for safety), live production code execution requires a valid `ONLINECOMPILER_API_KEY`. The 6 newest languages (`rust`, `csharp`, `kotlin`, `swift`, `ruby`, `php`) currently target function-style problems.
- **AI Tutor Configuration:** `POST /api/ai-tutor/explain` requires a valid server-side `GEMINI_API_KEY` (and optional `GEMINI_MODEL`); without a key, the endpoint returns HTTP `503` with clear guidance rather than fabricating an AI response.
- **Dev/Test In-Memory Fallback:** In `development` and `test` environments only, if `MONGODB_URI` is unset or unreachable, the server falls back to an in-memory store (`mongo: "memory-fallback"`) so local UI exploration still works; data resets on restart until connected to MongoDB. In `production`, startup intentionally fails fast if MongoDB is unavailable.
- **In-Memory Rate-Limit Store:** `express-rate-limit` uses an in-memory per-instance store suitable for single-instance deployments; horizontally scaled multi-replica deployments should attach a shared Redis store.

---

## 7. Screenshots & Demonstration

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

## 8. AI Development Experience — Code0 VS Code Extension

Throughout development, I used the **[Code0 VS Code Extension](https://marketplace.visualstudio.com/items?itemName=frigga.code0)** (`frigga.code0`) to analyze the MERN codebase, plan and implement backend APIs and React components, write tests, harden security, and troubleshoot deployment issues. Tasks 1–4 match the scoped tasks in `CODE0_TASKS.md`, followed by deployment hardening (Task 5) and security/integration-test hardening (Task 6):

### Task 1: Backend API + MongoDB — Problem Bookmarks (`GET`/`POST /api/users/:id/bookmarks`)
- **How Code0 helped:** Used Code0 on `CODE0_TASKS.md` Task 1 to inspect `userController.js` and `userRoutes.js`, implement `getBookmarks` and `toggleBookmark` with ObjectId and non-empty `problemId` validation, and ensure `requireSelf` ownership checks protect user bookmark mutations.
- **Independent verification:** Verified route registration order (`/:id/bookmarks` before `/:id`), ran `npm test --workspace=codesystem-backend`, and confirmed via tests and browser walkthroughs that toggling the same `problemId` adds then removes it, trims whitespace, and returns `400`/`401`/`403` on invalid or unauthorized requests.
- **Final outcome:** Persistent problem bookmarking on the MongoDB `User` document working end-to-end.

### Task 2: Backend API + MongoDB Query — Public Leaderboard (`GET /api/leaderboard`)
- **How Code0 helped:** Used Code0 on `CODE0_TASKS.md` Task 2 to implement `backend/src/routes/leaderboardRoutes.js` querying `User.find().sort({ xp: -1, problemsSolved: -1 }).limit(20)` with a public-only field projection and Express `next(err)` error forwarding.
- **Independent verification:** Inspected the projection fields and executed automated tests to confirm descending XP/solved ordering, the 20-user cap, complete exclusion of `email` and `passwordHash`, and proper error forwarding on database failures.
- **Final outcome:** Safe, sorted public leaderboard API powering the React profile view.

### Task 3: Frontend React Component — Leaderboard & Bookmarks UI (Plan `6b1aeca1cefa7ecc43662f7a`)
- **How Code0 helped:** Used Code0's planning workflow (`.code0/tasks/6b1aeca1cefa7ecc43662f7a.md`) on `CODE0_TASKS.md` Task 3 to review and approve a scoped implementation plan before editing. Code0 added `getLeaderboard()` and `toggleBookmark()` to `databaseService.ts`, built `LeaderboardCard.tsx` with loading/empty/error/retry states for light and dark themes, mounted it in `ProgressProfileView.tsx`, and added Vitest coverage in `databaseServiceLeaderboard.test.ts`.
- **Independent verification:** Ran `npm test --workspace=codesystem-frontend`, `npm run lint`, and `npm run build`, checked the rendered UI in the browser, and wired Practice Arena bookmark toggling plus login state hydration.
- **Final outcome:** Profile Leaderboard and Practice Arena bookmarks fully integrated with zero TypeScript errors and all Vitest checks passing.

### Task 4: Testing & Debugging — Express + MongoDB API Tests
- **How Code0 helped:** Used Code0 on `CODE0_TASKS.md` Task 4 to scaffold end-to-end HTTP tests in `backend/tests/api.test.js` covering registration (`201`/`409`/`400`), login (`200`/`401`), bookmark auth/toggle, public leaderboard projection, CORS allowlist checks, and JSON `404` handling.
- **Independent verification:** Ran `npm test --workspace=codesystem-backend` and verified every status code, cookie header, `bcryptjs` hash check, and error payload independently.
- **Final outcome:** Automated regression coverage over the Express API layer running on Node's built-in `node:test` runner.

### Task 5: Production Deployment, JWT Secret Hardening & Docker Debugging
- **How Code0 helped:** Used Code0 interactively while configuring cloud deployment—verifying cryptographically random 256-bit `JWT_SECRET` generation (`crypto.randomBytes(32)`), diagnosing a Docker build error on `COPY src ./src` caused by build-context mismatch, and adding a clean root JSON fallback for backend-only deploys.
- **Independent verification:** Verified Render deployment settings, tested `/api/health`, checked GitHub Actions CI on Node 22, and confirmed clean containerized startup.
- **Final outcome:** Reliable local, Docker, and cloud production builds with verified health checks.

### Task 6: Security hardening, integration tests and cleanup
- **How Code0 helped:** Guided a structured three-part hardening pass: (1) adding `helmet`, tiered `express-rate-limit` rules with JSON `429` errors, JWT `requireAuth` + `100kb` body limit + output caps + `JUDGE_EXECUTION_MODE=remote-only` (default in production), centralized Zod `{ error, details }` validation, configurable `GEMINI_MODEL` with `502`/`503` handling, and production fail-fast MongoDB startup with `/api/health` `mongo` status; (2) adding a real Mongoose integration suite with `mongodb-memory-server` plus dedicated security tests; and (3) removing remaining legacy Nginx/unused driver artifacts and implementing route-level `React.lazy`/`Suspense` + per-topic problem-bank lazy loading.
- **Independent verification:** Executed all 54 tests (`npm test`: 25 backend including real MongoDB integration & security suites + 29 frontend Vitest), verified `npm run lint` and `npm run build`, measured the initial JS bundle drop from 6,272.79 kB (1,313.04 kB gzip) to 629.35 kB (179.84 kB gzip), and verified live UI flows in a headless browser.
- **Final outcome:** Production-hardened MERN codebase with 54/54 passing tests, 90% smaller initial JS payload, zero legacy Spring/Prometheus remnants, and complete security and setup documentation.
