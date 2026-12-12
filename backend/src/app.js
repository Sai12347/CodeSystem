import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import express from 'express';
import cors from 'cors';
import cookieParser from 'cookie-parser';
import mongoose from 'mongoose';
import authRoutes from './routes/authRoutes.js';
import userRoutes from './routes/userRoutes.js';
import aiTutorRoutes from './routes/aiTutorRoutes.js';
import leaderboardRoutes from './routes/leaderboardRoutes.js';
import judgeRoutes from './routes/judgeRoutes.js';
import { errorHandler } from './middleware/authMiddleware.js';
import { isInMemoryFallbackActive } from './config/memoryStore.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, '..', '..');
const frontendDistDir = path.join(repoRoot, 'frontend', 'dist');

export function createApp() {
  const app = express();
  app.set('trust proxy', 1);

  const allowedOrigins = (process.env.CORS_ORIGINS || 'http://localhost:3000,http://127.0.0.1:3000')
    .split(',')
    .map((o) => o.trim())
    .filter(Boolean);

  app.use(
    cors((req, callback) => {
      const origin = req.header('Origin');
      if (!origin || allowedOrigins.includes(origin)) {
        return callback(null, { origin: true, credentials: true });
      }
      try {
        const originUrl = new URL(origin);
        const originHost = originUrl.host.toLowerCase();
        const originHostname = originUrl.hostname.toLowerCase();
        const forwardedHost = (req.header('x-forwarded-host') || '')
          .split(',')[0]
          .trim()
          .toLowerCase();
        const reqHost = (req.header('host') || '').trim().toLowerCase();

        if (
          (forwardedHost && originHost === forwardedHost) ||
          (reqHost && originHost === reqHost) ||
          originHostname === 'localhost' ||
          originHostname === '127.0.0.1' ||
          originHostname.endsWith('.ai.studio') ||
          originHostname.endsWith('.run.app') ||
          originHostname.endsWith('.onrender.com')
        ) {
          return callback(null, { origin: true, credentials: true });
        }
      } catch {
        // Invalid origin header
      }
      return callback(null, { origin: false });
    })
  );
  app.use(express.json({ limit: '2mb' }));
  app.use(cookieParser());

  app.get('/api/health', (_req, res) => {
    const dbStatus =
      mongoose.connection.readyState === 1
        ? 'connected'
        : isInMemoryFallbackActive()
          ? 'in-memory'
          : 'disconnected';
    res.json({
      ok: true,
      stack: 'MERN (MongoDB + Express.js + React.js + Node.js)',
      database: dbStatus,
      geminiConfigured: Boolean(process.env.GEMINI_API_KEY),
      googleConfigured: Boolean(process.env.GOOGLE_CLIENT_ID || process.env.VITE_GOOGLE_CLIENT_ID),
    });
  });

  app.use('/api/auth', authRoutes);
  app.use('/api/users', userRoutes);
  app.use('/api/ai-tutor', aiTutorRoutes);
  app.use('/api/leaderboard', leaderboardRoutes);
  app.use('/api/judge', judgeRoutes);

  app.use('/api/*', (_req, res) => {
    res.status(404).json({ error: 'API route not found.' });
  });

  if (fs.existsSync(path.join(frontendDistDir, 'index.html'))) {
    app.use(express.static(frontendDistDir));
    app.get('*', (_req, res) => {
      res.sendFile(path.join(frontendDistDir, 'index.html'));
    });
  } else {
    app.get('/', (_req, res) => {
      res.json({
        name: 'CodeSystem MERN API',
        status: 'running',
        health: '/api/health',
      });
    });
  }

  app.use(errorHandler);
  return app;
}
