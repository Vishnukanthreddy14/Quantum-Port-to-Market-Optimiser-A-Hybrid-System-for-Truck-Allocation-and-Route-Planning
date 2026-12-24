import React from 'react';

export default function Footer({ onNavigate }) {
  return (
    <footer className="pt-16 pb-20 border-t border-[#cfdbcd] bg-[#f6f9f4]">
      <div className="max-w-[1440px] mx-auto px-6 sm:px-12 lg:px-20">
        <div className="flex flex-col md:flex-row md:items-start justify-between gap-10">
          
          {/* Logo & Tagline */}
          <div>
            <div 
              onClick={() => onNavigate('home')}
              className="font-['Space_Grotesk'] text-[28px] font-medium text-[#133f36] cursor-pointer inline-block"
            >
              qubitlab
            </div>
            <p className="text-[14px] text-[#586f65] mt-2">
              Explore what comes next.
            </p>
          </div>

          {/* Links & Subtitle */}
          <div className="flex flex-col items-start md:items-end gap-5">
            <div className="flex flex-wrap items-center gap-6 sm:gap-10 text-[13px] text-[#133f36]">
              <button 
                onClick={() => onNavigate('existing')}
                className="hover:underline text-[#133f36]"
              >
                Existing approach
              </button>
              <button 
                onClick={() => onNavigate('quantum')}
                className="hover:underline text-[#133f36]"
              >
                Proposed quantum
              </button>
              <button 
                onClick={() => onNavigate('hybrid')}
                className="hover:underline text-[#133f36]"
              >
                Hybrid system
              </button>
            </div>

            <p className="text-[12px] text-[#586f65]">
              A space for classical, quantum and hybrid computing.
            </p>
          </div>

        </div>
      </div>
    </footer>
  );
}
