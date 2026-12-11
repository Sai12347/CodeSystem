import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { defineConfig, Plugin } from 'vite';
import react from '@vitejs/plugin-react';
import { localJudgePlugin } from './judge/localJudge';

const repoRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');

function readEnvValue(key: string): string {
  if (process.env[key]?.trim()) return process.env[key]!.trim();
  const candidates = [path.join(repoRoot, '.env'), path.join(repoRoot, 'frontend', '.env')];
  for (const envPath of candidates) {
    if (!fs.existsSync(envPath)) continue;
    const lines = fs.readFileSync(envPath, 'utf8').split(/\r?\n/);
    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed || trimmed.startsWith('#')) continue;
      const eq = trimmed.indexOf('=');
      if (eq === -1) continue;
      const k = trimmed.slice(0, eq).trim();
      if (k === key) {
        return trimmed.slice(eq + 1).trim().replace(/^["']|["']$/g, '');
      }
    }
  }
  return '';
}

function localAiTutorPlugin(): Plugin {
  return {
    name: 'algoplay-local-ai-tutor',
    configureServer(server) {
      if (process.env.ALGOPLAY_JUDGE === 'backend') return;
      server.middlewares.use('/api/ai-tutor/explain', async (req, res, next) => {
        if (req.method !== 'POST') return next();
        try {
          const chunks: Buffer[] = [];
          for await (const chunk of req) {
            chunks.push(Buffer.isBuffer(chunk) ? chunk : Buffer.from(chunk));
          }
          const body = JSON.parse(Buffer.concat(chunks).toString('utf8') || '{}');
          const query = String(body.query || '').trim();
          const apiKey = readEnvValue('GEMINI_API_KEY');
          const model = readEnvValue('GEMINI_MODEL') || 'gemini-2.5-flash';

          res.setHeader('Content-Type', 'application/json');

          if (!apiKey) {
            res.statusCode = 200;
            res.end(
              JSON.stringify({
                source: 'local_fallback',
                explanation:
                  `### CodeSystem AI Tutor\n\n` +
                  `**Question:** ${query}\n\n` +
                  `Set \`GEMINI_API_KEY\` in the project root \`.env\` file and restart to enable live Gemini responses.`,
              })
            );
            return;
          }

          const systemInstruction =
            'You are CodeSystem AI Tutor, an elite DSA educator. Explain algorithms in a structured, beginner-friendly format: 1) Intuitive explanation, 2) Small example & dry run, 3) Time & Space complexity, 4) Short Java/Python snippet or hint.';

          const geminiRes = await fetch(
            `https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:generateContent?key=${encodeURIComponent(apiKey)}`,
            {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({
                contents: [
                  {
                    role: 'user',
                    parts: [{ text: `${systemInstruction}\n\nStudent Query: ${query}` }],
                  },
                ],
              }),
            }
          );

          const data = await geminiRes.json();
          if (!geminiRes.ok) {
            res.statusCode = geminiRes.status;
            res.end(JSON.stringify({ error: data?.error?.message || `Gemini API error (${geminiRes.status})` }));
            return;
          }

          res.statusCode = 200;
          res.end(JSON.stringify({ source: 'gemini_api', data }));
        } catch (err: any) {
          res.statusCode = 500;
          res.setHeader('Content-Type', 'application/json');
          res.end(JSON.stringify({ error: err?.message || 'AI Tutor request failed.' }));
        }
      });
    },
  };
}

