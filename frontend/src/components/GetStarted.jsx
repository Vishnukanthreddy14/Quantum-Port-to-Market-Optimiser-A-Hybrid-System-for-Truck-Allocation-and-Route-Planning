import React from 'react';

export default function GetStarted({ onNavigate, onOpenAuth }) {
  return (
    <section className="py-12 lg:py-16">
      <div className="max-w-[1440px] mx-auto px-6 sm:px-12 lg:px-20">
        <div className="bg-[#d8edc9] rounded-[20px] p-8 sm:p-12 lg:p-16 flex flex-col lg:flex-row lg:items-center lg:justify-between gap-8 relative overflow-hidden">
          <div className="max-w-[650px]">
            <p className="text-[11px] font-medium tracking-[0.16em] uppercase text-[#586f65] mb-4">
              Your next step
            </p>
            <h2 className="font-['Space_Grotesk'] text-[36px] sm:text-[46px] font-normal leading-[1.12] text-[#133f36] tracking-[-0.02em]">
              A different way to think<br />starts here.
            </h2>
          </div>

          <div className="flex flex-col items-start lg:items-end gap-3">
            <button
              onClick={() => onNavigate('optimizer')}
              className="bg-[#133f36] hover:bg-[#0c2822] text-white px-8 h-[54px] rounded-lg text-[15px] font-medium flex items-center justify-center transition-all shadow-sm hover:shadow cursor-pointer"
            >
              <span>Launch Hybrid Optimizer</span>
              <span className="ml-2 font-mono text-base">↗</span>
            </button>

            <button
              onClick={() => onOpenAuth('login')}
              className="text-[13px] font-normal text-[#133f36] hover:underline transition-all mt-1 cursor-pointer"
            >
              Already have an account? Log in
            </button>
          </div>
        </div>
      </div>
    </section>
  );
}
