'use client';

import type { Metadata } from 'next';
import './globals.css';
import { AuthProvider, useAuth } from '@/contexts/AuthContext';

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>
        <AuthProvider>
          <LayoutContent>{children}</LayoutContent>
        </AuthProvider>
      </body>
    </html>
  );
}

function LayoutContent({ children }: { children: React.ReactNode }) {
  const { user, signout } = useAuth();

  return (
    <>
      {/* Navigation bar */}
      {user && (
        <nav className="bg-black-card shadow-blue-glow border-b border-blue-shine/30">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between h-16 items-center">
              <div className="flex items-center">
                <h1 className="text-xl font-bold text-blue-glow">
                  Evolution of Todo
                </h1>
              </div>
              <div className="flex items-center space-x-4">
                <span className="text-sm text-blue-shine">{user.email}</span>
                <button
                  onClick={signout}
                  className="px-4 py-2 text-sm font-medium text-white bg-gradient-blue hover:shadow-blue-glow rounded-md transition-all"
                >
                  Sign Out
                </button>
              </div>
            </div>
          </div>
        </nav>
      )}
      {children}
    </>
  );
}


