'use client';

import { useState, FormEvent } from 'react';

interface AuthFormProps {
  mode: 'signup' | 'signin';
  onSubmit: (email: string, password: string) => Promise<void>;
  error?: string;
  isLoading?: boolean;
}

export default function AuthForm({ mode, onSubmit, error, isLoading }: AuthFormProps) {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [validationError, setValidationError] = useState('');

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    setValidationError('');

    // Validate email
    if (!email || !email.includes('@')) {
      setValidationError('Please enter a valid email address');
      return;
    }

    // Validate password
    if (!password || password.length < 8) {
      setValidationError('Password must be at least 8 characters');
      return;
    }

    await onSubmit(email, password);
  };

  return (
    <div className="w-full max-w-md mx-auto p-6">
      <div className="card-shine rounded-lg shadow-blue-glow-lg p-8 backdrop-blur-sm">
        <h2 className="text-2xl font-bold mb-6 text-center text-blue-glow">
          {mode === 'signup' ? 'Create Account' : 'Sign In'}
        </h2>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label htmlFor="email" className="block text-sm font-medium text-blue-shine mb-1">
              Email
            </label>
            <input
              id="email"
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="w-full px-3 py-2 bg-black-card border border-blue-shine/30 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-shine focus:border-transparent text-white placeholder-gray-500"
              placeholder="you@example.com"
              disabled={isLoading}
              required
            />
          </div>

          <div>
            <label htmlFor="password" className="block text-sm font-medium text-blue-shine mb-1">
              Password
            </label>
            <input
              id="password"
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="w-full px-3 py-2 bg-black-card border border-blue-shine/30 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-shine focus:border-transparent text-white placeholder-gray-500"
              placeholder="••••••••"
              disabled={isLoading}
              required
              minLength={8}
            />
          </div>

          {(validationError || error) && (
            <div className="text-red-400 text-sm">
              {validationError || error}
            </div>
          )}

          <button
            type="submit"
            disabled={isLoading}
            className="w-full btn-primary text-white py-2 px-4 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-shine focus:ring-offset-2 focus:ring-offset-black-bg disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {isLoading ? 'Loading...' : mode === 'signup' ? 'Sign Up' : 'Sign In'}
          </button>
        </form>

        <div className="mt-4 text-center text-sm text-gray-400">
          {mode === 'signup' ? (
            <>
              Already have an account?{' '}
              <a href="/signin" className="text-blue-shine hover:text-blue-glow transition-colors">
                Sign in
              </a>
            </>
          ) : (
            <>
              Don't have an account?{' '}
              <a href="/signup" className="text-blue-shine hover:text-blue-glow transition-colors">
                Sign up
              </a>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
