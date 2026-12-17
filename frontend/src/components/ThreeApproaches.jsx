import React from 'react';

export default function ThreeApproaches({ onNavigate }) {
  const cards = [
    {
      step: '01',
      badge: 'EXISTING APPROACH',
      title: 'Classical computing',
      desc: 'Start with the established system. Understand its methodology, strengths and limitations.',
      cta: 'Explore existing approach',
      bg: 'bg-[#eef3e9]',
      linkKey: 'existing',
      featured: false,
    },
    {
      step: '02',
      badge: 'PROPOSED SYSTEM',
      title: 'Quantum computing',
      desc: 'Explore the proposed quantum approach and the ideas behind a different computing model.',
      cta: 'Explore quantum system',
      bg: 'bg-[#d8edc9]',
      linkKey: 'quantum',
      featured: true,
    },
    {
      step: '03',
      badge: 'THE BEST OF BOTH',
      title: 'Hybrid computing',
      desc: 'See how classical and quantum methods can work together within a shared workflow.',
      cta: 'Explore hybrid system',
      bg: 'bg-[#eef3e9]',
      linkKey: 'hybrid',
      featured: false,
    },
  ];

  return (
    <section id="three-approaches" className="py-20 lg:py-28">
      <div className="max-w-[1440px] mx-auto px-6 sm:px-12 lg:px-20">
        
        {/* Header */}
        <div className="mb-12">
          <p className="text-[11px] font-medium tracking-[0.16em] uppercase text-[#586f65] mb-3">
            The Computing Landscape
          </p>
          <h2 className="font-['Space_Grotesk'] text-[36px] sm:text-[44px] font-normal text-[#133f36] tracking-[-0.02em]">
            Three approaches. One bigger picture.
          </h2>
        </div>

        {/* 3 Cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 lg:gap-8">
          {cards.map((card) => (
            <div
              key={card.step}
              className={`${card.bg} rounded-[14px] p-7 sm:p-8 flex flex-col justify-between h-[340px] transition-all duration-300 hover:shadow-md hover:-translate-y-1 relative border border-transparent hover:border-[#bdcfb7]`}
            >
              <div>
                <span className="text-[13px] font-normal text-[#586f65] block mb-6">
                  {card.step}
                </span>
                
                <span className="text-[10px] font-semibold tracking-[0.14em] uppercase text-[#586f65] block mb-2">
                  {card.badge}
                </span>

                <h3 className="font-['Space_Grotesk'] text-[28px] sm:text-[30px] font-normal text-[#133f36] leading-tight mb-4">
                  {card.title}
                </h3>

                <p className="text-[15px] font-normal text-[#586f65] leading-[1.45] line-clamp-3">
                  {card.desc}
                </p>
              </div>

              <div>
                <div className="w-full h-px bg-[#bdcfb7] mb-5" />
                <button
                  onClick={() => onNavigate(card.linkKey)}
                  className="w-full text-left font-['Inter'] text-[14px] font-medium text-[#133f36] hover:text-[#0c2822] flex items-center justify-between group"
                >
                  <span>{card.cta}</span>
                  <span className="font-mono text-base transition-transform group-hover:translate-x-0.5 group-hover:-translate-y-0.5">
                    ↗
                  </span>
                </button>
              </div>
            </div>
          ))}
        </div>

      </div>
    </section>
  );
}
