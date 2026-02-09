// lib/auth.js
// Placeholder auth module to avoid import errors
// The actual authentication is handled by the backend API

export const signOut = async () => {
  // Clear local storage when signing out
  if (typeof window !== 'undefined') {
    localStorage.removeItem('auth-token');
    localStorage.removeItem('user');
  }
};

// Export empty signIn and useSession to prevent import errors
export const signIn = {};
export const useSession = () => ({ data: null, isLoading: false });
export const auth = {};