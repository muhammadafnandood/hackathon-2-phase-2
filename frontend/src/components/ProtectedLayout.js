import { useEffect, useState } from 'react';
import { useRouter } from 'next/router';
import AuthService from '../lib/auth-service';

export default function ProtectedLayout({ children }) {
  const [isAuthenticated, setIsAuthenticated] = useState(null);
  const router = useRouter();

  useEffect(() => {
    const checkAuth = () => {
      const authStatus = AuthService.isAuthenticated();
      setIsAuthenticated(authStatus);
      
      // If not authenticated, redirect to login
      if (!authStatus && router.pathname !== '/login' && router.pathname !== '/signup') {
        router.push('/login');
      }
    };

    // Check authentication status on mount
    checkAuth();

    // Listen for storage events to handle auth status changes from other tabs
    const handleStorageChange = () => {
      checkAuth();
    };

    window.addEventListener('storage', handleStorageChange);

    return () => {
      window.removeEventListener('storage', handleStorageChange);
    };
  }, [router]);

  // Show loading state while checking auth status
  if (isAuthenticated === null) {
    return (
      <div className="flex justify-center items-center h-screen">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  // If authenticated, render children
  if (isAuthenticated) {
    return <>{children}</>;
  }

  // If not authenticated, don't render anything (redirect handled in effect)
  return null;
}