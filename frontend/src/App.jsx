import React, { useState, useEffect } from 'react';
import Navigation from './components/Navigation';
import Hero from './components/Hero';
import ApproachStrip from './components/ApproachStrip';
import ThreeApproaches from './components/ThreeApproaches';
import ResearchWorkflow from './components/ResearchWorkflow';
import AtAGlance from './components/AtAGlance';
import GetStarted from './components/GetStarted';
import Footer from './components/Footer';
import DetailPage from './components/DetailPage';
import OptimizerDashboard from './components/OptimizerDashboard';
import AuthModal from './components/AuthModal';

export default function App() {
  const [currentPage, setCurrentPage] = useState('home');
  const [authModalMode, setAuthModalMode] = useState(null); // 'login' | 'signup' | null
  const [user, setUser] = useState(() => {
    try {
      const saved = localStorage.getItem('qubitlab_user');
      return saved ? JSON.parse(saved) : null;
    } catch {
      return null;
    }
  });

  useEffect(() => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }, [currentPage]);

  const handleAuthSuccess = (loggedInUser) => {
    setUser(loggedInUser);
    setAuthModalMode(null);
    setCurrentPage('optimizer');
  };

  const handleLogout = () => {
    localStorage.removeItem('qubitlab_user');
    localStorage.removeItem('qubitlab_token');
    setUser(null);
    setCurrentPage('home');
  };

  return (
    <div className="min-h-screen flex flex-col bg-[#f6f9f4] text-[#133f36]">
      <Navigation
        currentTab={currentPage}
        onNavigate={setCurrentPage}
        user={user}
        onOpenAuth={setAuthModalMode}
        onLogout={handleLogout}
      />

      <main className="flex-1">
        {currentPage === 'home' ? (
          <>
            <Hero onNavigate={setCurrentPage} onOpenAuth={setAuthModalMode} />
            <ApproachStrip onNavigate={setCurrentPage} />
            <ThreeApproaches onNavigate={setCurrentPage} />
            <ResearchWorkflow onNavigate={setCurrentPage} />
            <AtAGlance onNavigate={setCurrentPage} />
            <GetStarted onNavigate={setCurrentPage} onOpenAuth={setAuthModalMode} />
          </>
        ) : currentPage === 'optimizer' ? (
          <OptimizerDashboard user={user} />
        ) : (
          <DetailPage type={currentPage} onNavigate={setCurrentPage} />
        )}
      </main>

      <Footer onNavigate={setCurrentPage} />

      {authModalMode && (
        <AuthModal
          mode={authModalMode}
          onClose={() => setAuthModalMode(null)}
          onAuthSuccess={handleAuthSuccess}
          onSwitchMode={(m) => setAuthModalMode(m)}
        />
      )}
    </div>
  );
}
