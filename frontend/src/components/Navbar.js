import { useRouter } from 'next/router';
import Link from 'next/link';
import AuthService from '../lib/auth-service';

export default function Navbar() {
  const router = useRouter();

  const handleLogout = async () => {
    try {
      await AuthService.logout();
      router.push('/login');
    } catch (error) {
      console.error('Logout error:', error);
    }
  };

  const isAuthenticated = AuthService.isAuthenticated();

  return (
    <nav className="bg-gray-800 text-white p-4">
      <div className="container mx-auto flex justify-between items-center">
        <div className="text-xl font-bold">
          <Link href="/" className="hover:text-gray-300">
            Task Manager
          </Link>
        </div>

        <div>
          {isAuthenticated ? (
            <div className="flex items-center space-x-4">
              <span className="hidden md:inline">Welcome, {AuthService.getUser()?.email || 'User'}!</span>
              <button
                onClick={handleLogout}
                className="bg-red-600 hover:bg-red-700 px-4 py-2 rounded-md transition-colors"
              >
                Logout
              </button>
            </div>
          ) : (
            <div className="space-x-4">
              <Link href="/login" className="hover:text-gray-300">
                Login
              </Link>
              <Link href="/signup" className="hover:text-gray-300">
                Sign Up
              </Link>
            </div>
          )}
        </div>
      </div>
    </nav>
  );
}