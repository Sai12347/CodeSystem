import React, { useEffect, useRef, useState } from 'react';
import { Check, ChevronDown, ChevronLeft, ChevronRight, Code2 } from 'lucide-react';
import { PROGRAMMING_LANGUAGES, ProgrammingLanguage } from '../../utils/languageSupport';

interface LanguageSelectorProps {
  value: ProgrammingLanguage;
  onChange: (language: ProgrammingLanguage) => void;
}

export const LanguageSelector: React.FC<LanguageSelectorProps> = ({ value, onChange }) => {
  const [open, setOpen] = useState(false);
  const containerRef = useRef<HTMLDivElement>(null);

  const currentIndex = Math.max(
    0,
    PROGRAMMING_LANGUAGES.findIndex((opt) => opt.id === value)
  );
  const current = PROGRAMMING_LANGUAGES[currentIndex] || PROGRAMMING_LANGUAGES[0];

  useEffect(() => {
    if (!open) return;
    const handlePointerDown = (e: MouseEvent) => {
      if (containerRef.current && !containerRef.current.contains(e.target as Node)) {
        setOpen(false);
      }
    };
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        setOpen(false);
      }
    };
    document.addEventListener('mousedown', handlePointerDown);
    document.addEventListener('keydown', handleKeyDown);
    return () => {
      document.removeEventListener('mousedown', handlePointerDown);
      document.removeEventListener('keydown', handleKeyDown);
    };
  }, [open]);

  const stepLanguage = (delta: number) => {
    const nextIndex = (currentIndex + delta + PROGRAMMING_LANGUAGES.length) % PROGRAMMING_LANGUAGES.length;
    onChange(PROGRAMMING_LANGUAGES[nextIndex].id);
  };

  return (
    <div ref={containerRef} className="relative inline-flex items-center gap-1">
      <button
        type="button"
        onClick={() => stepLanguage(-1)}
        aria-label="Previous programming language"
        title="Previous language"
        className="p-1.5 rounded-xl bg-zinc-100 dark:bg-zinc-800 hover:bg-zinc-200 dark:hover:bg-zinc-700 text-zinc-600 dark:text-zinc-300 transition-colors"
      >
        <ChevronLeft className="w-3.5 h-3.5" />
      </button>

      <button
        type="button"
        onClick={() => setOpen((prev) => !prev)}
        aria-haspopup="listbox"
        aria-expanded={open}
        aria-label={`Programming language: ${current.label}`}
        className="min-w-[168px] px-3 py-1.5 rounded-xl bg-zinc-100 dark:bg-zinc-800 hover:bg-zinc-200/80 dark:hover:bg-zinc-700/80 border border-zinc-200/80 dark:border-zinc-700 text-xs font-semibold text-zinc-900 dark:text-white flex items-center justify-between gap-2 transition-colors"
      >
        <span className="flex items-center gap-2">
          <Code2 className="w-3.5 h-3.5 text-blue-600 dark:text-blue-400 flex-shrink-0" />
          <span>{current.label}</span>
        </span>
        <ChevronDown
          className={`w-3.5 h-3.5 text-zinc-400 transition-transform ${open ? 'rotate-180' : ''}`}
        />
      </button>

      <button
        type="button"
        onClick={() => stepLanguage(1)}
        aria-label="Next programming language"
        title="Next language"
        className="p-1.5 rounded-xl bg-zinc-100 dark:bg-zinc-800 hover:bg-zinc-200 dark:hover:bg-zinc-700 text-zinc-600 dark:text-zinc-300 transition-colors"
      >
        <ChevronRight className="w-3.5 h-3.5" />
      </button>

      {open && (
        <div
          role="listbox"
          aria-label="Select programming language"
          className="absolute left-0 top-full mt-2 w-60 max-h-72 overflow-y-auto rounded-2xl bg-white dark:bg-zinc-900 border border-zinc-200 dark:border-zinc-700 shadow-xl py-1.5 z-40"
        >
          {PROGRAMMING_LANGUAGES.map((opt) => {
            const selected = opt.id === value;
            return (
              <button
                key={opt.id}
                type="button"
                role="option"
                aria-selected={selected}
                onClick={() => {
                  onChange(opt.id);
                  setOpen(false);
                }}
                className={`w-full px-3.5 py-2 text-left text-xs flex items-center justify-between transition-colors ${
                  selected
                    ? 'bg-blue-50 dark:bg-blue-950/50 text-blue-700 dark:text-blue-300 font-semibold'
                    : 'text-zinc-700 dark:text-zinc-200 hover:bg-zinc-50 dark:hover:bg-zinc-800/70'
                }`}
              >
                <div className="flex flex-col">
                  <span>{opt.label}</span>
                  <span className="text-[10px] font-mono text-zinc-400">{opt.fileName}</span>
                </div>
                {selected && <Check className="w-3.5 h-3.5 text-blue-600 dark:text-blue-400" />}
              </button>
            );
          })}
        </div>
      )}
    </div>
  );
};
