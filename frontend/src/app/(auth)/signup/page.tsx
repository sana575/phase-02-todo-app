'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import AuthForm from '@/components/AuthForm';
import { signup } from '@/lib/api';
import { useAuth } from '@/contexts/AuthContext';

export default function SignupPage() {
  const router = useRouter();
  const { refreshAuth } = useAuth();
  const [error, setError] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const handleSignup = async (email: string, password: string) => {
    setError('');
    setIsLoading(true);

    try {
      await signup({ email, password });
      // Refresh auth state
      refreshAuth();
      // Redirect to todos page after successful signup
      router.push('/todos');
    } catch (err: any) {
      setError(err.message || 'Failed to create account');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
      <AuthForm
        mode="signup"
        onSubmit={handleSignup}
        error={error}
        isLoading={isLoading}
      />
    </div>
  );
}
