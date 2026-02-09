import Head from 'next/head';
import { useState, useEffect } from 'react';
import styles from '../../styles/Home.module.css';
import AuthService from '../lib/auth-service';

export default function Home() {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [user, setUser] = useState(null);

  useEffect(() => {
    setIsAuthenticated(AuthService.isAuthenticated());
    if (AuthService.isAuthenticated()) {
      setUser(AuthService.getUser());
    }
  }, []);

  return (
    <div className={styles.container}>
      <Head>
        <title>Task Management App</title>
        <meta name="description" content="Professional task management application" />
        <link rel="icon" href="/favicon.ico" />
      </Head>

      <main className={styles.main}>
        <h1 className={styles.title}>
          Welcome to the <a href="https://nextjs.org">Task Management App</a>
        </h1>

        <p className={styles.description}>
          Get started by editing <code>pages/index.js</code>
        </p>

        <div className={styles.grid}>
          <div className={styles.card}>
            <h2>Backend Status</h2>
            <p>Make sure your backend is running on port 8000</p>
          </div>

          <div className={styles.card}>
            <h2>Authentication</h2>
            {isAuthenticated ? (
              <div>
                <p>✅ Signed in as: {user?.email}</p>
                <p><a href="/login">Manage Account</a></p>
              </div>
            ) : (
              <div>
                <p>🔒 Secure authentication system active</p>
                <p><a href="/login" className={styles.cardLink}>Login</a> or <a href="/signup" className={styles.cardLink}>Sign Up</a></p>
              </div>
            )}
          </div>
        </div>
      </main>

      <footer className={styles.footer}>
        <a href="https://vercel.com" target="_blank" rel="noopener noreferrer">
          Powered by{' '}
          <span className={styles.logo}>
            <img src="https://nextjs.org/static/favicon/favicon-16x16.png" alt="Vercel Logo" width={16} height={16} />
          </span>{' '}
          <span>Next.js</span>
        </a>
      </footer>
    </div>
  );
}