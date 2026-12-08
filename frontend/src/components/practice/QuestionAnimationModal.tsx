import React, { useState, useEffect, useRef, useMemo } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  X,
  Play,
  Pause,
  SkipBack,
  SkipForward,
  RotateCcw,
  Sparkles,
  Shuffle,
  CheckCircle2,
  HelpCircle,
  ArrowRight,
  RefreshCw,
  Gamepad2,
  Film,
  Trophy,
  Flame,
  Heart,
  Lightbulb,
  Zap,
  ChevronDown,
} from 'lucide-react';
import { QuestionItem } from '../../data/questionBank';
import {
  getAvailableTestCasesForQuestion,
  generateAutomaticSystemTestCase,
  parseUserTestCaseString,
  generateDynamicDryRun,
  detectVisualShapeLabel,
  PredefinedTestCase,
  GameDryRunStep,
  ParsedExample,
} from '../../engine/core/dynamicTestCaseDryRun';
import { DryRunStageCanvas } from './DryRunStageCanvas';

interface QuestionAnimationModalProps {
  question: QuestionItem | null;
  isOpen: boolean;
  onClose: () => void;
  initialPrompt?: boolean;
}

type PlayMode = 'GAME' | 'WATCH';

export const QuestionAnimationModal: React.FC<QuestionAnimationModalProps> = ({
  question,
  isOpen,
  onClose,
}) => {
  const [phase, setPhase] = useState<'ASK_CASE' | 'PLAYING_ANIMATION'>('ASK_CASE');
  const [playMode, setPlayMode] = useState<PlayMode>('GAME');

  // Active test case
  const [activeArray, setActiveArray] = useState<number[]>([]);
  const [activeTarget, setActiveTarget] = useState<number | undefined>(undefined);
  const [activeCaseLabel, setActiveCaseLabel] = useState<string>('Automatic Case');
  const [activeParsedExample, setActiveParsedExample] = useState<ParsedExample | null | undefined>(undefined);

  // Custom input
  const [customInputText, setCustomInputText] = useState<string>('');
  const [inputError, setInputError] = useState<string | null>(null);

  // Playback state
  const [currentStepIndex, setCurrentStepIndex] = useState(0);
  const [isPlaying, setIsPlaying] = useState(false);
  const [speed, setSpeed] = useState(1);
  const [testedCaseCount, setTestedCaseCount] = useState<number>(0);
  const timerRef = useRef<number | null>(null);

  // Game Mode HUD states
  const [score, setScore] = useState(0);
  const [combo, setCombo] = useState(0);
  const [bestCombo, setBestCombo] = useState(0);
  const [hearts, setHearts] = useState(3);
  const [solvedChallengeSteps, setSolvedChallengeSteps] = useState<Record<number, boolean>>({});
  const [totalAttempts, setTotalAttempts] = useState(0);
  const [correctAttempts, setCorrectAttempts] = useState(0);
  const [wrongOptionIdx, setWrongOptionIdx] = useState<number | null>(null);
  const [showHint, setShowHint] = useState(false);
  const [feedbackBanner, setFeedbackBanner] = useState<{ type: 'success' | 'error'; text: string } | null>(null);
  const [scorePopup, setScorePopup] = useState<string | null>(null);

  const [predefinedCases, setPredefinedCases] = useState<PredefinedTestCase[]>([]);

  // Reset when question changes
  useEffect(() => {
    if (question) {
      setPredefinedCases(getAvailableTestCasesForQuestion(question));
      setCustomInputText('');
      setInputError(null);
      setCurrentStepIndex(0);
      setIsPlaying(false);
      setTestedCaseCount(0);
      setPhase('ASK_CASE');
      resetGameStats();
    }
  }, [question]);

  useEffect(() => {
    if (!isOpen) {
      setIsPlaying(false);
      if (timerRef.current) clearInterval(timerRef.current);
    }
  }, [isOpen]);

  const resetGameStats = () => {
    setScore(0);
    setCombo(0);
    setBestCombo(0);
    setHearts(3);
    setSolvedChallengeSteps({});
    setTotalAttempts(0);
    setCorrectAttempts(0);
    setWrongOptionIdx(null);
    setShowHint(false);
    setFeedbackBanner(null);
    setScorePopup(null);
  };

  const handleStartAnimationWithCase = (
    arr: number[],
    label: string,
    target?: number,
    chosenMode?: PlayMode,
    parsedExample?: ParsedExample | null
  ) => {
    const modeToUse = chosenMode || playMode;
    setPlayMode(modeToUse);
    setActiveArray(arr);
    setActiveCaseLabel(label);
    setActiveTarget(target);
    setActiveParsedExample(parsedExample ?? null);
    setCurrentStepIndex(0);
    resetGameStats();
    setTestedCaseCount((prev) => prev + 1);
    setPhase('PLAYING_ANIMATION');
    // Auto-start playback in Watch mode, pause for user interaction in Game mode
    setIsPlaying(modeToUse === 'WATCH');
  };

  const handleApplyCustomCase = (e: React.FormEvent) => {
    e.preventDefault();
    setInputError(null);

    if (!customInputText.trim()) {
      handleUseAutomaticSystemCase();
      return;
    }

    try {
      const parsed = parseUserTestCaseString(customInputText);
      if (parsed.length > 12) {
        setInputError('Please enter at most 12 numbers so every game tile stays crisp and readable.');
        return;
      }
      handleStartAnimationWithCase(parsed, `Custom Case (${parsed.length} tiles)`);
    } catch (err: any) {
      setInputError(err.message || 'Invalid number format. Use commas or spaces.');
    }
  };

  const handleUseAutomaticSystemCase = () => {
    const auto = generateAutomaticSystemTestCase(6);
    handleStartAnimationWithCase(auto.array, 'Random Game Level', auto.target);
  };

  const handleAskForAnotherCase = () => {
    setIsPlaying(false);
    setPhase('ASK_CASE');
    setInputError(null);
  };

  // Compute dynamic game steps
  const steps: GameDryRunStep[] = useMemo(() => {
    if (!question || activeArray.length === 0) return [];
    return generateDynamicDryRun(question, activeArray, activeTarget, activeParsedExample);
  }, [question, activeArray, activeTarget, activeParsedExample]);

  const totalSteps = steps.length;
  const currentStep = steps[currentStepIndex] || steps[0];
  const prevStep = currentStepIndex > 0 ? steps[currentStepIndex - 1] : null;
  const maxVal = Math.max(...activeArray.map((n) => Math.abs(n)), 1);

  const hasUnsolvedChallenge =
    playMode === 'GAME' &&
    Boolean(currentStep?.challenge) &&
    !solvedChallengeSteps[currentStepIndex];

  const isFinished = totalSteps > 0 && currentStepIndex === totalSteps - 1 && !hasUnsolvedChallenge;

  // Clear per-step feedback when moving steps
  useEffect(() => {
    setWrongOptionIdx(null);
    setShowHint(false);
    setFeedbackBanner(null);
  }, [currentStepIndex]);

  // Playback timer (auto-pauses on unsolved Game Mode challenges)
  useEffect(() => {
    if (isPlaying && totalSteps > 0) {
      if (hasUnsolvedChallenge) {
        setIsPlaying(false);
        return;
      }
      const delay = Math.max(350, 1500 / speed);
      timerRef.current = window.setInterval(() => {
        setCurrentStepIndex((prev) => {
          if (prev < totalSteps - 1) {
            return prev + 1;
          } else {
            setIsPlaying(false);
            return prev;
          }
        });
      }, delay);
    } else if (timerRef.current) {
      clearInterval(timerRef.current);
      timerRef.current = null;
    }

    return () => {
      if (timerRef.current) clearInterval(timerRef.current);
    };
  }, [isPlaying, speed, totalSteps, hasUnsolvedChallenge]);

  // Handle Game Mode decision click
  const handleSelectChallengeOption = (optionIdx: number) => {
    if (!currentStep?.challenge || solvedChallengeSteps[currentStepIndex]) return;
    const challenge = currentStep.challenge;
    setTotalAttempts((n) => n + 1);

    if (optionIdx === challenge.correctIndex) {
      const nextCombo = combo + 1;
      const earned = 100 + (nextCombo - 1) * 50;
      setCorrectAttempts((n) => n + 1);
      setCombo(nextCombo);
      setBestCombo((b) => Math.max(b, nextCombo));
      setScore((s) => s + earned);
      setSolvedChallengeSteps((prev) => ({ ...prev, [currentStepIndex]: true }));
      setWrongOptionIdx(null);
      setFeedbackBanner({ type: 'success', text: challenge.successMsg });
      setScorePopup(`+${earned} pts${nextCombo > 1 ? ` · ${nextCombo}x COMBO!` : ''}`);
      setTimeout(() => setScorePopup(null), 1300);

      // Smoothly advance to the next step after letting the user see the celebration
      if (currentStepIndex < totalSteps - 1) {
        setTimeout(() => {
          setCurrentStepIndex((prev) => (prev === currentStepIndex ? prev + 1 : prev));
        }, 950);
      }
    } else {
      setWrongOptionIdx(optionIdx);
      setCombo(0);
      setHearts((h) => Math.max(0, h - 1));
      setShowHint(true);
      setFeedbackBanner({ type: 'error', text: `Not quite! Hint: ${challenge.hint}` });
    }
  };

  if (!isOpen || !question) return null;

  const visualShapeLabel = detectVisualShapeLabel(question);

  const getActionBadgeColor = (tag: GameDryRunStep['actionTag']) => {
    switch (tag) {
      case 'COMPARE':
        return 'bg-amber-500/20 text-amber-300 border-amber-500/40';
      case 'SWAP':
        return 'bg-rose-500/20 text-rose-300 border-rose-500/40';
      case 'WINDOW':
        return 'bg-indigo-500/20 text-indigo-300 border-indigo-500/40';
      case 'FOUND':
      case 'COMPLETE':
        return 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40';
      case 'UPDATE':
        return 'bg-sky-500/20 text-sky-300 border-sky-500/40';
      default:
        return 'bg-purple-500/20 text-purple-300 border-purple-500/40';
    }
  };

  const accuracy =
    totalAttempts > 0 ? Math.round((correctAttempts / totalAttempts) * 100) : 100;

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center p-3 sm:p-4 bg-black/75 backdrop-blur-md"
      role="dialog"
      aria-modal="true"
      aria-labelledby="modal-anim-title"
    >
      <motion.div
        initial={{ opacity: 0, scale: 0.95, y: 10 }}
        animate={{ opacity: 1, scale: 1, y: 0 }}
        exit={{ opacity: 0, scale: 0.95, y: 10 }}
        className="bg-white dark:bg-zinc-900 border border-zinc-200 dark:border-zinc-800 rounded-3xl max-w-4xl w-full p-5 sm:p-6 shadow-2xl flex flex-col gap-4 overflow-y-auto max-h-[94vh] relative"
      >
        {/* Top Header */}
        <div className="flex items-center justify-between pb-3 border-b border-zinc-100 dark:border-zinc-800 gap-3">
          <div className="flex items-center gap-3 min-w-0">
            <div className="w-10 h-10 rounded-2xl bg-gradient-to-tr from-purple-600 via-indigo-600 to-sky-500 text-white flex items-center justify-center shadow-md shadow-purple-500/25 flex-shrink-0">
              <Gamepad2 className="w-5 h-5" />
            </div>
            <div className="min-w-0">
              <div className="flex flex-wrap items-center gap-1.5">
                <span className="text-[11px] font-bold text-purple-600 dark:text-purple-400">
                  Interactive Dry-Run Arena
                </span>
                <span className="text-[10px] font-bold px-2 py-0.5 rounded-md bg-indigo-500/15 text-indigo-600 dark:text-indigo-300">
                  {visualShapeLabel}
                </span>
                <span className="text-[10px] font-semibold px-2 py-0.5 rounded-md bg-zinc-100 dark:bg-zinc-800 text-zinc-700 dark:text-zinc-300">
                  {question.difficulty}
                </span>
                <span className="text-[11px] text-zinc-400 truncate">• {question.subtopic}</span>
              </div>
              <h2
                id="modal-anim-title"
                className="text-base sm:text-lg font-extrabold text-zinc-900 dark:text-white truncate"
              >
                #{question.number}. {question.title}
              </h2>
            </div>
          </div>

          <button
            onClick={onClose}
            aria-label="Close animation modal"
            className="p-2 rounded-xl text-zinc-400 hover:text-zinc-700 dark:hover:text-zinc-200 hover:bg-zinc-100 dark:hover:bg-zinc-800 flex-shrink-0"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* ======================================================== */}
        {/* PHASE 1: LEVEL / TEST CASE & GAME MODE SELECTOR          */}
        {/* ======================================================== */}
        {phase === 'ASK_CASE' && (
          <div className="space-y-4 py-1">
            {/* Mode Choice Cards */}
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <button
                type="button"
                onClick={() => setPlayMode('GAME')}
                className={`p-4 rounded-2xl border-2 text-left transition-all flex items-start gap-3 ${
                  playMode === 'GAME'
                    ? 'bg-purple-50 dark:bg-purple-950/30 border-purple-500 ring-2 ring-purple-500/20'
                    : 'bg-zinc-50 dark:bg-zinc-800/50 border-zinc-200 dark:border-zinc-800 hover:border-purple-400'
                }`}
              >
                <div className="w-10 h-10 rounded-xl bg-purple-600 text-white flex items-center justify-center flex-shrink-0 shadow-sm">
                  <Gamepad2 className="w-5 h-5" />
                </div>
                <div>
                  <div className="flex items-center gap-1.5">
                    <span className="text-sm font-bold text-zinc-900 dark:text-white">
                      Play as a Game
                    </span>
                    <span className="text-[10px] font-bold px-1.5 py-0.5 rounded bg-purple-600 text-white">
                      BEST TO LEARN
                    </span>
                  </div>
                  <p className="text-xs text-zinc-500 dark:text-zinc-400 mt-1">
                    Make the algorithm’s next move yourself, earn combos &amp; points, and get instant coach tips!
                  </p>
                </div>
              </button>

              <button
                type="button"
                onClick={() => setPlayMode('WATCH')}
                className={`p-4 rounded-2xl border-2 text-left transition-all flex items-start gap-3 ${
                  playMode === 'WATCH'
                    ? 'bg-blue-50 dark:bg-blue-950/30 border-blue-500 ring-2 ring-blue-500/20'
                    : 'bg-zinc-50 dark:bg-zinc-800/50 border-zinc-200 dark:border-zinc-800 hover:border-blue-400'
                }`}
              >
                <div className="w-10 h-10 rounded-xl bg-blue-600 text-white flex items-center justify-center flex-shrink-0 shadow-sm">
                  <Film className="w-5 h-5" />
                </div>
                <div>
                  <span className="text-sm font-bold text-zinc-900 dark:text-white block">
                    Watch Animated Movie
                  </span>
                  <p className="text-xs text-zinc-500 dark:text-zinc-400 mt-1">
                    Sit back and watch the tiles animate step-by-step with live equations and timeline controls.
                  </p>
                </div>
              </button>
            </div>

            {/* Custom Input Form */}
            <form onSubmit={handleApplyCustomCase} className="space-y-2">
              <label className="block text-xs font-bold text-zinc-700 dark:text-zinc-300">
                1. Enter Your Own Numbers (or leave blank for a random level):
              </label>
              <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-2">
                <input
                  type="text"
                  value={customInputText}
                  onChange={(e) => setCustomInputText(e.target.value)}
                  placeholder="e.g. 12, 4, 19, 8, 23, 15"
                  className="flex-1 px-3.5 py-2.5 rounded-xl bg-zinc-50 dark:bg-zinc-800 border border-zinc-200 dark:border-zinc-700 text-xs text-zinc-900 dark:text-white font-mono focus:outline-none focus:ring-2 focus:ring-purple-500"
                />
                <button
                  type="submit"
                  className="px-5 py-2.5 rounded-xl bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-700 hover:to-indigo-700 text-white font-bold text-xs flex items-center justify-center gap-1.5 shadow-md shadow-purple-500/20 transition-all active:scale-95 whitespace-nowrap"
                >
                  <Play className="w-3.5 h-3.5 fill-current" />
                  <span>{playMode === 'GAME' ? 'Start Game' : 'Play Animation'}</span>
                </button>
              </div>
              {inputError && <p className="text-xs text-rose-500 font-medium">{inputError}</p>}
            </form>

            {/* Predefined Levels / Edge Cases */}
            <div>
              <label className="block text-xs font-bold text-zinc-700 dark:text-zinc-300 mb-2">
                2. Or Pick a Ready-Made Level / Edge Case:
              </label>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                {predefinedCases.map((tc, idx) => (
                  <button
                    key={idx}
                    type="button"
                    onClick={() => handleStartAnimationWithCase(tc.array, tc.label, tc.target, undefined, tc.parsedExample ?? null)}
                    className="p-3 rounded-2xl border border-zinc-200/80 dark:border-zinc-800 bg-zinc-50 dark:bg-zinc-800/60 hover:border-purple-400 dark:hover:border-purple-500 text-left transition-all group"
                  >
                    <div className="flex items-center justify-between">
                      <span className="text-xs font-bold text-zinc-800 dark:text-zinc-200 group-hover:text-purple-500">
                        {tc.label}
                      </span>
                      <ArrowRight className="w-3.5 h-3.5 text-zinc-400 group-hover:translate-x-0.5 transition-transform" />
                    </div>
                    <p className="text-[11px] font-mono text-zinc-500 mt-1 truncate">
                      {tc.rawInputPreview || `[${tc.array.join(', ')}]`}
                    </p>
                    <p className="text-[10px] text-zinc-400 mt-0.5 truncate">{tc.description}</p>
                  </button>
                ))}
              </div>
            </div>

            {/* Random System Level */}
            <div className="pt-2 border-t border-zinc-100 dark:border-zinc-800 flex items-center justify-between gap-3">
              <span className="text-xs text-zinc-500 flex items-center gap-1.5">
                <HelpCircle className="w-3.5 h-3.5 text-purple-500" />
                Want a fresh surprise level?
              </span>
              <button
                type="button"
                onClick={handleUseAutomaticSystemCase}
                className="px-4 py-2 rounded-xl bg-zinc-100 dark:bg-zinc-800 hover:bg-zinc-200 dark:hover:bg-zinc-700 text-zinc-800 dark:text-zinc-200 font-semibold text-xs flex items-center gap-1.5 transition-colors"
              >
                <Shuffle className="w-3.5 h-3.5" />
                <span>Generate Random Level</span>
              </button>
            </div>
          </div>
        )}

        {/* ======================================================== */}
        {/* PHASE 2: INTERACTIVE GAME / ANIMATION ARENA              */}
        {/* ======================================================== */}
        {phase === 'PLAYING_ANIMATION' && currentStep && (
          <div className="space-y-3.5">
            {/* Top Mode Switcher + Game HUD */}
            <div className="flex flex-wrap items-center justify-between gap-2.5 p-3 rounded-2xl bg-zinc-50 dark:bg-zinc-800/60 border border-zinc-200/70 dark:border-zinc-700/70">
              {/* Mode Toggle */}
              <div className="flex items-center gap-1 bg-zinc-200/70 dark:bg-zinc-900 p-1 rounded-xl">
                <button
                  type="button"
                  onClick={() => {
                    setPlayMode('GAME');
                    setIsPlaying(false);
                  }}
                  className={`px-3 py-1 rounded-lg text-xs font-bold flex items-center gap-1.5 transition-all ${
                    playMode === 'GAME'
                      ? 'bg-purple-600 text-white shadow-sm'
                      : 'text-zinc-600 dark:text-zinc-400 hover:text-zinc-900 dark:hover:text-white'
                  }`}
                >
                  <Gamepad2 className="w-3.5 h-3.5" />
                  <span>Game Mode</span>
                </button>
                <button
                  type="button"
                  onClick={() => setPlayMode('WATCH')}
                  className={`px-3 py-1 rounded-lg text-xs font-bold flex items-center gap-1.5 transition-all ${
                    playMode === 'WATCH'
                      ? 'bg-blue-600 text-white shadow-sm'
                      : 'text-zinc-600 dark:text-zinc-400 hover:text-zinc-900 dark:hover:text-white'
                  }`}
                >
                  <Film className="w-3.5 h-3.5" />
                  <span>Watch Mode</span>
                </button>
              </div>

              {/* Game Stats HUD (Score, Combo, Hearts) */}
              {playMode === 'GAME' ? (
                <div className="flex items-center gap-2.5 text-xs">
                  <div className="flex items-center gap-1 px-2.5 py-1 rounded-full bg-amber-500/15 text-amber-600 dark:text-amber-400 font-bold">
                    <Trophy className="w-3.5 h-3.5" />
                    <span>{score} pts</span>
                  </div>
                  <div
                    className={`flex items-center gap-1 px-2.5 py-1 rounded-full font-bold ${
                      combo > 0
                        ? 'bg-orange-500/20 text-orange-600 dark:text-orange-400'
                        : 'bg-zinc-200/70 dark:bg-zinc-800 text-zinc-500'
                    }`}
                  >
                    <Flame className="w-3.5 h-3.5" />
                    <span>{combo}x</span>
                  </div>
                  <div className="flex items-center gap-0.5 px-2 py-1 rounded-full bg-rose-500/10">
                    {[0, 1, 2].map((idx) => (
                      <Heart
                        key={idx}
                        className={`w-3.5 h-3.5 transition-all ${
                          idx < hearts
                            ? 'text-rose-500 fill-rose-500 scale-100'
                            : 'text-zinc-400/40 scale-90'
                        }`}
                      />
                    ))}
                  </div>
                </div>
              ) : (
                <div className="flex items-center gap-2 text-xs">
                  <span className="px-2.5 py-0.5 rounded-full font-bold bg-blue-500/10 text-blue-600 dark:text-blue-400">
                    {activeCaseLabel}
                  </span>
                  {testedCaseCount > 1 && (
                    <span className="text-[11px] text-emerald-600 dark:text-emerald-400 font-semibold">
                      ({testedCaseCount} cases)
                    </span>
                  )}
                </div>
              )}

              <button
                type="button"
                onClick={handleAskForAnotherCase}
                className="px-3 py-1.5 rounded-xl bg-white dark:bg-zinc-700 border border-zinc-200 dark:border-zinc-600 text-purple-600 dark:text-purple-300 font-semibold text-xs flex items-center gap-1.5 hover:bg-purple-50 dark:hover:bg-zinc-600 transition-colors"
              >
                <RefreshCw className="w-3.5 h-3.5" />
                <span>Change Level</span>
              </button>
            </div>

            {/* ======================================================== */}
            {/* ARCADE VISUAL STAGE (DARK GLOWING BOARD + MOTION TILES)  */}
            {/* ======================================================== */}
            <div className="relative rounded-3xl bg-gradient-to-b from-slate-950 via-indigo-950/90 to-slate-950 border border-indigo-500/25 p-4 sm:p-5 overflow-hidden shadow-xl">
              {/* Subtle Ambient Spotlight */}
              <div className="pointer-events-none absolute -top-20 left-1/2 -translate-x-1/2 w-96 h-40 bg-purple-500/20 blur-3xl rounded-full" />

              {/* Floating Score Popup */}
              <AnimatePresence>
                {scorePopup && (
                  <motion.div
                    initial={{ opacity: 0, y: 12, scale: 0.85 }}
                    animate={{ opacity: 1, y: -10, scale: 1.05 }}
                    exit={{ opacity: 0, y: -28, scale: 0.9 }}
                    className="absolute top-4 right-5 z-20 px-3.5 py-1.5 rounded-full bg-emerald-500 text-slate-950 font-extrabold text-xs shadow-lg shadow-emerald-500/40"
                  >
                    {scorePopup}
                  </motion.div>
                )}
              </AnimatePresence>

              {/* Stage Top Bar: Action Badge + Live Formula + Step Counter */}
              <div className="relative z-10 flex flex-wrap items-center justify-between gap-2 mb-4">
                <div className="flex items-center gap-2">
                  <span
                    className={`px-2.5 py-0.5 rounded-full text-[10px] font-extrabold uppercase tracking-wider border ${getActionBadgeColor(
                      currentStep.actionTag
                    )}`}
                  >
                    {currentStep.actionTag}
                  </span>
                  <span className="text-xs font-mono text-slate-400">
                    Step {currentStepIndex + 1} / {totalSteps}
                  </span>
                </div>

                {/* Live Math / Logic Equation Pill */}
                <div className="px-3 py-1 rounded-xl bg-slate-900/90 border border-slate-700/80 text-xs font-mono text-sky-300 shadow-inner max-w-full overflow-x-auto whitespace-nowrap">
                  {currentStep.formula}
                </div>
              </div>

              {/* Multi-Shape Animated Stage (2D Grid, Triangle, Tree, Linked List, Stack, Queue, String, or 1D Array) */}
              <DryRunStageCanvas step={currentStep} maxVal={maxVal} />

              {/* Plain-English Coach Insight Strip */}
              <div className="relative z-10 mt-2 p-3 rounded-2xl bg-slate-900/85 border border-slate-800 flex items-start gap-2.5">
                <div className="p-1.5 rounded-lg bg-amber-500/15 text-amber-400 flex-shrink-0 mt-0.5">
                  <Lightbulb className="w-4 h-4" />
                </div>
                <div className="text-xs leading-relaxed">
                  <p className="font-bold text-white">{currentStep.description}</p>
                  <p className="text-slate-300 mt-0.5">{currentStep.plainEnglishTip}</p>
                </div>
              </div>

              {/* Color Legend */}
              <div className="relative z-10 mt-3 flex flex-wrap items-center justify-center gap-x-4 gap-y-1 text-[10px] text-slate-400">
                <span className="flex items-center gap-1.5">
                  <span className="w-2.5 h-2.5 rounded-full bg-amber-400" /> Comparing
                </span>
                <span className="flex items-center gap-1.5">
                  <span className="w-2.5 h-2.5 rounded-full bg-rose-500" /> Swap / Reset
                </span>
                <span className="flex items-center gap-1.5">
                  <span className="w-2.5 h-2.5 rounded-full bg-indigo-400" /> Active Window
                </span>
                <span className="flex items-center gap-1.5">
                  <span className="w-2.5 h-2.5 rounded-full bg-emerald-400" /> Found / Sorted
                </span>
                <span className="flex items-center gap-1.5">
                  <span className="w-2.5 h-2.5 rounded-full bg-slate-600 opacity-50" /> Eliminated
                </span>
              </div>
            </div>

            {/* ======================================================== */}
            {/* INTERACTIVE GAME DECISION CARD (GAME MODE ONLY)          */}
            {/* ======================================================== */}
            <AnimatePresence mode="wait">
              {playMode === 'GAME' && currentStep.challenge && (
                <motion.div
                  key={`challenge-${currentStepIndex}`}
                  initial={{ opacity: 0, y: 8 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, y: -6 }}
                  className="p-4 rounded-2xl bg-gradient-to-r from-purple-500/10 via-indigo-500/10 to-sky-500/10 border-2 border-purple-500/30 space-y-3"
                >
                  <div className="flex items-center justify-between gap-2">
                    <div className="flex items-center gap-2 text-xs font-extrabold text-purple-700 dark:text-purple-300 uppercase tracking-wider">
                      <Zap className="w-4 h-4 fill-current" />
                      <span>Your Turn — Predict the Next Move!</span>
                    </div>
                    {!solvedChallengeSteps[currentStepIndex] && (
                      <button
                        type="button"
                        onClick={() => setShowHint((h) => !h)}
                        className="text-[11px] font-semibold text-amber-600 dark:text-amber-400 hover:underline flex items-center gap-1"
                      >
                        <Lightbulb className="w-3.5 h-3.5" />
                        <span>{showHint ? 'Hide Hint' : 'Need a Hint?'}</span>
                      </button>
                    )}
                  </div>

                  <p className="text-sm font-bold text-zinc-900 dark:text-white">
                    {currentStep.challenge.question}
                  </p>

                  {showHint && !feedbackBanner && (
                    <p className="text-xs p-2.5 rounded-xl bg-amber-500/10 border border-amber-500/20 text-amber-800 dark:text-amber-200">
                      💡 {currentStep.challenge.hint}
                    </p>
                  )}

                  <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2">
                    {currentStep.challenge.options.map((opt, idx) => {
                      const isSolved = Boolean(solvedChallengeSteps[currentStepIndex]);
                      const isCorrectOpt = idx === currentStep.challenge!.correctIndex;
                      const isWrongClicked = wrongOptionIdx === idx;

                      return (
                        <button
                          key={idx}
                          type="button"
                          disabled={isSolved}
                          onClick={() => handleSelectChallengeOption(idx)}
                          className={`p-3 rounded-xl border-2 text-left text-xs font-bold transition-all active:scale-[0.98] ${
                            isSolved && isCorrectOpt
                              ? 'bg-emerald-500/20 border-emerald-500 text-emerald-700 dark:text-emerald-300'
                              : isWrongClicked
                              ? 'bg-rose-500/15 border-rose-500 text-rose-700 dark:text-rose-300'
                              : 'bg-white dark:bg-zinc-800 border-zinc-200 dark:border-zinc-700 text-zinc-800 dark:text-zinc-100 hover:border-purple-500 hover:bg-purple-50/50 dark:hover:bg-purple-950/30'
                          }`}
                        >
                          {opt}
                        </button>
                      );
                    })}
                  </div>

                  {feedbackBanner && (
                    <div
                      className={`p-2.5 rounded-xl text-xs font-semibold flex items-center gap-2 ${
                        feedbackBanner.type === 'success'
                          ? 'bg-emerald-500/15 text-emerald-700 dark:text-emerald-300 border border-emerald-500/30'
                          : 'bg-rose-500/15 text-rose-700 dark:text-rose-300 border border-rose-500/30'
                      }`}
                    >
                      <CheckCircle2 className="w-4 h-4 flex-shrink-0" />
                      <span>{feedbackBanner.text}</span>
                    </div>
                  )}
                </motion.div>
              )}
            </AnimatePresence>

            {/* ======================================================== */}
            {/* VICTORY SUMMARY BANNER (FINAL STEP COMPLETE)             */}
            {/* ======================================================== */}
            {isFinished && (
              <motion.div
                initial={{ opacity: 0, scale: 0.96 }}
                animate={{ opacity: 1, scale: 1 }}
                className="p-4 rounded-2xl bg-gradient-to-r from-emerald-500/15 via-teal-500/15 to-sky-500/15 border border-emerald-500/30 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3"
              >
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 rounded-2xl bg-emerald-500 text-white flex items-center justify-center shadow-md shadow-emerald-500/30 flex-shrink-0">
                    <Trophy className="w-5 h-5" />
                  </div>
                  <div>
                    <h4 className="text-sm font-extrabold text-emerald-700 dark:text-emerald-300">
                      {playMode === 'GAME' ? 'Level Clear! Logic Mastered 🎉' : 'Dry-Run Complete! 🎉'}
                    </h4>
                    <p className="text-xs text-zinc-600 dark:text-zinc-300 mt-0.5">
                      {playMode === 'GAME'
                        ? `Score: ${score} pts · Accuracy: ${accuracy}% · Best Combo: ${bestCombo}x`
                        : `Completed all ${totalSteps} steps for "${question.title}".`}
                    </p>
                  </div>
                </div>
                <div className="flex items-center gap-2">
                  <button
                    type="button"
                    onClick={() => {
                      setCurrentStepIndex(0);
                      resetGameStats();
                      setIsPlaying(playMode === 'WATCH');
                    }}
                    className="px-3.5 py-2 rounded-xl bg-white dark:bg-zinc-800 border border-zinc-200 dark:border-zinc-700 text-xs font-bold text-zinc-800 dark:text-zinc-100 hover:bg-zinc-50"
                  >
                    Replay
                  </button>
                  <button
                    type="button"
                    onClick={handleAskForAnotherCase}
                    className="px-3.5 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold shadow-sm"
                  >
                    Next Level →
                  </button>
                </div>
              </motion.div>
            )}

            {/* Live Variable Chips (glow when value changes!) */}
            <div className="p-3 rounded-2xl bg-zinc-50 dark:bg-zinc-800/40 border border-zinc-200/60 dark:border-zinc-800">
              <span className="text-[10px] font-bold uppercase tracking-wider text-zinc-400 block mb-1.5">
                Live Memory / Variables
              </span>
              <div className="flex flex-wrap gap-2 text-xs font-mono">
                {Object.entries(currentStep.variables).map(([k, v]) => {
                  const changed = prevStep && String(prevStep.variables[k]) !== String(v);
                  return (
                    <motion.span
                      key={`${k}-${String(v)}`}
                      initial={changed ? { scale: 1.12 } : false}
                      animate={{ scale: 1 }}
                      className={`px-2.5 py-1 rounded-lg border transition-colors ${
                        changed
                          ? 'bg-purple-500/15 border-purple-400 text-purple-700 dark:text-purple-200 font-bold'
                          : 'bg-white dark:bg-zinc-800 border-zinc-200 dark:border-zinc-700 text-zinc-700 dark:text-zinc-300'
                      }`}
                    >
                      <span className="text-zinc-400">{k}:</span>{' '}
                      <span className="font-bold text-purple-600 dark:text-purple-400">
                        {String(v)}
                      </span>
                    </motion.span>
                  );
                })}
              </div>
            </div>

            {/* Interactive Step Timeline Scrubber */}
            <div className="space-y-1.5">
              <div className="flex items-center gap-1">
                {steps.map((s, idx) => (
                  <button
                    key={idx}
                    type="button"
                    onClick={() => {
                      setIsPlaying(false);
                      setCurrentStepIndex(idx);
                    }}
                    title={`Step ${idx + 1}: ${s.description}`}
                    className={`h-2 flex-1 rounded-full transition-all ${
                      idx === currentStepIndex
                        ? 'bg-purple-600 scale-y-125'
                        : idx < currentStepIndex
                        ? 'bg-emerald-500/70 hover:bg-emerald-500'
                        : 'bg-zinc-200 dark:bg-zinc-800 hover:bg-zinc-300 dark:hover:bg-zinc-700'
                    }`}
                  />
                ))}
              </div>
            </div>

            {/* Playback Controls */}
            <div className="flex flex-wrap items-center justify-between gap-2 pt-1">
              <div className="flex items-center gap-1.5">
                <button
                  onClick={() => {
                    setIsPlaying(false);
                    setCurrentStepIndex(0);
                    resetGameStats();
                  }}
                  className="p-2 rounded-xl text-zinc-500 hover:text-zinc-900 dark:hover:text-white hover:bg-zinc-100 dark:hover:bg-zinc-800"
                  title="Restart"
                >
                  <RotateCcw className="w-4 h-4" />
                </button>
                <button
                  onClick={() => {
                    setIsPlaying(false);
                    setCurrentStepIndex((p) => Math.max(0, p - 1));
                  }}
                  disabled={currentStepIndex <= 0}
                  className="p-2 rounded-xl text-zinc-500 hover:text-zinc-900 dark:hover:text-white hover:bg-zinc-100 dark:hover:bg-zinc-800 disabled:opacity-30"
                  title="Previous Step"
                >
                  <SkipBack className="w-4 h-4" />
                </button>
                <button
                  onClick={() => {
                    if (currentStepIndex >= totalSteps - 1) {
                      setCurrentStepIndex(0);
                    }
                    setIsPlaying((p) => !p);
                  }}
                  disabled={hasUnsolvedChallenge}
                  className="px-4 py-2 rounded-xl bg-purple-600 hover:bg-purple-700 disabled:opacity-40 text-white font-bold text-xs flex items-center gap-1.5 shadow-sm transition-all"
                >
                  {isPlaying ? (
                    <>
                      <Pause className="w-3.5 h-3.5 fill-current" />
                      <span>Pause</span>
                    </>
                  ) : (
                    <>
                      <Play className="w-3.5 h-3.5 fill-current" />
                      <span>{hasUnsolvedChallenge ? 'Answer Above to Continue' : 'Auto-Play'}</span>
                    </>
                  )}
                </button>
                <button
                  onClick={() => {
                    setIsPlaying(false);
                    setCurrentStepIndex((p) => Math.min(totalSteps - 1, p + 1));
                  }}
                  disabled={currentStepIndex >= totalSteps - 1}
                  className="p-2 rounded-xl text-zinc-500 hover:text-zinc-900 dark:hover:text-white hover:bg-zinc-100 dark:hover:bg-zinc-800 disabled:opacity-30"
                  title="Next Step"
                >
                  <SkipForward className="w-4 h-4" />
                </button>
              </div>

              {/* Speed Controls */}
              <div className="flex items-center gap-2">
                <div className="flex items-center gap-1 bg-zinc-100 dark:bg-zinc-800 p-1 rounded-xl text-xs font-mono">
                  {[0.5, 1, 1.5, 2].map((s) => (
                    <button
                      key={s}
                      type="button"
                      onClick={() => setSpeed(s)}
                      className={`px-2 py-0.5 rounded-lg transition-colors ${
                        speed === s
                          ? 'bg-white dark:bg-zinc-700 text-purple-600 dark:text-purple-400 font-bold shadow-sm'
                          : 'text-zinc-400 hover:text-zinc-700 dark:hover:text-zinc-200'
                      }`}
                    >
                      {s}x
                    </button>
                  ))}
                </div>
              </div>
            </div>
          </div>
        )}
      </motion.div>
    </div>
  );
};
