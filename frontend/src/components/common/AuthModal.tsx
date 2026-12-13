import React, { useState, useEffect, useRef } from 'react';
import { X, AlertCircle, ShieldCheck, ArrowLeft, Lock, LogIn, UserPlus, Sparkles, CheckCircle2 } from 'lucide-react';
import { useUser } from '../../context/UserContext';
import { dbService } from '../../services/databaseService';
import { motion, AnimatePresence } from 'framer-motion';

declare global {
  interface Window {
    google?: {
      accounts?: {
        id?: {
          initialize: (config: {
            client_id: string;
            callback: (response: { credential?: string }) => void;
            auto_select?: boolean;
            cancel_on_tap_outside?: boolean;
          }) => void;
          renderButton: (
            parent: HTMLElement,
            options: Record<string, unknown>
          ) => void;
          disableAutoSelect?: () => void;
        };
        oauth2?: {
          initTokenClient: (config: {
            client_id: string;
            scope: string;
            prompt?: string;
            callback: (response: { access_token?: string; error?: string; error_description?: string }) => void;
          }) => {
            requestAccessToken: (overrideConfig?: { prompt?: string }) => void;
          };
        };
      };
    };
  }
}

export const GoogleLogo: React.FC<{ className?: string }> = ({ className = 'w-5 h-5' }) => (
  <svg className={className} viewBox="0 0 24 24" aria-hidden="true">
    <path
      fill="#4285F4"
      d="M23.745 12.27c0-.79-.07-1.54-.19-2.27h-11.3v4.51h6.47c-.29 1.48-1.14 2.73-2.4 3.58v3h3.86c2.26-2.09 3.56-5.17 3.56-8.82z"
    />
    <path
      fill="#34A853"
      d="M12.255 24c3.24 0 5.95-1.08 7.93-2.91l-3.86-3c-1.08.72-2.45 1.16-4.07 1.16-3.13 0-5.78-2.11-6.73-4.96h-3.98v3.09C3.515 21.3 7.565 24 12.255 24z"
    />
    <path
      fill="#FBBC05"
      d="M5.525 14.29c-.25-.72-.38-1.49-.38-2.29s.14-1.57.38-2.29V6.62h-3.98a11.86 11.86 0 000 10.76l3.98-3.09z"
    />
    <path
      fill="#EA4335"
      d="M12.255 4.75c1.77 0 3.35.61 4.6 1.8l3.42-3.42C18.205 1.19 15.495 0 12.255 0c-4.69 0-8.74 2.7-10.71 6.62l3.98 3.09c.95-2.85 3.6-4.96 6.73-4.96z"
    />
  </svg>
);

