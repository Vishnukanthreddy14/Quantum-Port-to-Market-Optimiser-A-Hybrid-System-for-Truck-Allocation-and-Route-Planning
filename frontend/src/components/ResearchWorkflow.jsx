import React from 'react';

export default function ResearchWorkflow({ onNavigate }) {
  const steps = [
    {
      num: '01 / UNDERSTAND',
      title: 'Establish the baseline',
      desc1: 'Begin with the existing approach',
      desc2: 'and the problem it addresses.',
      linkKey: 'existing',
    },
    {
      num: '02 / EXPLORE',
      title: 'Challenge the conventional',
      desc1: 'Discover the proposed quantum',
      desc2: 'system and its core principles.',
      linkKey: 'quantum',
    },
    {
      num: '03 / CONNECT',
      title: 'Bring the methods together',
      desc1: 'Explore a hybrid approach that',
      desc2: 'connects classical and quantum.',
      linkKey: 'hybrid',
    },
  ];

  return (
    <section className="bg-[#133f36] text-[#f6f9f4] py-20 lg:py-28 relative overflow-hidden">
      <div className="max-w-[1440px] mx-auto px-6 sm:px-12 lg:px-20">
        
        {/* Section Heading */}
        <div className="mb-14">
          <p className="text-[11px] font-medium tracking-[0.16em] uppercase text-[#c3edb0] mb-3">
            From Curiosity to Clarity
          </p>
          <h2 className="font-['Space_Grotesk'] text-[38px] sm:text-[46px] font-normal leading-tight tracking-[-0.02em]">
            Follow the evolution.
          </h2>
        </div>

        {/* Steps Grid */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-10 lg:gap-14">
          {steps.map((step) => (
            <div 
              key={step.num}
              onClick={() => onNavigate(step.linkKey)}
              className="group cursor-pointer select-none"
            >
              {/* Divider rule */}
              <div className="w-full h-px bg-[#4a7060] mb-6 transition-colors group-hover:bg-[#c3edb0]" />
              
              <p className="text-[11px] font-medium tracking-[0.14em] uppercase text-[#c3edb0] mb-3">
                {step.num}
              </p>

              <h3 className="font-['Space_Grotesk'] text-[23px] sm:text-[25px] font-normal text-white leading-tight mb-4 group-hover:text-[#c3edb0] transition-colors">
                {step.title}
              </h3>

              <div className="text-[15px] font-normal text-[#c8d8c8] leading-[1.5]">
                <p>{step.desc1}</p>
                <p>{step.desc2}</p>
              </div>
            </div>
          ))}
        </div>

      </div>
    </section>
  );
}
