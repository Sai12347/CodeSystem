import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import express from 'express';
import cors from 'cors';
import cookieParser from 'cookie-parser';
import helmet from 'helmet';
import { rateLimit } from 'express-rate-limit';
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

function createJsonRateLimiter({ windowMs, limit, message }) {
  return rateLimit({
    windowMs,
    limit,
    standardHeaders: 'draft-7',
    legacyHeaders: false,
    handler: (_req, res) => {
      res.status(429).json({
        error: message,
      });
    },
  });
}

export function createApp(options = {}) {
  const app = express();
  app.set('trust proxy', 1);

  app.use(
    helmet({
      // Allow SPA inline module scripts, Google Sign-In popup, and preview iframe embedding
      contentSecurityPolicy: false,
      crossOriginEmbedderPolicy: false,
      crossOriginOpenerPolicy: { policy: 'same-origin-allow-popups' },
      frameguard: false,
    })
  );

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

  app.use(express.json({ limit: '100kb' }));
  app.use(cookieParser());

  const rateLimits = options.rateLimits || {};

  const globalApiLimiter = createJsonRateLimiter({
    windowMs: rateLimits.global?.windowMs ?? 15 * 60 * 1000,
    limit: rateLimits.global?.limit ?? 100,
    message: 'Too many requests from this IP. Please try again in 15 minutes.',
  });

  const authLimiter = createJsonRateLimiter({
    windowMs: rateLimits.auth?.windowMs ?? 15 * 60 * 1000,
    limit: rateLimits.auth?.limit ?? 10,
    message: 'Too many authentication attempts. Please wait 15 minutes before trying again.',
  });

  const aiTutorLimiter = createJsonRateLimiter({
    windowMs: rateLimits.aiTutor?.windowMs ?? 60 * 1000,
    limit: rateLimits.aiTutor?.limit ?? 10,
    message: 'AI Tutor rate limit exceeded (10 requests per minute). Please wait a moment.',
  });

  const judgeLimiter = createJsonRateLimiter({
    windowMs: rateLimits.judge?.windowMs ?? 60 * 1000,
    limit: rateLimits.judge?.limit ?? 20,
    message: 'Code execution rate limit exceeded (20 requests per minute). Please wait a moment.',
  });

  app.get('/api/health', (_req, res) => {
    const mongoStatus =
      mongoose.connection.readyState === 1
        ? 'connected'
        : isInMemoryFallbackActive()
          ? 'memory-fallback'
          : 'disconnected';
    res.json({
      ok: true,
      stack: 'MERN (MongoDB + Express.js + React.js + Node.js)',
      mongo: mongoStatus,
      database: mongoStatus === 'memory-fallback' ? 'in-memory' : mongoStatus,
      geminiConfigured: Boolean(process.env.GEMINI_API_KEY),
      googleConfigured: Boolean(process.env.GOOGLE_CLIENT_ID || process.env.VITE_GOOGLE_CLIENT_ID),
    });
  });

  app.use('/api', globalApiLimiter);

  app.use('/api/auth', authLimiter, authRoutes);
  app.use('/api/users', userRoutes);
  app.use('/api/ai-tutor/explain', aiTutorLimiter);
  app.use('/api/ai-tutor', aiTutorRoutes);
  app.use('/api/leaderboard', leaderboardRoutes);
  app.use('/api/judge', judgeLimiter, judgeRoutes);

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