export const AuthModal: React.FC = () => {
  const {
    isAuthModalOpen,
    authPromptReason,
    closeAuthModal,
    loginWithGoogleIdToken,
    loginWithGoogle,
    login,
    register,
    switchUser,
    allRegisteredUsers,
    user,
  } = useUser();

  const googleClientId = (import.meta.env.VITE_GOOGLE_CLIENT_ID as string | undefined)?.trim();
  const googleButtonRef = useRef<HTMLDivElement | null>(null);
  const [gsiReady, setGsiReady] = useState(false);

  // 'main' = choice between Google button OR manual Sign In / Create Account
  // 'google-form' = setup instructions / fallback when VITE_GOOGLE_CLIENT_ID is not yet configured
  const [view, setView] = useState<'main' | 'google-form'>('main');
  const [manualMode, setManualMode] = useState<'login' | 'register'>('login');

  // Google form states
  const [googleEmail, setGoogleEmail] = useState('');
  const [googleName, setGoogleName] = useState('');
  const [googleUsername, setGoogleUsername] = useState('');

  // Manual login/register form states
  const [username, setUsername] = useState('');
  const [email, setEmail] = useState('');
  const [name, setName] = useState('');
  const [password, setPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');

  const [usernameStatus, setUsernameStatus] = useState<{ checking: boolean; available: boolean | null; reason?: string }>({
    checking: false,
    available: null,
  });
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (isAuthModalOpen) {
      setView('main');
      setManualMode('login');
      setError(null);
      setSubmitting(false);
      setUsernameStatus({ checking: false, available: null });
      setGoogleEmail('');
      setGoogleName('');
      setGoogleUsername('');
      setUsername('');
      setEmail('');
      setName('');
      setPassword('');
      setConfirmPassword('');
    }
  }, [isAuthModalOpen]);

  // Live uniqueness check for username when creating an account
  useEffect(() => {
    const candidate = view === 'google-form' ? googleUsername.trim() : manualMode === 'register' ? username.trim() : '';
    if (!candidate) {
      setUsernameStatus({ checking: false, available: null });
      return;
    }

    let cancelled = false;
    setUsernameStatus({ checking: true, available: null });
    const timer = setTimeout(() => {
      void dbService.checkUsernameAvailable(candidate).then((res) => {
        if (!cancelled) {
          setUsernameStatus({ checking: false, available: res.available, reason: res.reason });
        }
      });
    }, 300);

    return () => {
      cancelled = true;
      clearTimeout(timer);
    };
  }, [username, googleUsername, view, manualMode]);

  // Load Google Identity Services (GIS) SDK and render the official ID Token button
  useEffect(() => {
    if (!isAuthModalOpen || !googleClientId || view !== 'main') return;

    const initGisButton = () => {
      if (!window.google?.accounts?.id || !googleButtonRef.current) return;
      setGsiReady(true);
      window.google.accounts.id.initialize({
        client_id: googleClientId,
        auto_select: false,
        cancel_on_tap_outside: true,
        callback: async (response) => {
          if (!response.credential) {
            setError('Google sign-in did not return an ID token. Please try again.');
            return;
          }
          setSubmitting(true);
          setError(null);
          try {
            // Send raw signed JWT to backend for cryptographic verification (never trust on client)
            await loginWithGoogleIdToken(response.credential);
          } catch (err: any) {
            setError(err?.message || 'Google sign-in verification failed.');
          } finally {
            setSubmitting(false);
          }
        },
      });
      googleButtonRef.current.innerHTML = '';
      window.google.accounts.id.renderButton(googleButtonRef.current, {
        theme: 'outline',
        size: 'large',
        width: 360,
        text: 'continue_with',
        shape: 'pill',
        logo_alignment: 'left',
      });
    };

    if (window.google?.accounts?.id) {
      initGisButton();
      return;
    }

    const scriptId = 'google-identity-services';
    let script = document.getElementById(scriptId) as HTMLScriptElement | null;
    if (!script) {
      script = document.createElement('script');
      script.id = scriptId;
      script.src = 'https://accounts.google.com/gsi/client';
      script.async = true;
      script.defer = true;
      script.onload = initGisButton;
      document.head.appendChild(script);
    } else {
      script.addEventListener('load', initGisButton, { once: true });
    }
  }, [isAuthModalOpen, googleClientId, view, loginWithGoogleIdToken]);

  if (!isAuthModalOpen) return null;

  const handleGoogleFormSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);

    const trimmedEmail = googleEmail.trim().toLowerCase();
    if (!trimmedEmail || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(trimmedEmail)) {
      setError('Please enter a valid Google email address (e.g. you@gmail.com).');
      return;
    }

    if (googleUsername.trim() && usernameStatus.available === false) {
      setError(usernameStatus.reason || 'That username is already taken. Please choose another.');
      return;
    }

    const derivedName =
      googleName.trim() ||
      trimmedEmail
        .split('@')[0]
        .replace(/[._-]+/g, ' ')
        .replace(/\b\w/g, (c) => c.toUpperCase());

    setSubmitting(true);
    try {
      await loginWithGoogle({
        email: trimmedEmail,
        name: derivedName,
        username: googleUsername.trim() || undefined,
      });
    } catch (err: any) {
      setError(err?.message || 'Could not sign in with Google.');
    } finally {
      setSubmitting(false);
    }
  };

  const handleManualLogin = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);

    if (!username.trim() || !password.trim()) {
      setError('Please enter your username/email and password.');
      return;
    }

    setSubmitting(true);
    try {
      await login(username.trim(), password.trim());
    } catch (err: any) {
      setError(err?.message || 'Invalid username/email or password.');
    } finally {
      setSubmitting(false);
    }
  };

  const handleManualRegister = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);

    if (!username.trim() || !email.trim() || !password.trim()) {
      setError('Please fill in all required fields.');
      return;
    }
    if (usernameStatus.available === false) {
      setError(usernameStatus.reason || 'Username is already taken. Please choose a unique username.');
      return;
    }
    if (password !== confirmPassword) {
      setError('Passwords do not match.');
      return;
    }

    setSubmitting(true);
    try {
      await register({
        username: username.trim(),
        email: email.trim(),
        password: password.trim(),
        name: name.trim() || username.trim(),
      });
    } catch (err: any) {
      setError(err?.message || 'Registration failed.');
    } finally {
      setSubmitting(false);
    }
  };

  const handleSelectSavedAccount = async (accountId: string) => {
    setSubmitting(true);
    try {
      await switchUser(accountId);
    } catch (err: any) {
      setError(err?.message || 'Failed to switch account.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/65 backdrop-blur-md"
      role="dialog"
      aria-modal="true"
      aria-labelledby="auth-modal-title"
    >
      <motion.div
        initial={{ opacity: 0, scale: 0.96, y: 8 }}
        animate={{ opacity: 1, scale: 1, y: 0 }}
        exit={{ opacity: 0, scale: 0.96, y: 8 }}
        className="bg-white dark:bg-zinc-900 border border-zinc-200 dark:border-zinc-800 rounded-3xl max-w-md w-full p-6 shadow-2xl relative overflow-y-auto max-h-[92vh]"
      >
        {/* Close Button */}
        <button
          type="button"
          onClick={closeAuthModal}
          aria-label="Close sign in dialog"
          className="absolute top-5 right-5 p-1.5 rounded-full text-zinc-400 hover:text-zinc-700 dark:hover:text-zinc-200 hover:bg-zinc-100 dark:hover:bg-zinc-800 transition-colors"
        >
          <X className="w-5 h-5" />
        </button>

        {/* Contextual Reason Banner (e.g. triggered on Submit) */}
        {authPromptReason && (
          <div className="mb-4 p-3 rounded-2xl bg-blue-50 dark:bg-blue-950/40 border border-blue-200/80 dark:border-blue-800/60 text-xs text-blue-700 dark:text-blue-300 flex items-start gap-2.5 pr-7">
            <Lock className="w-4 h-4 flex-shrink-0 mt-0.5 text-blue-600 dark:text-blue-400" />
            <span>{authPromptReason}</span>
          </div>
        )}

        {/* Error Alert */}
        <AnimatePresence>
          {error && (
            <motion.div
              initial={{ opacity: 0, y: -6 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -6 }}
              className="mb-4 p-3 rounded-2xl bg-rose-500/10 border border-rose-500/20 text-rose-600 dark:text-rose-400 text-xs flex items-center gap-2"
            >
              <AlertCircle className="w-4 h-4 flex-shrink-0" />
              <span>{error}</span>
            </motion.div>
          )}
        </AnimatePresence>

        {/* VIEW 1: Main Login Choice (Google OR Own Account) */}
        {view === 'main' && (
          <div>
            {/* Header */}
            <div className="flex flex-col items-center text-center mb-5">
              <div className="w-11 h-11 rounded-2xl bg-gradient-to-tr from-blue-600 via-indigo-600 to-cyan-500 flex items-center justify-center text-white shadow-md shadow-blue-500/20 mb-3">
                <Sparkles className="w-5 h-5 fill-current" />
              </div>
              <h2
                id="auth-modal-title"
                className="text-lg font-bold tracking-tight text-zinc-900 dark:text-white"
              >
                {manualMode === 'login' ? 'Sign in to CodeSystem' : 'Create your account'}
              </h2>
              <p className="text-xs text-zinc-500 dark:text-zinc-400 mt-1">
                Continue with Google or use your own email &amp; password
              </p>
            </div>

            {/* Option 1: Official Google Identity Services (GIS) ID Token Button */}
            {googleClientId ? (
              <div className="w-full flex flex-col items-center gap-2">
                <div ref={googleButtonRef} className="min-h-[44px] flex items-center justify-center" />
                {!gsiReady && (
                  <span className="text-[11px] text-zinc-400">Loading Google Sign-In…</span>
                )}
              </div>
            ) : (
              <button
                type="button"
                onClick={() => {
                  setError(null);
                  setView('google-form');
                }}
                className="w-full py-2.5 px-4 rounded-full bg-white dark:bg-zinc-800 hover:bg-zinc-50 dark:hover:bg-zinc-700/80 text-zinc-800 dark:text-zinc-100 border border-zinc-300 dark:border-zinc-600 font-semibold text-xs sm:text-sm flex items-center justify-center gap-3 shadow-sm transition-all active:scale-[0.99]"
              >
                <GoogleLogo className="w-5 h-5" />
                <span>Continue with Google</span>
              </button>
            )}

            {/* Saved accounts quick picker (if any exist on this device) */}
            {allRegisteredUsers.length > 0 && (
              <div className="mt-3 space-y-1.5">
                <p className="text-[10px] font-semibold uppercase tracking-wider text-zinc-400 px-1">
                  Quick switch saved account
                </p>
                <div className="space-y-1.5 max-h-28 overflow-y-auto pr-0.5">
                  {allRegisteredUsers.map((acc) => {
                    const isCurrent = user?.id === acc.id;
                    return (
                      <button
                        key={acc.id}
                        type="button"
                        onClick={() => handleSelectSavedAccount(acc.id)}
                        className={`w-full p-2 rounded-2xl border text-left flex items-center justify-between transition-all ${
                          isCurrent
                            ? 'bg-blue-50 dark:bg-blue-950/40 border-blue-500/70'
                            : 'bg-zinc-50 dark:bg-zinc-800/60 border-zinc-200 dark:border-zinc-700 hover:border-blue-400'
                        }`}
                      >
                        <div className="flex items-center gap-2.5 min-w-0">
                          <img
                            src={acc.avatarUrl}
                            alt={acc.name}
                            className="w-7 h-7 rounded-full object-cover flex-shrink-0"
                          />
                          <div className="min-w-0">
                            <p className="text-xs font-bold text-zinc-900 dark:text-white truncate">
                              {acc.name}
                            </p>
                            <p className="text-[10px] text-zinc-500 dark:text-zinc-400 truncate">
                              {acc.email}
                            </p>
                          </div>
                        </div>
                        {isCurrent && <ShieldCheck className="w-4 h-4 text-blue-500 flex-shrink-0" />}
                      </button>
                    );
                  })}
                </div>
              </div>
            )}

            {/* Divider */}
            <div className="relative my-4">
              <div className="absolute inset-0 flex items-center">
                <div className="w-full border-t border-zinc-200 dark:border-zinc-800" />
              </div>
              <div className="relative flex justify-center text-[11px]">
                <span className="px-3 bg-white dark:bg-zinc-900 text-zinc-400 font-medium">
                  or continue with your own account
                </span>
              </div>
            </div>

            {/* Option 2: Manual Sign In / Create Account Tabs */}
            <div className="flex items-center gap-1 bg-zinc-100 dark:bg-zinc-800 p-1 rounded-2xl mb-4">
              <button
                type="button"
                onClick={() => {
                  setManualMode('login');
                  setError(null);
                }}
                className={`flex-1 py-1.5 px-3 rounded-xl text-xs font-semibold flex items-center justify-center gap-1.5 transition-all ${
                  manualMode === 'login'
                    ? 'bg-white dark:bg-zinc-700 text-blue-600 dark:text-blue-400 shadow-sm'
                    : 'text-zinc-600 dark:text-zinc-400 hover:text-zinc-900 dark:hover:text-white'
                }`}
              >
                <LogIn className="w-3.5 h-3.5" />
                <span>Sign In</span>
              </button>
              <button
                type="button"
                onClick={() => {
                  setManualMode('register');
                  setError(null);
                }}
                className={`flex-1 py-1.5 px-3 rounded-xl text-xs font-semibold flex items-center justify-center gap-1.5 transition-all ${
                  manualMode === 'register'
                    ? 'bg-white dark:bg-zinc-700 text-blue-600 dark:text-blue-400 shadow-sm'
                    : 'text-zinc-600 dark:text-zinc-400 hover:text-zinc-900 dark:hover:text-white'
                }`}
              >
                <UserPlus className="w-3.5 h-3.5" />
                <span>Create Account</span>
              </button>
            </div>

            {/* Manual Sign In Form */}
            {manualMode === 'login' && (
              <form onSubmit={handleManualLogin} className="space-y-3">
                <div>
                  <label className="block text-xs font-semibold text-zinc-700 dark:text-zinc-300 mb-1">
                    Username or Email
                  </label>
                  <input
                    type="text"
                    required
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                    placeholder="you@example.com or username"
                    className="w-full px-3.5 py-2 rounded-xl bg-zinc-50 dark:bg-zinc-800 border border-zinc-200 dark:border-zinc-700 text-xs text-zinc-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                  />
                </div>

                <div>
                  <label className="block text-xs font-semibold text-zinc-700 dark:text-zinc-300 mb-1">
                    Password
                  </label>
                  <input
                    type="password"
                    required
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    placeholder="••••••••"
                    className="w-full px-3.5 py-2 rounded-xl bg-zinc-50 dark:bg-zinc-800 border border-zinc-200 dark:border-zinc-700 text-xs text-zinc-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                  />
                </div>

                <button
                  type="submit"
                  className="w-full py-2.5 px-4 rounded-xl bg-blue-600 hover:bg-blue-700 text-white font-semibold text-xs flex items-center justify-center gap-2 shadow-sm transition-all active:scale-[0.99]"
                >
                  <LogIn className="w-4 h-4" />
                  <span>Sign In</span>
                </button>
              </form>
            )}

            {/* Manual Create Account Form */}
            {manualMode === 'register' && (
              <form onSubmit={handleManualRegister} className="space-y-2.5">
                <div className="grid grid-cols-2 gap-2.5">
                  <div>
                    <label className="block text-xs font-semibold text-zinc-700 dark:text-zinc-300 mb-1">
                      Full Name
                    </label>
                    <input
                      type="text"
                      value={name}
                      onChange={(e) => setName(e.target.value)}
                      placeholder="Your name"
                      className="w-full px-3 py-2 rounded-xl bg-zinc-50 dark:bg-zinc-800 border border-zinc-200 dark:border-zinc-700 text-xs text-zinc-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                    />
                  </div>
                  <div>
                    <label className="block text-xs font-semibold text-zinc-700 dark:text-zinc-300 mb-1">
                      Unique Username <span className="text-rose-500">*</span>
                    </label>
                    <input
                      type="text"
                      required
                      value={username}
                      onChange={(e) => setUsername(e.target.value)}
                      placeholder="coder_123"
                      className={`w-full px-3 py-2 rounded-xl bg-zinc-50 dark:bg-zinc-800 border text-xs text-zinc-900 dark:text-white focus:outline-none focus:ring-2 ${
                        usernameStatus.available === false
                          ? 'border-rose-500 focus:ring-rose-500'
                          : usernameStatus.available === true
                          ? 'border-emerald-500 focus:ring-emerald-500'
                          : 'border-zinc-200 dark:border-zinc-700 focus:ring-blue-500'
                      }`}
                    />
                  </div>
                </div>

                {username.trim() && (
                  <div className="text-[11px] flex items-center gap-1.5 px-1">
                    {usernameStatus.checking ? (
                      <span className="text-zinc-400">Checking username availability…</span>
                    ) : usernameStatus.available === true ? (
                      <span className="text-emerald-600 dark:text-emerald-400 flex items-center gap-1 font-medium">
                        <CheckCircle2 className="w-3.5 h-3.5" /> Username is available
                      </span>
                    ) : usernameStatus.available === false ? (
                      <span className="text-rose-600 dark:text-rose-400 flex items-center gap-1 font-medium">
                        <AlertCircle className="w-3.5 h-3.5" /> {usernameStatus.reason || 'Username already taken'}
                      </span>
                    ) : null}
                  </div>
                )}

                <div>
                  <label className="block text-xs font-semibold text-zinc-700 dark:text-zinc-300 mb-1">
                    Email Address <span className="text-rose-500">*</span>
                  </label>
                  <input
                    type="email"
                    required
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    placeholder="you@example.com"
                    className="w-full px-3 py-2 rounded-xl bg-zinc-50 dark:bg-zinc-800 border border-zinc-200 dark:border-zinc-700 text-xs text-zinc-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                  />
                </div>

                <div className="grid grid-cols-2 gap-2.5">
                  <div>
                    <label className="block text-xs font-semibold text-zinc-700 dark:text-zinc-300 mb-1">
                      Password <span className="text-rose-500">*</span>
                    </label>
                    <input
                      type="password"
                      required
                      value={password}
                      onChange={(e) => setPassword(e.target.value)}
                      placeholder="••••••••"
                      className="w-full px-3 py-2 rounded-xl bg-zinc-50 dark:bg-zinc-800 border border-zinc-200 dark:border-zinc-700 text-xs text-zinc-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                    />
                  </div>
                  <div>
                    <label className="block text-xs font-semibold text-zinc-700 dark:text-zinc-300 mb-1">
                      Confirm <span className="text-rose-500">*</span>
                    </label>
                    <input
                      type="password"
                      required
                      value={confirmPassword}
                      onChange={(e) => setConfirmPassword(e.target.value)}
                      placeholder="••••••••"
                      className={`w-full px-3 py-2 rounded-xl bg-zinc-50 dark:bg-zinc-800 border text-xs text-zinc-900 dark:text-white focus:outline-none focus:ring-2 ${
                        confirmPassword && password !== confirmPassword
                          ? 'border-rose-500 focus:ring-rose-500'
                          : 'border-zinc-200 dark:border-zinc-700 focus:ring-blue-500'
                      }`}
                    />
                  </div>
                </div>

                <button
                  type="submit"
                  className="w-full mt-1 py-2.5 px-4 rounded-xl bg-blue-600 hover:bg-blue-700 text-white font-semibold text-xs flex items-center justify-center gap-2 shadow-sm transition-all active:scale-[0.99]"
                >
                  <UserPlus className="w-4 h-4" />
                  <span>Create Account</span>
                </button>
              </form>
            )}

            <div className="mt-4 text-center">
              <button
                type="button"
                onClick={closeAuthModal}
                className="text-xs text-zinc-400 hover:text-zinc-600 dark:hover:text-zinc-300 transition-colors"
              >
                Continue browsing without signing in
              </button>
            </div>
          </div>
        )}

        {/* VIEW 2: Google Account Sign-In Form */}
        {view === 'google-form' && (
          <div>
            <button
              type="button"
              onClick={() => {
                setError(null);
                setView('main');
              }}
              className="mb-3 inline-flex items-center gap-1.5 text-xs font-medium text-zinc-500 hover:text-zinc-900 dark:hover:text-white transition-colors"
            >
              <ArrowLeft className="w-3.5 h-3.5" />
              <span>Back to all sign-in options</span>
            </button>

            <div className="flex flex-col items-center text-center mb-4">
              <GoogleLogo className="w-8 h-8 mb-2.5" />
              <h2
                id="auth-modal-title"
                className="text-lg font-bold text-zinc-900 dark:text-white"
              >
                Connect Real Google Sign-In
              </h2>
              <p className="text-[11px] text-zinc-500 dark:text-zinc-400 mt-1">
                To open the native Google account chooser popup with your device’s accounts, add{' '}
                <code className="px-1 py-0.5 rounded bg-zinc-100 dark:bg-zinc-800 text-blue-600 dark:text-blue-400">
                  VITE_GOOGLE_CLIENT_ID
                </code>{' '}
                in <code className="px-1 py-0.5 rounded bg-zinc-100 dark:bg-zinc-800">.env</code> and restart. Or enter your Google email below for local mode:
              </p>
            </div>

            <form onSubmit={handleGoogleFormSubmit} className="space-y-3.5">
              <div>
                <label
                  htmlFor="google-email-input"
                  className="block text-xs font-semibold text-zinc-700 dark:text-zinc-300 mb-1"
                >
                  Google Email <span className="text-rose-500">*</span>
                </label>
                <input
                  id="google-email-input"
                  type="email"
                  required
                  autoFocus
                  value={googleEmail}
                  onChange={(e) => setGoogleEmail(e.target.value)}
                  placeholder="yourname@gmail.com"
                  className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-50 dark:bg-zinc-800 border border-zinc-300 dark:border-zinc-700 text-sm text-zinc-900 dark:text-white placeholder-zinc-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
                />
              </div>

              <div>
                <label
                  htmlFor="google-name-input"
                  className="block text-xs font-semibold text-zinc-700 dark:text-zinc-300 mb-1"
                >
                  Display Name
                </label>
                <input
                  id="google-name-input"
                  type="text"
                  value={googleName}
                  onChange={(e) => setGoogleName(e.target.value)}
                  placeholder="e.g. Krishna"
                  className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-50 dark:bg-zinc-800 border border-zinc-300 dark:border-zinc-700 text-sm text-zinc-900 dark:text-white placeholder-zinc-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
                />
              </div>

              <div>
                <label
                  htmlFor="google-username-input"
                  className="block text-xs font-semibold text-zinc-700 dark:text-zinc-300 mb-1"
                >
                  Unique Username <span className="text-zinc-400 font-normal">(optional — auto-assigned if blank)</span>
                </label>
                <input
                  id="google-username-input"
                  type="text"
                  value={googleUsername}
                  onChange={(e) => setGoogleUsername(e.target.value)}
                  placeholder="e.g. krishna_dev"
                  className={`w-full px-3.5 py-2.5 rounded-xl bg-zinc-50 dark:bg-zinc-800 border text-sm text-zinc-900 dark:text-white placeholder-zinc-400 focus:outline-none focus:ring-2 ${
                    usernameStatus.available === false
                      ? 'border-rose-500 focus:ring-rose-500'
                      : usernameStatus.available === true
                      ? 'border-emerald-500 focus:ring-emerald-500'
                      : 'border-zinc-300 dark:border-zinc-700 focus:ring-blue-500'
                  }`}
                />
                {googleUsername.trim() && (
                  <p className="mt-1 text-[11px] flex items-center gap-1">
                    {usernameStatus.checking ? (
                      <span className="text-zinc-400">Checking username…</span>
                    ) : usernameStatus.available === true ? (
                      <span className="text-emerald-600 dark:text-emerald-400 flex items-center gap-1 font-medium">
                        <CheckCircle2 className="w-3.5 h-3.5" /> Username is available
                      </span>
                    ) : usernameStatus.available === false ? (
                      <span className="text-rose-600 dark:text-rose-400 flex items-center gap-1 font-medium">
                        <AlertCircle className="w-3.5 h-3.5" /> {usernameStatus.reason || 'Username already taken'}
                      </span>
                    ) : null}
                  </p>
                )}
              </div>

              <div className="pt-2 flex items-center justify-end gap-2">
                <button
                  type="button"
                  onClick={() => {
                    setError(null);
                    setView('main');
                  }}
                  className="px-4 py-2.5 rounded-full text-xs font-semibold text-zinc-600 dark:text-zinc-300 hover:bg-zinc-100 dark:hover:bg-zinc-800 transition-colors"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  disabled={submitting}
                  className="px-6 py-2.5 rounded-full bg-blue-600 hover:bg-blue-700 disabled:opacity-50 text-white font-semibold text-xs shadow-sm transition-all active:scale-95"
                >
                  {submitting ? 'Signing in…' : 'Continue with Google'}
                </button>
              </div>
            </form>
          </div>
        )}
      </motion.div>
    </div>
  );
};
