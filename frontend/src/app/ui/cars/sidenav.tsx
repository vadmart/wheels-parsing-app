"use client"

import React from 'react';
import Link from 'next/link';
import { useRouter } from 'next/navigation';
import styles from './sidenav.module.css';

const SideNav = () => {
  const router = useRouter();

  const menuItems = [
    {
      id: 1,
      icon: 'car',
      text: 'Авто та параметри дисків',
      path: '/cars/actual-car-activities'
    },
    {
      id: 2,
      icon: 'stats',
      text: 'Статистичні дані',
      path: '/statistics'
    }
  ];

  return (
    <div className={styles.sidebar}>
      <div className={styles.logo}>
        <Link href="/">
          <span className={styles.logoIcon}>WheelsParsing</span>
        </Link>
      </div>
      
      <div className={styles.searchContainer}>
        <input 
          type="text" 
          placeholder="Пошук" 
          className={styles.searchInput} 
        />
        <span className={styles.searchIcon}>
          <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
            <circle cx="11" cy="11" r="8"></circle>
            <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
          </svg>
        </span>
      </div>
      
      <nav className={styles.nav}>
        <ul className={styles.menuList}>
          {menuItems.map((item) => (
            <li key={item.id} className={styles.menuItem}>
              <Link href={item.path}>
                <span className={`${styles.menuLink} ${router.pathname === item.path ? styles.active : ''}`}>
                  <span className={styles.menuIcon}>
                    {item.icon === 'car' ? (
                      <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                        <path d="M14 16H9m10 0h3v-3.15a1 1 0 0 0-.84-.99L16 11l-2.7-3.6a1 1 0 0 0-.8-.4H5.24a2 2 0 0 0-1.8 1.1l-.8 1.63A6 6 0 0 0 2 12.42V16h2"></path>
                        <circle cx="6.5" cy="16.5" r="2.5"></circle>
                        <circle cx="16.5" cy="16.5" r="2.5"></circle>
                      </svg>
                    ) : (
                      <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                        <path d="M3 3v18h18"></path>
                        <path d="M18 17V9"></path>
                        <path d="M13 17V5"></path>
                        <path d="M8 17v-3"></path>
                      </svg>
                    )}
                  </span>
                  <span className={styles.menuText}>{item.text}</span>
                </span>
              </Link>
            </li>
          ))}
        </ul>
      </nav>
    </div>
  );
};

export default SideNav;