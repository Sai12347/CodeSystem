import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import dotenv from 'dotenv';
import { connectDatabase } from './config/db.js';
import { enableInMemoryFallback } from './config/memoryStore.js';
import { createApp } from './app.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, '..', '..');
const frontendDir = path.join(repoRoot, 'frontend');
const frontendDistIndex = path.join(frontendDir, 'dist', 'index.html');

dotenv.config({ path: path.join(repoRoot, '.env') });
dotenv.config({ path: path.join(__dirname, '..', '.env') });

const PORT = Number(process.env.PORT || 3000);

export async function initializeDatabase(options = {}) {
  const nodeEnv = (options.nodeEnv ?? process.env.NODE_ENV ?? 'development').trim().toLowerCase();
  const conn = await connectDatabase(options.mongoUri ?? process.env.MONGODB_URI, {
    nodeEnv,
    serverSelectionTimeoutMS: options.serverSelectionTimeoutMS,
  });
  if (!conn) {
    if (nodeEnv === 'production') {
      throw new Error('MongoDB connection is required in production.');
    }
    enableInMemoryFallback();
  }
  return conn;
}

async function start() {
  try {
    await initializeDatabase();
  } catch (err) {
    console.error('[CodeSystem] Fatal startup error:', err instanceof Error ? err.message : err);
    process.exit(1);
  }

  const app = createApp();

  if (!fs.existsSync(frontendDistIndex)) {
    try {
      const { createServer: createViteServer } = await import('vite');
      const vite = await createViteServer({
        root: frontendDir,
        configFile: path.join(frontendDir, 'vite.config.ts'),
        server: { middlewareMode: true, hmr: false },
        appType: 'spa',
      });
      app.use(vite.middlewares);
    } catch (err) {
      console.warn('[CodeSystem] Vite middleware unavailable; run `npm run build` to serve static frontend:', err.message);
    }
  }

  app.listen(PORT, '0.0.0.0', () => {
    console.log(`CodeSystem server running at http://0.0.0.0:${PORT}`);
  });
}

const isEntryPoint =
  process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url);

if (isEntryPoint) {
  start();
}
