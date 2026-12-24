import React from 'react';

export default function Hero({ onNavigate, onOpenAuth }) {
  return (
    <section className="relative overflow-hidden pt-8 pb-16 lg:pt-14 lg:pb-24">
      <div className="max-w-[1440px] mx-auto px-6 sm:px-12 lg:px-20">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-8 items-center">
          {/* Left Column: Headlines & CTA */}
          <div className="lg:col-span-7 z-10">
            <p className="text-[11px] font-medium tracking-[0.16em] uppercase text-[#586f65] mb-5">
              Quantum Port-to-Market Optimizer
            </p>

            <h1 className="font-['Space_Grotesk'] text-[52px] sm:text-[68px] lg:text-[76px] font-normal leading-[1.08] text-[#133f36] tracking-[-0.03em] mb-7">
              Think beyond<br />the classical.
            </h1>

            <p className="text-[18px] sm:text-[20px] font-normal text-[#586f65] leading-[1.5] max-w-[580px] mb-10">
              Explore Google OR-Tools classical routing, discover Qiskit QAOA quantum optimization, and benchmark both worlds together on real port-to-market logistics.
            </p>

            <div className="flex flex-wrap items-center gap-4 mb-16">
              <button
                onClick={() => onNavigate('optimizer')}
                className="bg-[#133f36] hover:bg-[#0c2822] text-white px-7 h-[52px] rounded-lg text-[15px] font-medium flex items-center justify-center transition-all shadow-sm hover:shadow cursor-pointer"
              >
                <span>Launch Live Optimizer</span>
                <span className="ml-2 font-mono">↗</span>
              </button>

              <button
                onClick={() => {
                  const element = document.getElementById('three-approaches');
                  if (element) {
                    element.scrollIntoView({ behavior: 'smooth' });
                  } else {
                    onNavigate('existing');
                  }
                }}
                className="bg-transparent hover:bg-[#e7efdf]/40 border border-[#133f36]/30 text-[#133f36] px-7 h-[52px] rounded-lg text-[15px] font-medium transition-all cursor-pointer"
              >
                Explore the approaches
              </button>

              <button
                onClick={() => onOpenAuth('signup')}
                className="text-[14px] font-medium text-[#133f36] hover:underline px-2 cursor-pointer"
              >
                Create account
              </button>
            </div>

            {/* Bottom Tagline & Divider */}
            <div>
              <p className="text-[11px] font-medium tracking-[0.14em] uppercase text-[#586f65] mb-4">
                Classical foundations. Quantum possibilities.
              </p>
              <div className="w-full max-w-[550px] h-px bg-[#cfdbcd] mb-5" />
              <div className="flex items-center space-x-12 text-[#133f36]">
                <span className="font-['Space_Grotesk'] text-[15px] font-medium tracking-wider text-[#586f65]">
                  01 — 03
                </span>
                <span className="text-[15px] font-normal text-[#133f36]">
                  One space. Three ways to think.
                </span>
              </div>
            </div>
          </div>

          {/* Right Column: Sphere & Quantum Tag */}
          <div className="lg:col-span-5 relative flex flex-col items-center justify-center">
            <div className="relative w-full max-w-[560px] aspect-square flex items-center justify-center">
              <img
                src="/computational_sphere.png"
                alt="Quantum Computational Sphere"
                className="w-full h-full object-contain pointer-events-none select-none drop-shadow-sm animate-pulse"
                style={{ animationDuration: '8s' }}
              />

              <div className="absolute bottom-6 right-2 sm:right-6 bg-[#133f36] text-white px-5 py-4 rounded-xl shadow-xl border border-white/10 backdrop-blur-sm">
                <p className="text-[9px] font-semibold tracking-[0.2em] text-[#c3edb0] uppercase mb-1">
                  In Superposition
                </p>
                <p className="font-mono text-[17px] font-normal tracking-wide text-white">
                  |ψ⟩ = α|0⟩ + β|1⟩
                </p>
              </div>
            </div>

            <div className="w-full text-right pr-6 mt-3">
              <span className="text-[11px] font-medium tracking-[0.16em] uppercase text-[#586f65]">
                Computing, Reimagined
              </span>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
