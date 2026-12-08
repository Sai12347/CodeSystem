import React from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { ArrowRight, ArrowLeft, RotateCcw, ChevronDown } from 'lucide-react';
import { VisualElementFrame } from '../../data/questionBank';
import { GameDryRunStep } from '../../engine/core/dynamicTestCaseDryRun';

interface DryRunStageCanvasProps {
  step: GameDryRunStep;
  maxVal: number;
}

export function getTileVisualStyle(state: VisualElementFrame['state']): string {
  switch (state) {
    case 'comparing':
      return 'bg-gradient-to-b from-amber-400 to-orange-500 text-slate-950 border-amber-300 shadow-[0_0_22px_rgba(251,191,36,0.55)]';
    case 'swapping':
      return 'bg-gradient-to-b from-rose-500 to-pink-600 text-white border-rose-300 shadow-[0_0_24px_rgba(244,63,94,0.6)]';
    case 'sorted':
      return 'bg-gradient-to-b from-emerald-500 to-teal-600 text-white border-emerald-300 shadow-[0_0_16px_rgba(16,185,129,0.4)]';
    case 'found':
      return 'bg-gradient-to-b from-emerald-400 to-green-600 text-slate-950 border-emerald-200 ring-4 ring-emerald-400/50 shadow-[0_0_30px_rgba(52,211,153,0.75)]';
    case 'active':
      return 'bg-gradient-to-b from-sky-400 to-blue-600 text-white border-sky-300 shadow-[0_0_22px_rgba(56,189,248,0.55)]';
    case 'window':
      return 'bg-gradient-to-b from-indigo-500/85 to-violet-600/85 text-white border-indigo-300 ring-2 ring-indigo-400/40 shadow-[0_0_18px_rgba(129,140,248,0.45)]';
    case 'eliminated':
      return 'bg-slate-800/50 text-slate-500 border-slate-700/50 opacity-35';
    default:
      return 'bg-gradient-to-b from-slate-700 to-slate-800 text-slate-100 border-slate-600 shadow-md';
  }
}

