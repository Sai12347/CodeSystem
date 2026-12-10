import path from 'node:path';
import { fileURLToPath } from 'node:url';
import dotenv from 'dotenv';
import { connectDatabase } from './config/db.js';
import { createApp } from './app.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, '..', '..');

dotenv.config({ path: path.join(repoRoot, '.env') });
dotenv.config({ path: path.join(__dirname, '..', '.env') });

const PORT = Number(process.env.PORT || 8080);

async function start() {
  try {
    await connectDatabase(process.env.MONGODB_URI);
  } catch (err) {
    console.error('MongoDB connection failed:', err.message);
    console.error('Check MONGODB_URI in .env or start local MongoDB / docker compose up mongodb.');
    process.exit(1);
  }

  const app = createApp();
  app.listen(PORT, '0.0.0.0', () => {
    console.log(`CodeSystem MERN Express API running at http://localhost:${PORT}`);
  });
}

start();
