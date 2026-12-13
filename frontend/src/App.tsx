import React, { useState, useEffect, Suspense, lazy } from 'react';
import { ThemeProvider } from './context/ThemeContext';
import { UserProvider } from './context/UserContext';
import { VisualizerProvider } from './context/VisualizerContext';
import { Navbar, ActiveTab } from './components/common/Navbar';
import { Footer } from './components/common/Footer';
import { LiveAnnouncer } from './components/common/LiveAnnouncer';
import { AuthModal } from './components/common/AuthModal';
import { DashboardView } from './components/dashboard/DashboardView';
import { codeDraftService } from './services/codeDraftService';

const AlgorithmVisualizer = lazy(() =>
  import('./components/visualizer/AlgorithmVisualizer').then((m) => ({
    default: m.AlgorithmVisualizer,
  }))
);
const LearnCatalogView = lazy(() =>
  import('./components/learn/LearnCatalogView').then((m) => ({
    default: m.LearnCatalogView,
  }))
);
const PracticeArenaView = lazy(() =>
  import('./components/practice/PracticeArenaView').then((m) => ({
    default: m.PracticeArenaView,
  }))
);
const CompanyPrepView = lazy(() =>
  import('./components/companies/CompanyPrepView').then((m) => ({
    default: m.CompanyPrepView,
  }))
);
const AiTutorChatView = lazy(() =>
  import('./components/ai-tutor/AiTutorChatView').then((m) => ({
    default: m.AiTutorChatView,
  }))
);
const ProgressProfileView = lazy(() =>
  import('./components/profile/ProgressProfileView').then((m) => ({
    default: m.ProgressProfileView,
  }))
);

const ACTIVE_TAB_KEY = 'algoplay_active_tab';
const PRACTICE_TOPIC_KEY = 'algoplay_practice_topic_id';
const VALID_TABS: ActiveTab[] = ['dashboard', 'learn', 'visualizer', 'practice', 'companies', 'ai-tutor', 'progress', 'profile'];

const ViewLoadingFallback: React.FC = () => (
  <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12" role="status" aria-live="polite">
    <div className="rounded-3xl bg-white dark:bg-zinc-900 border border-zinc-200/80 dark:border-zinc-800 p-8 shadow-apple-sm animate-pulse space-y-4">
      <div className="h-4 w-36 rounded-lg bg-zinc-200 dark:bg-zinc-800" />
      <div className="h-7 w-72 rounded-xl bg-zinc-200 dark:bg-zinc-800" />
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 pt-4">
        <div className="h-32 rounded-2xl bg-zinc-100 dark:bg-zinc-800/70" />
        <div className="h-32 rounded-2xl bg-zinc-100 dark:bg-zinc-800/70" />
        <div className="h-32 rounded-2xl bg-zinc-100 dark:bg-zinc-800/70" />
      </div>
    </div>
  </div>
);

export const AppContent: React.FC = () => {
  const [activeTab, setActiveTab] = useState<ActiveTab>(() => {
    const saved = codeDraftService.getStoredState<string>(ACTIVE_TAB_KEY, 'dashboard');
    return VALID_TABS.includes(saved as ActiveTab) ? (saved as ActiveTab) : 'dashboard';
  });
  const [practiceTopicId, setPracticeTopicId] = useState<string>(() =>
    codeDraftService.getStoredState<string>(PRACTICE_TOPIC_KEY, 'arrays')
  );

  useEffect(() => {
    codeDraftService.setStoredState(ACTIVE_TAB_KEY, activeTab);
  }, [activeTab]);

  useEffect(() => {
    codeDraftService.setStoredState(PRACTICE_TOPIC_KEY, practiceTopicId);
  }, [practiceTopicId]);

  return (
    <div className="min-h-screen flex flex-col bg-apple-bg dark:bg-apple-darkBg text-zinc-900 dark:text-zinc-100 transition-colors">
      <LiveAnnouncer />
      <Navbar activeTab={activeTab} onTabChange={setActiveTab} />

      <main className="flex-1 w-full" id="main-content">
        <Suspense fallback={<ViewLoadingFallback />}>
          {activeTab === 'dashboard' && <DashboardView onNavigate={setActiveTab} />}
          {activeTab === 'visualizer' && <AlgorithmVisualizer />}
          {activeTab === 'learn' && (
            <LearnCatalogView
              onNavigate={setActiveTab}
              onOpenPractice={(topicId) => {
                setPracticeTopicId(topicId);
                setActiveTab('practice');
              }}
            />
          )}
          {activeTab === 'practice' && <PracticeArenaView initialTopicId={practiceTopicId} />}
          {activeTab === 'companies' && <CompanyPrepView />}
          {activeTab === 'ai-tutor' && <AiTutorChatView />}
          {(activeTab === 'progress' || activeTab === 'profile') && <ProgressProfileView />}
        </Suspense>
      </main>

      <Footer />
      <AuthModal />
    </div>
  );
};

export const App: React.FC = () => {
  return (
    <ThemeProvider>
      <UserProvider>
        <VisualizerProvider>
          <AppContent />
        </VisualizerProvider>
      </UserProvider>
    </ThemeProvider>
  );
};

export default App;
