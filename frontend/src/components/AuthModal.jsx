import React, { useState } from 'react';
import { X, ArrowUpRight, Lock, Mail, User } from 'lucide-react';

export default function AuthModal({ mode, onClose, onAuthSuccess, onSwitchMode }) {
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const isSignup = mode === 'signup';

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    try {
      const endpoint = isSignup ? '/api/auth/signup' : '/api/auth/login';
      const body = isSignup ? { name, email, password } : { email, password };
      const res = await fetch(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
      });
      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.detail || 'Authentication failed');
      }
      localStorage.setItem('qubitlab_user', JSON.stringify(data.user));
      localStorage.setItem('qubitlab_token', data.token);
      onAuthSuccess(data.user);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-[#0c2822]/50 backdrop-blur-sm p-4">
      <div className="bg-[#f6f9f4] border border-[#cfdbcd] rounded-2xl w-full max-w-md p-8 shadow-2xl relative">
        <button
          onClick={onClose}
          className="absolute top-5 right-5 text-[#586f65] hover:text-[#133f36] p-1 rounded-lg transition-colors"
          aria-label="Close modal"
        >
          <X className="w-5 h-5" />
        </button>

        <span className="inline-block bg-[#d8edc9] text-[#133f36] text-[10px] font-semibold tracking-[0.16em] uppercase px-3 py-1 rounded-full mb-4">
          QubitLab Workspace
        </span>

        <h2 className="font-['Space_Grotesk'] text-[28px] font-normal text-[#133f36] tracking-tight mb-1">
          {isSignup ? 'Create your account' : 'Log in to QubitLab'}
        </h2>
        <p className="text-[14px] text-[#586f65] mb-6">
          {isSignup
            ? 'Access the Hybrid Quantum–Classical Port-to-Market Optimizer.'
            : 'Continue optimizing truck allocations and QAOA circuits.'}
        </p>

        {error && (
          <div className="mb-4 p-3 rounded-lg bg-red-50 border border-red-200 text-red-700 text-[13px]">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4">
          {isSignup && (
            <div>
              <label className="block text-[12px] font-medium text-[#133f36] mb-1.5">
                Full Name
              </label>
              <div className="relative">
                <User className="w-4 h-4 text-[#586f65] absolute left-3.5 top-3.5" />
                <input
                  type="text"
                  required
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  placeholder="Vishnu Kanth"
                  className="w-full pl-10 pr-4 py-2.5 bg-white border border-[#cfdbcd] rounded-lg text-[14px] text-[#133f36] focus:outline-none focus:border-[#133f36]"
                />
              </div>
            </div>
          )}

          <div>
            <label className="block text-[12px] font-medium text-[#133f36] mb-1.5">
              Email Address
            </label>
            <div className="relative">
              <Mail className="w-4 h-4 text-[#586f65] absolute left-3.5 top-3.5" />
              <input
                type="email"
                required
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="operator@portlogistics.com"
                className="w-full pl-10 pr-4 py-2.5 bg-white border border-[#cfdbcd] rounded-lg text-[14px] text-[#133f36] focus:outline-none focus:border-[#133f36]"
              />
            </div>
          </div>

          <div>
            <label className="block text-[12px] font-medium text-[#133f36] mb-1.5">
              Password
            </label>
            <div className="relative">
              <Lock className="w-4 h-4 text-[#586f65] absolute left-3.5 top-3.5" />
              <input
                type="password"
                required
                minLength={4}
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="••••••••"
                className="w-full pl-10 pr-4 py-2.5 bg-white border border-[#cfdbcd] rounded-lg text-[14px] text-[#133f36] focus:outline-none focus:border-[#133f36]"
              />
            </div>
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full bg-[#133f36] hover:bg-[#0c2822] disabled:opacity-60 text-white h-[48px] rounded-lg text-[15px] font-medium flex items-center justify-center gap-2 transition-all"
          >
            <span>{loading ? 'Please wait...' : isSignup ? 'Sign up & Launch' : 'Log in & Launch'}</span>
            <ArrowUpRight className="w-4 h-4" />
          </button>
        </form>

        <div className="mt-5 pt-4 border-t border-[#cfdbcd] text-center text-[13px] text-[#586f65]">
          {isSignup ? 'Already have an account?' : "Don't have an account?"}{' '}
          <button
            type="button"
            onClick={() => onSwitchMode(isSignup ? 'login' : 'signup')}
            className="text-[#133f36] font-semibold hover:underline"
          >
            {isSignup ? 'Log in' : 'Sign up'}
          </button>
        </div>
      </div>
    </div>
  );
}
