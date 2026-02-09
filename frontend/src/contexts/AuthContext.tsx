'use client';

import { createContext, useContext, useState, useEffect, ReactNode } from 'react';
import { getAuthToken, signout as apiSignout } from '@/lib/api';
import { useRouter } from 'next/navigation';
import type { User } from '@/types/user';

// Auth context
interface AuthContextType {
  user: User | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  signout: () => Promise<void>;
  refreshAuth: () => void;
}

const AuthContext = createContext<AuthContextType>({
  user: null,
  isAuthenticated: false,
  isLoading: true,
  signout: async () => {},
  refreshAuth: () => {},
});

export const useAuth = () => useContext(AuthContext);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const router = useRouter();

  useEffect(() => {
    // Check if user is authenticated on mount
    checkAuth();
  }, []);

  const checkAuth = () => {
    const token = getAuthToken();
    if (token) {
      // In a real app, we'd validate the token with the backend
      // For now, we'll just check if it exists
      setUser({ id: '', email: '', created_at: '', updated_at: '' });
    } else {
      setUser(null);
    }
    setIsLoading(false);
  };

  const refreshAuth = () => {
    checkAuth();
  };

  const handleSignout = async () => {
    try {
      await apiSignout();
      setUser(null);
      router.push('/signin');
    } catch (error) {
      console.error('Signout failed:', error);
    }
  };

  const authValue: AuthContextType = {
    user,
    isAuthenticated: !!user,
    isLoading,
    signout: handleSignout,
    refreshAuth,
  };

  return (
    <AuthContext.Provider value={authValue}>
      {children}
    </AuthContext.Provider>
  );
}