function localGoogleAuthPlugin(): Plugin {
  const handler = async (req: any, res: any, next: () => void) => {
    const url = (req.url || '').split('?')[0];
    if (url !== '/api/auth/google' || req.method !== 'POST') return next();

    try {
      const chunks: Buffer[] = [];
      for await (const chunk of req) {
        chunks.push(Buffer.isBuffer(chunk) ? chunk : Buffer.from(chunk));
      }
      const rawBody = Buffer.concat(chunks).toString('utf8') || '{}';

      // Try Spring Boot backend on :8080 first if it is running and supports the new endpoint
      try {
        const backendRes = await fetch('http://localhost:8080/api/auth/google', {
          method: 'POST',
          signal: AbortSignal.timeout(1500),
          headers: {
            'Content-Type': 'application/json',
            'X-Requested-With': 'XMLHttpRequest',
          },
          body: rawBody,
        });
        const ct = backendRes.headers.get('content-type') || '';
        if (ct.includes('application/json') && backendRes.status < 500 && backendRes.status !== 404) {
          const backendText = await backendRes.text();
          const setCookie = backendRes.headers.get('set-cookie');
          if (setCookie) res.setHeader('Set-Cookie', setCookie);
          res.statusCode = backendRes.status;
          res.setHeader('Content-Type', 'application/json');
          res.end(backendText);
          return;
        }
      } catch {
        // Spring Boot backend not running on :8080 -> verify ID token directly on the Vite dev server
      }

      const body = JSON.parse(rawBody);
      const credential = String(body.credential || '').trim();
      const expectedClientId = readEnvValue('GOOGLE_CLIENT_ID') || readEnvValue('VITE_GOOGLE_CLIENT_ID');

      res.setHeader('Content-Type', 'application/json');
      if (!credential) {
        res.statusCode = 400;
        res.end(JSON.stringify({ error: 'Missing Google ID token credential.' }));
        return;
      }

      // Server-side verification via Google's official tokeninfo endpoint
      const verifyRes = await fetch(
        `https://oauth2.googleapis.com/tokeninfo?id_token=${encodeURIComponent(credential)}`
      );
      const claims = await verifyRes.json();
      if (!verifyRes.ok || !claims?.sub || !claims?.email) {
        res.statusCode = 401;
        res.end(JSON.stringify({ error: claims?.error_description || 'Invalid or expired Google ID token.' }));
        return;
      }
      if (expectedClientId && claims.aud !== expectedClientId) {
        res.statusCode = 401;
        res.end(JSON.stringify({ error: 'Google ID token audience mismatch (check VITE_GOOGLE_CLIENT_ID).' }));
        return;
      }

      const email = String(claims.email).toLowerCase();
      const username = email.split('@')[0].replace(/[^a-zA-Z0-9._-]/g, '') || 'user';
      const name = String(claims.name || username);
      res.statusCode = 200;
      res.end(
        JSON.stringify({
          message: 'Google login verified',
          user: {
            id: `google_${claims.sub}`,
            username,
            email,
            name,
            avatarUrl: String(claims.picture || ''),
            authProvider: 'google',
            level: 1,
            xp: 0,
            xpToNextLevel: 500,
            streakDays: 1,
            problemsSolved: 0,
            totalLearningMinutes: 0,
            completionPercentage: 0,
            joinedAt: new Date().toISOString().split('T')[0],
          },
        })
      );
    } catch (err: any) {
      res.statusCode = 500;
      res.setHeader('Content-Type', 'application/json');
      res.end(JSON.stringify({ error: err?.message || 'Google token verification failed.' }));
    }
  };

  return {
    name: 'algoplay-local-google-auth',
    enforce: 'pre',
    configureServer(server) {
      if (process.env.ALGOPLAY_JUDGE === 'backend') return;
      server.middlewares.use(handler);
    },
    configurePreviewServer(server) {
      if (process.env.ALGOPLAY_JUDGE === 'backend') return;
      server.middlewares.use(handler);
    },
  };
}

export default defineConfig({
  envDir: repoRoot,
  // The local judge compiles/runs Java & Python submissions directly in the dev server
  // (set ALGOPLAY_JUDGE=backend to use the Spring Boot judge on :8080 instead).
  plugins: [react(), localJudgePlugin({ repoRoot }), localAiTutorPlugin(), localGoogleAuthPlugin()],
  server: {
    port: 3000,
    host: '0.0.0.0',
    allowedHosts: true,
    proxy: {
      '/api': {
        target: 'http://localhost:8080',
        changeOrigin: true,
        bypass(req) {
          const url = (req.url || '').split('?')[0];
          if (
            process.env.ALGOPLAY_JUDGE !== 'backend' &&
            (url === '/api/auth/google' ||
              url === '/api/ai-tutor/explain' ||
              url.startsWith('/api/judge/'))
          ) {
            return req.url;
          }
          return undefined;
        },
      },
    },
  },
});
