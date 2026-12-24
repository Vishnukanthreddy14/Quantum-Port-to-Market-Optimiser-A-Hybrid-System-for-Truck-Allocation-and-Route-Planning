import React from 'react';

export default function AtAGlance({ onNavigate }) {
  const rows = [
    {
      label: 'Computing model',
      existing: 'Classical',
      quantum: 'Quantum',
      hybrid: 'Classical + quantum',
    },
    {
      label: 'Basic unit',
      existing: 'Bit',
      quantum: 'Qubit',
      hybrid: 'Bits + qubits',
    },
    {
      label: 'Explore next',
      existing: 'Current methodology',
      quantum: 'Proposed methodology',
      hybrid: 'Combined workflow',
      isAction: true,
    },
  ];

  return (
    <section className="py-20 lg:py-28">
      <div className="max-w-[1440px] mx-auto px-6 sm:px-12 lg:px-20">
        
        {/* Header */}
        <div className="mb-14">
          <p className="text-[11px] font-medium tracking-[0.16em] uppercase text-[#586f65] mb-3">
            At a Glance
          </p>
          <h2 className="font-['Space_Grotesk'] text-[34px] sm:text-[42px] font-normal text-[#133f36] tracking-[-0.02em]">
            Different methods. Shared curiosity.
          </h2>
        </div>

        {/* Comparison Table */}
        <div className="overflow-x-auto">
          <table className="w-full text-left min-w-[700px] border-collapse">
            <thead>
              <tr className="border-b border-[#cfdbcd]">
                <th className="py-5 font-['Inter'] text-[14px] font-medium text-[#133f36] w-1/4">
                  A starting point
                </th>
                <th className="py-5 font-['Inter'] text-[14px] font-medium text-[#133f36] w-1/4">
                  Existing approach
                </th>
                <th className="py-5 font-['Inter'] text-[14px] font-medium text-[#133f36] w-1/4">
                  Proposed quantum
                </th>
                <th className="py-5 font-['Inter'] text-[14px] font-medium text-[#133f36] w-1/4">
                  Hybrid system
                </th>
              </tr>
            </thead>
            <tbody>
              {rows.map((row, idx) => (
                <tr key={idx} className="border-b border-[#cfdbcd]">
                  <td className="py-5 text-[15px] font-normal text-[#133f36]">
                    {row.label}
                  </td>
                  <td className="py-5 text-[15px] font-normal text-[#586f65]">
                    {row.isAction ? (
                      <button 
                        onClick={() => onNavigate('existing')}
                        className="hover:text-[#133f36] underline decoration-dotted text-left"
                      >
                        {row.existing}
                      </button>
                    ) : (
                      row.existing
                    )}
                  </td>
                  <td className="py-5 text-[15px] font-normal text-[#586f65]">
                    {row.isAction ? (
                      <button 
                        onClick={() => onNavigate('quantum')}
                        className="hover:text-[#133f36] underline decoration-dotted text-left"
                      >
                        {row.quantum}
                      </button>
                    ) : (
                      row.quantum
                    )}
                  </td>
                  <td className="py-5 text-[15px] font-normal text-[#586f65]">
                    {row.isAction ? (
                      <button 
                        onClick={() => onNavigate('hybrid')}
                        className="hover:text-[#133f36] underline decoration-dotted text-left"
                      >
                        {row.hybrid}
                      </button>
                    ) : (
                      row.hybrid
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

      </div>
    </section>
  );
}
