import bcrypt from 'bcryptjs';
import { User } from '../models/User.js';
import {
  SESSION_COOKIE_NAME,
  getSessionCookieOptions,
  setSessionCookie,
  signSessionToken,
} from '../middleware/authMiddleware.js';

const USERNAME_REGEX = /^[a-zA-Z0-9._-]{3,50}$/;
const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

async function generateUniqueUsername(email) {
  let prefix = email.split('@')[0].replace(/[^a-zA-Z0-9._-]/g, '');
  if (prefix.length < 3) prefix = `${prefix}user`.slice(0, 6);
  if (prefix.length > 40) prefix = prefix.slice(0, 40);

  let candidate = prefix;
  let suffix = 1;
  while (await User.exists({ usernameLower: candidate.toLowerCase() })) {
    candidate = `${prefix}${suffix}`;
    suffix += 1;
  }
  return candidate;
}

export async function checkUsername(req, res, next) {
  try {
    const username = String(req.query.username || '').trim();
    if (!USERNAME_REGEX.test(username)) {
      return res.json({
        available: false,
        reason: "Username must be 3-50 characters (letters, numbers, '.', '_' or '-').",
      });
    }
    const exists = await User.exists({ usernameLower: username.toLowerCase() });
    return res.json({
      available: !exists,
      reason: exists ? `Username "${username}" is already taken.` : undefined,
    });
  } catch (err) {
    return next(err);
  }
}

export async function register(req, res, next) {
  try {
    const username = String(req.body.username || '').trim();
    const email = String(req.body.email || '').trim().toLowerCase();
    const password = String(req.body.password || '');
    const name = String(req.body.name || username).trim();

    if (!USERNAME_REGEX.test(username)) {
      return res.status(400).json({
        error: "Username must be 3-50 characters (letters, numbers, '.', '_' or '-').",
      });
    }
    if (!EMAIL_REGEX.test(email)) {
      return res.status(400).json({ error: 'Please provide a valid email address.' });
    }
    if (password.length < 6) {
      return res.status(400).json({ error: 'Password must be at least 6 characters long.' });
    }

    const existingUsername = await User.exists({ usernameLower: username.toLowerCase() });
    if (existingUsername) {
      return res.status(409).json({
        error: `Username "${username}" is already taken. Please choose a unique username.`,
      });
    }

    const existingEmail = await User.exists({ email });
    if (existingEmail) {
      return res.status(409).json({ error: `Email "${email}" is already registered.` });
    }

    const passwordHash = await bcrypt.hash(password, 10);
    const user = await User.create({
      username,
      usernameLower: username.toLowerCase(),
      email,
      passwordHash,
      name: name || username,
      avatarUrl: `https://api.dicebear.com/7.x/bottts/svg?seed=${encodeURIComponent(username)}`,
      authProvider: 'local',
    });

    const token = signSessionToken(user);
    setSessionCookie(res, token);

    return res.status(201).json({
      message: 'Account registered successfully',
      token,
      user: user.toClientDTO(),
    });
  } catch (err) {
    return next(err);
  }
}

export async function login(req, res, next) {
  try {
    const identifier = String(req.body.username || req.body.email || '').trim().toLowerCase();
    const password = String(req.body.password || '');

    if (!identifier || !password) {
      return res.status(400).json({ error: 'Username/email and password are required.' });
    }

    const user = await User.findOne({
      $or: [{ usernameLower: identifier }, { email: identifier }],
    });

    if (!user) {
      return res.status(401).json({ error: 'Invalid username/email or password.' });
    }

    if (!user.passwordHash) {
      return res.status(401).json({
        error: 'This account uses Google Sign-In. Please continue with Google.',
      });
    }

    const valid = await bcrypt.compare(password, user.passwordHash);
    if (!valid) {
      return res.status(401).json({ error: 'Invalid username/email or password.' });
    }

    const token = signSessionToken(user);
    setSessionCookie(res, token);

    return res.json({
      message: 'Login successful',
      token,
      user: user.toClientDTO(),
    });
  } catch (err) {
    return next(err);
  }
}

export async function googleAuth(req, res, next) {
  try {
    const credential = String(req.body.credential || '').trim();
    const expectedClientId = process.env.GOOGLE_CLIENT_ID || process.env.VITE_GOOGLE_CLIENT_ID || '';

    if (!credential) {
      return res.status(400).json({ error: 'Missing Google ID token credential.' });
    }

    const verifyRes = await fetch(
      `https://oauth2.googleapis.com/tokeninfo?id_token=${encodeURIComponent(credential)}`
    );
    const claims = await verifyRes.json();
    if (!verifyRes.ok || !claims?.sub || !claims?.email) {
      return res.status(401).json({
        error: claims?.error_description || 'Invalid or expired Google ID token.',
      });
    }
    const validIssuers = new Set(['accounts.google.com', 'https://accounts.google.com']);
    if (claims.iss && !validIssuers.has(String(claims.iss))) {
      return res.status(401).json({ error: 'Invalid Google ID token issuer.' });
    }
    if (claims.email_verified !== true && claims.email_verified !== 'true') {
      return res.status(401).json({ error: 'Google account email is not verified.' });
    }
    if (expectedClientId && claims.aud !== expectedClientId) {
      return res.status(401).json({
        error: 'Google ID token audience mismatch. Check GOOGLE_CLIENT_ID.',
      });
    }

    const email = String(claims.email).toLowerCase();
    const googleId = String(claims.sub);
    const displayName = String(claims.name || email.split('@')[0]);
    const avatarUrl = String(claims.picture || '');

    let user = await User.findOne(
      googleId ? { $or: [{ googleId }, { email }] } : { email }
    );

    if (!user) {
      const username = await generateUniqueUsername(email);
      user = await User.create({
        username,
        usernameLower: username.toLowerCase(),
        email,
        googleId: googleId || undefined,
        name: displayName || username,
        avatarUrl,
        authProvider: 'google',
      });
    } else {
      let dirty = false;
      if (googleId && !user.googleId) {
        user.googleId = googleId;
        dirty = true;
      }
      if (avatarUrl && !user.avatarUrl) {
        user.avatarUrl = avatarUrl;
        dirty = true;
      }
      if (dirty) await user.save();
    }

    const token = signSessionToken(user);
    setSessionCookie(res, token);

    return res.json({
      message: 'Google login verified',
      token,
      user: user.toClientDTO(),
    });
  } catch (err) {
    return next(err);
  }
}

export async function me(req, res) {
  if (!req.user) {
    return res.status(401).json({ authenticated: false, error: 'Not authenticated' });
  }
  return res.json({
    authenticated: true,
    user: req.user.toClientDTO(),
  });
}

export function logout(req, res) {
  res.clearCookie(SESSION_COOKIE_NAME, getSessionCookieOptions(req));
  return res.json({ message: 'Logged out successfully' });
}
