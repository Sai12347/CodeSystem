import crypto from 'node:crypto';
import jwt from 'jsonwebtoken';
import { User } from '../models/User.js';

export const SESSION_COOKIE_NAME = 'codesystem_session';

const EPHEMERAL_JWT_SECRET = crypto.randomBytes(32).toString('hex');

export function getJwtSecret() {
  return process.env.JWT_SECRET || EPHEMERAL_JWT_SECRET;
}

export function signSessionToken(user) {
  return jwt.sign(
    { sub: String(user._id), username: user.username, email: user.email },
    getJwtSecret(),
    { expiresIn: '30d' }
  );
}

export function getSessionCookieOptions(req) {
  const isHttps =
    req?.secure ||
    req?.headers?.['x-forwarded-proto'] === 'https' ||
    process.env.NODE_ENV === 'production';
  return {
    httpOnly: true,
    sameSite: isHttps ? 'none' : 'lax',
    secure: Boolean(isHttps),
    path: '/',
  };
}

export function setSessionCookie(res, token) {
  res.cookie(SESSION_COOKIE_NAME, token, {
    ...getSessionCookieOptions(res.req),
    maxAge: 30 * 24 * 60 * 60 * 1000,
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

export async function requireSelf(req, res, next) {
  await requireAuth(req, res, () => {
    if (req.params?.id && String(req.user._id) !== String(req.params.id)) {
      return res.status(403).json({ error: 'Forbidden: you can only access your own account data.' });
    }
    return next();
  });
}

export function errorHandler(err, req, res, _next) {
  if (err?.type === 'entity.too.large' || err?.status === 413) {
    return res.status(413).json({
      error: 'Request payload is too large. Maximum allowed size is 100 KB.',
    });
  }
  if (err?.type === 'entity.parse.failed' || (err instanceof SyntaxError && err.status === 400)) {
    return res.status(400).json({
      error: 'Invalid JSON request body.',
      details: [{ field: 'body', message: 'Request body must be valid JSON.' }],
    });
  }
  console.error('Express API Error:', err);
  if (
    err.name === 'MongooseError' ||
    err.name === 'MongoNetworkError' ||
    (typeof err.message === 'string' && err.message.includes('buffering timed out'))
  ) {
    console.warn('[CodeSystem] Database offline — returning 503 response');
    return res.status(503).json({ error: 'Service temporarily unavailable (database offline).' });
  }
  if (err.name === 'ValidationError') {
    const details = Object.entries(err.errors).map(([field, e]) => ({
      field,
      message: e.message,
    }));
    return res.status(400).json({
      error: details.map((d) => d.message).join(', '),
      details,
    });
  }
  if (err.code === 11000) {
    const field = Object.keys(err.keyPattern || err.keyValue || {})[0] || 'field';
    return res.status(409).json({ error: `Duplicate value for ${field}.` });
  }
  if (err.name === 'CastError') {
    return res.status(400).json({
      error: 'Invalid resource ID format.',
      details: [{ field: err.path || 'id', message: 'Invalid resource ID format.' }],
    });
  }
  const status = err.status || 500;
  return res.status(status).json({ error: err.message || 'Internal server error' });
}
