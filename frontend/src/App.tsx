import React, { useState, useEffect } from 'react';
import { ThemeProvider } from './context/ThemeContext';
import { UserProvider } from './context/UserContext';
import { VisualizerProvider } from './context/VisualizerContext';
import { Navbar, ActiveTab } from './components/common/Navbar';
import { Footer } from './components/common/Footer';
import { LiveAnnouncer } from './components/common/LiveAnnouncer';
import { AuthModal } from './components/common/AuthModal';
import { DashboardView } from './components/dashboard/DashboardView';
import { AlgorithmVisualizer } from './components/visualizer/AlgorithmVisualizer';
import { LearnCatalogView } from './components/learn/LearnCatalogView';
import { PracticeArenaView } from './components/practice/PracticeArenaView';
import { CompanyPrepView } from './components/companies/CompanyPrepView';
import { AiTutorChatView } from './components/ai-tutor/AiTutorChatView';
import { ProgressProfileView } from './components/profile/ProgressProfileView';
import { codeDraftService } from './services/codeDraftService';

const ACTIVE_TAB_KEY = 'algoplay_active_tab';
const PRACTICE_TOPIC_KEY = 'algoplay_practice_topic_id';
const VALID_TABS: ActiveTab[] = ['dashboard', 'learn', 'visualizer', 'practice', 'companies', 'ai-tutor', 'progress', 'profile'];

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