export const DryRunStageCanvas: React.FC<DryRunStageCanvasProps> = ({ step, maxVal }) => {
  const visual = step.visual;

  // =========================================================================
  // 1. REAL 2D TRIANGLE / PYRAMID (Pascal's Triangle, Triangle DP)
  // =========================================================================
  if (visual?.kind === 'triangle') {
    return (
      <div className="relative z-10 w-full min-h-[210px] flex flex-col items-center justify-center gap-2.5 py-3 px-2 overflow-x-auto">
        {visual.subtitle && (
          <span className="text-[11px] font-semibold text-indigo-300 tracking-wide mb-1">
            {visual.subtitle}
          </span>
        )}
        <div className="flex flex-col items-center gap-2.5">
          {visual.rows.map((row, rIdx) => (
            <div key={`tri-row-${rIdx}`} className="flex items-center justify-center gap-2.5">
              <span className="text-[10px] font-mono text-slate-500 w-7 text-right mr-1">
                R{rIdx}
              </span>
              {row.map((cell) => (
                <motion.div
                  key={cell.id}
                  layout
                  initial={{ opacity: 0, scale: 0.7, y: -8 }}
                  animate={{ opacity: 1, scale: cell.state === 'found' ? 1.08 : 1, y: 0 }}
                  transition={{ type: 'spring', stiffness: 360, damping: 24 }}
                  className="relative flex flex-col items-center"
                >
                  {cell.badge && (
                    <span className="absolute -top-3.5 px-1.5 py-0.2 rounded-full text-[9px] font-mono font-extrabold bg-fuchsia-500 text-white shadow-sm whitespace-nowrap z-10">
                      {cell.badge}
                    </span>
                  )}
                  <div
                    className={`w-11 h-11 sm:w-12 sm:h-12 rounded-2xl border-2 flex items-center justify-center font-mono font-extrabold text-sm ${getTileVisualStyle(
                      cell.state
                    )}`}
                  >
                    {cell.value}
                  </div>
                </motion.div>
              ))}
              <span className="w-7 ml-1" />
            </div>
          ))}
        </div>
      </div>
    );
  }

  // =========================================================================
  // 2. REAL 2D SQUARE / RECTANGULAR MATRIX GRID
  // =========================================================================
  if (visual?.kind === 'matrix') {
    const colCount = visual.rows[0]?.length || 3;
    return (
      <div className="relative z-10 w-full min-h-[220px] flex flex-col items-center justify-center gap-2 py-3 px-2 overflow-x-auto">
        {visual.subtitle && (
          <span className="text-[11px] font-semibold text-indigo-300 tracking-wide mb-1">
            {visual.subtitle}
          </span>
        )}

        <div className="inline-flex flex-col gap-2">
          {/* Column Headers */}
          {visual.colLabels && (
            <div className="flex items-center gap-2 pl-9">
              {visual.colLabels.slice(0, colCount).map((cl, idx) => (
                <span
                  key={idx}
                  className="w-14 sm:w-16 text-center text-[10px] font-mono font-bold text-slate-400"
                >
                  {cl}
                </span>
              ))}
            </div>
          )}

          {/* Matrix Rows */}
          {visual.rows.map((row, rIdx) => (
            <div key={`mat-row-${rIdx}`} className="flex items-center gap-2">
              {visual.rowLabels && (
                <span className="w-7 text-right text-[10px] font-mono font-bold text-slate-400">
                  {visual.rowLabels[rIdx] || `R${rIdx}`}
                </span>
              )}
              {row.map((cell) => (
                <motion.div
                  key={cell.id}
                  layout
                  initial={{ opacity: 0.7, scale: 0.9 }}
                  animate={{
                    opacity: cell.state === 'eliminated' ? 0.38 : 1,
                    scale: cell.state === 'comparing' || cell.state === 'found' ? 1.07 : 1,
                  }}
                  transition={{ type: 'spring', stiffness: 360, damping: 24 }}
                  className="relative"
                >
                  {cell.badge && (
                    <span className="absolute -top-2.5 left-1/2 -translate-x-1/2 px-1.5 py-0.2 rounded-full text-[9px] font-mono font-extrabold bg-fuchsia-500 text-white shadow-sm whitespace-nowrap z-10">
                      {cell.badge}
                    </span>
                  )}
                  <div
                    className={`w-14 h-14 sm:w-16 sm:h-16 rounded-2xl border-2 flex items-center justify-center font-mono font-extrabold text-xs sm:text-sm ${getTileVisualStyle(
                      cell.state
                    )}`}
                  >
                    {cell.value}
                  </div>
                </motion.div>
              ))}
            </div>
          ))}
        </div>
      </div>
    );
  }

  // =========================================================================
  // 3. REAL LINKED LIST NODES WITH ARROWS
  // =========================================================================
  if (visual?.kind === 'linked-list') {
    return (
      <div className="relative z-10 w-full min-h-[190px] flex flex-col items-center justify-center gap-3 py-4 px-2 overflow-x-auto">
        {visual.subtitle && (
          <span className="text-[11px] font-semibold text-indigo-300 tracking-wide">
            {visual.subtitle}
          </span>
        )}
        <div className="flex items-center justify-center gap-1.5 sm:gap-2">
          {visual.nodes.map((node, idx) => (
            <React.Fragment key={node.id}>
              <motion.div
                layout
                animate={{ y: node.state === 'swapping' || node.state === 'comparing' ? -6 : 0 }}
                className="flex flex-col items-center gap-1.5"
              >
                <div className="h-6 flex items-end">
                  {node.pointer && (
                    <span className="px-2 py-0.5 rounded-full text-[9px] font-mono font-extrabold bg-fuchsia-500 text-white shadow-sm whitespace-nowrap">
                      {node.pointer}
                    </span>
                  )}
                </div>
                <div
                  className={`flex items-center rounded-2xl border-2 overflow-hidden ${getTileVisualStyle(
                    node.state
                  )}`}
                >
                  <div className="px-3.5 py-2.5 font-mono font-extrabold text-sm">
                    {node.value}
                  </div>
                  <div className="px-2 py-2.5 border-l border-white/25 text-[10px] font-mono opacity-80">
                    •
                  </div>
                </div>
                <span className="text-[10px] font-mono text-slate-500">Node {idx}</span>
              </motion.div>

              {/* Directional Link Arrow */}
              <div className="flex items-center text-slate-300 mt-2">
                {node.arrow === 'left' ? (
                  <ArrowLeft className="w-5 h-5 text-emerald-400" />
                ) : node.arrow === 'cycle' ? (
                  <span className="flex items-center gap-1 text-[10px] font-mono text-amber-400 font-bold">
                    <RotateCcw className="w-4 h-4" /> loop
                  </span>
                ) : node.arrow === 'null' ? (
                  <span className="text-[10px] font-mono text-slate-500 px-1.5 py-0.5 rounded bg-slate-800 border border-slate-700">
                    NULL
                  </span>
                ) : (
                  <ArrowRight className="w-5 h-5 text-sky-400" />
                )}
              </div>
            </React.Fragment>
          ))}
        </div>
      </div>
    );
  }

  // =========================================================================
  // 4. REAL VERTICAL LIFO STACK BUCKET + INPUT STREAM
  // =========================================================================
  if (visual?.kind === 'stack') {
    return (
      <div className="relative z-10 w-full min-h-[210px] flex flex-col items-center justify-center gap-3 py-3 px-2">
        {visual.subtitle && (
          <span className="text-[11px] font-semibold text-indigo-300 tracking-wide">
            {visual.subtitle}
          </span>
        )}
        <div className="w-full flex flex-col sm:flex-row items-center justify-around gap-6">
          {/* Input Stream */}
          <div className="flex flex-col items-center gap-2">
            <span className="text-[10px] font-mono uppercase tracking-wider text-slate-400">
              Input Stream
            </span>
            <div className="flex items-center gap-1.5 flex-wrap justify-center">
              {visual.inputItems.map((it) => (
                <div key={it.id} className="flex flex-col items-center gap-1">
                  <div className="h-4">
                    {it.badge && (
                      <span className="px-1.5 py-0.2 rounded-full text-[9px] font-mono font-bold bg-fuchsia-500 text-white">
                        {it.badge}
                      </span>
                    )}
                  </div>
                  <div
                    className={`w-10 h-10 rounded-xl border-2 flex items-center justify-center font-mono font-extrabold text-sm ${getTileVisualStyle(
                      it.state
                    )}`}
                  >
                    {it.value}
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Vertical LIFO Stack Bucket */}
          <div className="flex flex-col items-center gap-1.5">
            <span className="text-[10px] font-mono uppercase tracking-wider text-sky-300 font-bold">
              {visual.stackTitle || 'LIFO Stack'} (Open Top ↓)
            </span>
            <div className="w-32 min-h-[135px] px-2.5 pb-2.5 pt-3 rounded-b-2xl border-x-2 border-b-4 border-indigo-400/60 bg-slate-900/70 flex flex-col-reverse items-center gap-1.5">
              <AnimatePresence mode="popLayout">
                {visual.stackItems.length === 0 ? (
                  <span className="text-[11px] font-mono text-slate-500 my-auto">empty</span>
                ) : (
                  visual.stackItems.map((st) => (
                    <motion.div
                      key={st.id}
                      layout
                      initial={{ opacity: 0, y: -22, scale: 0.85 }}
                      animate={{ opacity: 1, y: 0, scale: 1 }}
                      exit={{ opacity: 0, y: -24, scale: 0.8 }}
                      className={`w-full py-1.5 px-3 rounded-xl border-2 flex items-center justify-between font-mono font-extrabold text-xs ${getTileVisualStyle(
                        st.state
                      )}`}
                    >
                      <span>{st.value}</span>
                      {st.label && (
                        <span className="text-[9px] px-1.5 py-0.2 rounded bg-black/25">
                          {st.label}
                        </span>
                      )}
                    </motion.div>
                  ))
                )}
              </AnimatePresence>
            </div>
          </div>
        </div>
      </div>
    );
  }

  // =========================================================================
  // 5. REAL FIFO QUEUE PIPE
  // =========================================================================
  if (visual?.kind === 'queue') {
    return (
      <div className="relative z-10 w-full min-h-[180px] flex flex-col items-center justify-center gap-3 py-4 px-2 overflow-x-auto">
        {visual.subtitle && (
          <span className="text-[11px] font-semibold text-indigo-300 tracking-wide">
            {visual.subtitle}
          </span>
        )}
        <div className="flex items-center gap-3">
          <span className="text-[10px] font-mono font-bold text-emerald-400 whitespace-nowrap">
            ← DEQUEUE (FRONT)
          </span>
          <div className="min-w-[220px] px-4 py-3 border-y-2 border-indigo-400/60 bg-slate-900/60 flex items-center gap-2.5">
            <AnimatePresence mode="popLayout">
              {visual.items.map((item) => (
                <motion.div
                  key={item.id}
                  layout
                  initial={{ opacity: 0, x: 24 }}
                  animate={{ opacity: 1, x: 0 }}
                  exit={{ opacity: 0, x: -24 }}
                  className="flex flex-col items-center gap-1"
                >
                  {item.badge && (
                    <span className="px-1.5 py-0.2 rounded-full text-[9px] font-mono font-bold bg-fuchsia-500 text-white">
                      {item.badge}
                    </span>
                  )}
                  <div
                    className={`w-12 h-12 rounded-xl border-2 flex items-center justify-center font-mono font-extrabold text-sm ${getTileVisualStyle(
                      item.state
                    )}`}
                  >
                    {item.value}
                  </div>
                </motion.div>
              ))}
            </AnimatePresence>
          </div>
          <span className="text-[10px] font-mono font-bold text-sky-400 whitespace-nowrap">
            ENQUEUE (REAR) ←
          </span>
        </div>
      </div>
    );
  }

  // =========================================================================
  // 6. REAL HIERARCHICAL BINARY TREE / BST
  // =========================================================================
  if (visual?.kind === 'tree') {
    return (
      <div className="relative z-10 w-full min-h-[215px] flex flex-col items-center justify-center gap-3 py-3 px-2 overflow-x-auto">
        {visual.subtitle && (
          <span className="text-[11px] font-semibold text-indigo-300 tracking-wide">
            {visual.subtitle}
          </span>
        )}
        <div className="flex flex-col items-center gap-4 w-full max-w-md">
          {visual.levels.map((level, lIdx) => (
            <div
              key={`tree-lvl-${lIdx}`}
              className="w-full flex items-center justify-around gap-2"
            >
              {level.map((node) => (
                <motion.div
                  key={node.id}
                  layout
                  animate={{ scale: node.state === 'comparing' || node.state === 'found' ? 1.12 : 1 }}
                  className="relative flex flex-col items-center"
                >
                  {node.badge && (
                    <span className="absolute -top-3.5 px-1.5 py-0.2 rounded-full text-[9px] font-mono font-extrabold bg-fuchsia-500 text-white shadow-sm whitespace-nowrap">
                      {node.badge}
                    </span>
                  )}
                  <div
                    className={`w-11 h-11 sm:w-12 sm:h-12 rounded-full border-2 flex items-center justify-center font-mono font-extrabold text-sm ${getTileVisualStyle(
                      node.state
                    )}`}
                  >
                    {node.value ?? '·'}
                  </div>
                </motion.div>
              ))}
            </div>
          ))}
        </div>
      </div>
    );
  }

  // =========================================================================
  // 7. CHARACTER STRING TILES
  // =========================================================================
  if (visual?.kind === 'string') {
    return (
      <div className="relative z-10 w-full min-h-[185px] flex flex-col items-center justify-center gap-3 py-4 px-2 overflow-x-auto">
        {visual.subtitle && (
          <span className="text-[11px] font-semibold text-indigo-300 tracking-wide">
            {visual.subtitle}
          </span>
        )}
        <div className="flex items-end justify-center gap-2 sm:gap-2.5">
          {visual.chars.map((ch) => (
            <motion.div
              key={ch.id}
              layout
              animate={{
                y: ch.state === 'comparing' || ch.state === 'found' ? -6 : 0,
                opacity: ch.state === 'eliminated' ? 0.35 : 1,
              }}
              className="flex flex-col items-center gap-1.5"
            >
              <div className="h-6 flex items-end">
                {ch.subLabel && (
                  <span className="px-2 py-0.5 rounded-full text-[10px] font-mono font-extrabold bg-fuchsia-500 text-white">
                    {ch.subLabel}
                  </span>
                )}
              </div>
              <div
                className={`w-12 h-12 sm:w-14 sm:h-14 rounded-2xl border-2 flex items-center justify-center font-mono font-extrabold text-lg ${getTileVisualStyle(
                  ch.state
                )}`}
              >
                &apos;{ch.value}&apos;
              </div>
              <span className="text-[10px] font-mono text-slate-400">[{ch.label}]</span>
            </motion.div>
          ))}
        </div>
      </div>
    );
  }

  // =========================================================================
  // 8. DEFAULT: 1D ANIMATED NUMBER TILES / BARS
  // =========================================================================
  return (
    <div className="relative z-10 w-full min-h-[195px] flex items-end justify-center gap-2 sm:gap-3.5 py-4 px-2 overflow-x-auto">
      <AnimatePresence mode="popLayout">
        {step.elements.map((el) => {
          const numVal = typeof el.value === 'number' ? el.value : 10;
          const barHeightPx = Math.round(58 + (Math.abs(numVal) / maxVal) * 76);
          const isHighlighted =
            el.state === 'comparing' ||
            el.state === 'swapping' ||
            el.state === 'found' ||
            el.state === 'active';

          return (
            <motion.div
              key={el.id}
              layout
              initial={{ opacity: 0, y: 18, scale: 0.85 }}
              animate={{
                opacity: el.state === 'eliminated' ? 0.35 : 1,
                y: el.state === 'swapping' ? -10 : el.state === 'found' ? -8 : isHighlighted ? -4 : 0,
                scale: el.state === 'found' ? 1.08 : isHighlighted ? 1.04 : 1,
              }}
              exit={{ opacity: 0, scale: 0.8 }}
              transition={{ type: 'spring', stiffness: 360, damping: 24 }}
              className="flex flex-col items-center gap-1.5 min-w-[46px] sm:min-w-[54px]"
            >
              <div className="h-7 flex flex-col items-center justify-end">
                {el.subLabel && (
                  <motion.div
                    initial={{ y: -6, opacity: 0 }}
                    animate={{ y: [0, -3, 0], opacity: 1 }}
                    transition={{ duration: 1.1, repeat: Infinity, ease: 'easeInOut' }}
                    className="flex flex-col items-center"
                  >
                    <span className="px-2 py-0.5 rounded-full text-[10px] font-mono font-extrabold bg-fuchsia-500 text-white shadow-md shadow-fuchsia-500/40 whitespace-nowrap">
                      {el.subLabel}
                    </span>
                    <ChevronDown className="w-3 h-3 text-fuchsia-400 -mt-0.5" />
                  </motion.div>
                )}
              </div>

              <div
                style={{ height: `${barHeightPx}px` }}
                className={`w-12 sm:w-14 rounded-2xl border-2 flex flex-col items-center justify-center font-mono font-extrabold text-sm sm:text-base transition-colors ${getTileVisualStyle(
                  el.state
                )}`}
              >
                <span>{el.value}</span>
              </div>

              <span className="text-[10px] font-mono font-semibold text-slate-400">
                [{el.label}]
              </span>
            </motion.div>
          );
        })}
      </AnimatePresence>
    </div>
  );
};
