import React from 'react';

export default function ApproachStrip({ onNavigate }) {
  const items = [
    {
      num: '01 / EXISTING',
      title: 'Understand the foundation',
      key: 'existing',
    },
    {
      num: '02 / QUANTUM',
      title: 'Explore a different paradigm',
      key: 'quantum',
    },
    {
      num: '03 / HYBRID',
      title: 'Connect the two worlds',
      key: 'hybrid',
    },
  ];

  return (
    <section className="w-full bg-[#e7efdf] py-8 border-y border-[#cfdbcd]/60">
      <div className="max-w-[1440px] mx-auto px-6 sm:px-12 lg:px-20">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 md:gap-12">
          {items.map((item) => (
            <div 
              key={item.num}
              onClick={() => onNavigate(item.key)}
              className="cursor-pointer group select-none transition-transform hover:-translate-y-0.5"
            >
              <p className="text-[11px] font-medium tracking-[0.14em] uppercase text-[#586f65] mb-2">
                {item.num}
              </p>
              <h3 className="font-['Space_Grotesk'] text-[21px] font-normal text-[#133f36] leading-tight group-hover:text-[#0c2822] flex items-center justify-between">
                <span>{item.title}</span>
                <span className="opacity-0 group-hover:opacity-100 transition-opacity text-sm ml-2 font-mono">→</span>
              </h3>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
