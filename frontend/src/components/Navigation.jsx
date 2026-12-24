import React from 'react';

export default function Navigation({ currentTab, onNavigate, user, onOpenAuth, onLogout }) {
  return (
    <header className="w-full bg-[#f6f9f4] border-b border-[#cfdbcd] relative z-20">
      <div className="max-w-[1440px] mx-auto px-6 sm:px-12 lg:px-20 h-24 flex items-center justify-between">
        {/* Brand */}
        <div
          onClick={() => onNavigate('home')}
          className="flex items-start cursor-pointer select-none group"
        >
          <span className="font-['Space_Grotesk'] font-medium text-[29px] leading-tight text-[#133f36] tracking-tight">
            qubitlab
          </span>
          <span className="text-[13px] text-[#133f36] ml-0.5 mt-0.5 font-normal">
            ®
          </span>
        </div>

        {/* Navigation links */}
        <nav className="hidden md:flex items-center space-x-8 lg:space-x-10">
          <button
            onClick={() => onNavigate('existing')}
            className={`text-[14px] font-normal transition-colors py-2 relative cursor-pointer ${
              currentTab === 'existing'
                ? 'text-[#133f36] font-semibold after:content-[""] after:absolute after:bottom-0 after:left-0 after:w-full after:h-[2px] after:bg-[#133f36]'
                : 'text-[#133f36]/80 hover:text-[#133f36]'
            }`}
          >
            Existing approach
          </button>
          <button
            onClick={() => onNavigate('quantum')}
            className={`text-[14px] font-normal transition-colors py-2 relative cursor-pointer ${
              currentTab === 'quantum'
                ? 'text-[#133f36] font-semibold after:content-[""] after:absolute after:bottom-0 after:left-0 after:w-full after:h-[2px] after:bg-[#133f36]'
                : 'text-[#133f36]/80 hover:text-[#133f36]'
            }`}
          >
            Proposed quantum
          </button>
          <button
            onClick={() => onNavigate('hybrid')}
            className={`text-[14px] font-normal transition-colors py-2 relative cursor-pointer ${
              currentTab === 'hybrid'
                ? 'text-[#133f36] font-semibold after:content-[""] after:absolute after:bottom-0 after:left-0 after:w-full after:h-[2px] after:bg-[#133f36]'
                : 'text-[#133f36]/80 hover:text-[#133f36]'
            }`}
          >
            Hybrid system
          </button>
          <button
            onClick={() => onNavigate('optimizer')}
            className={`text-[14px] font-medium transition-colors py-2 relative cursor-pointer ${
              currentTab === 'optimizer'
                ? 'text-[#133f36] font-semibold after:content-[""] after:absolute after:bottom-0 after:left-0 after:w-full after:h-[2px] after:bg-[#133f36]'
                : 'text-[#133f36] hover:opacity-80'
            }`}
          >
            Live Optimizer
          </button>
        </nav>

        {/* CTA buttons */}
        <div className="flex items-center space-x-5 lg:space-x-6">
          {user ? (
            <>
              <span className="hidden sm:inline text-[13px] text-[#586f65]">
                Hi, <strong className="text-[#133f36]">{user.name}</strong>
              </span>
              <button
                onClick={onLogout}
                className="text-[14px] font-medium text-[#133f36] hover:opacity-80 transition-opacity cursor-pointer"
              >
                Log out
              </button>
              <button
                onClick={() => onNavigate('optimizer')}
                className="bg-[#133f36] hover:bg-[#0c2822] text-white px-5 h-[48px] rounded-lg text-[14px] font-medium flex items-center justify-center transition-all shadow-sm cursor-pointer"
              >
                <span>Open Workbench</span>
                <span className="ml-2 font-mono">↗</span>
              </button>
            </>
          ) : (
            <>
              <button
                onClick={() => onOpenAuth('login')}
                className="text-[14px] font-medium text-[#133f36] hover:opacity-80 transition-opacity cursor-pointer"
              >
                Log in
              </button>
              <button
                onClick={() => onOpenAuth('signup')}
                className="bg-[#133f36] hover:bg-[#0c2822] text-white px-5 h-[52px] rounded-lg text-[15px] font-medium flex items-center justify-center transition-all shadow-sm hover:shadow cursor-pointer"
              >
                <span>Sign up</span>
                <span className="ml-2 font-mono">↗</span>
              </button>
            </>
          )}
        </div>
      </div>
    </header>
  );
}
