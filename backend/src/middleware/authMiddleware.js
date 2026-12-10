import jwt from 'jsonwebtoken';
import { User } from '../models/User.js';

export const SESSION_COOKIE_NAME = 'codesystem_session';

export function getJwtSecret() {
  return process.env.JWT_SECRET || 'codesystem-mern-dev-secret-change-me';
}

export function signSessionToken(user) {
  return jwt.sign(
    { sub: String(user._id), username: user.username, email: user.email },
    getJwtSecret(),
    { expiresIn: '30d' }
  );
}

export function setSessionCookie(res, token) {
  res.cookie(SESSION_COOKIE_NAME, token, {
    httpOnly: true,
    sameSite: 'lax',
    secure: process.env.NODE_ENV === 'production',
    maxAge: 30 * 24 * 60 * 60 * 1000,
    path: '/',
  });
}

export async function optionalAuth(req, _res, next) {
  try {
    const cookieToken = req.cookies?.[SESSION_COOKIE_NAME];
    const authHeader = req.headers.authorization || '';
    const bearerToken = authHeader.startsWith('Bearer ') ? authHeader.slice(7).trim() : null;
    const token = cookieToken || bearerToken;

    if (!token) return next();
    const payload = jwt.verify(token, getJwtSecret());
    if (payload?.sub) {
      req.user = await User.findById(payload.sub);
    }
  } catch {
    req.user = null;
  }
  return next();
}

export async function requireAuth(req, res, next) {
  await optionalAuth(req, res, () => {
    if (!req.user) {
      return res.status(401).json({ error: 'Authentication required. Please sign in.' });
    }
    return next();
  });
}

export function errorHandler(err, _req, res, _next) {
  console.error('Express API Error:', err);
  if (err.name === 'ValidationError') {
    const messages = Object.values(err.errors).map((e) => e.message);
    return res.status(400).json({ error: messages.join(', ') });
  }
  if (err.code === 11000) {
    const field = Object.keys(err.keyPattern || {})[0] || 'field';
    return res.status(409).json({ error: `Duplicate value for ${field}.` });
  }
  if (err.name === 'CastError') {
    return res.status(400).json({ error: 'Invalid resource ID format.' });
  }
  const status = err.status || 500;
  return res.status(status).json({ error: err.message || 'Internal server error' });
}
