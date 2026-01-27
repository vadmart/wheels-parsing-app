"use client"
import React, {useContext} from 'react';
import Image from 'next/image';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import styles from './sidenav.module.css';
import DirectionsCarIcon from '@mui/icons-material/DirectionsCar';
import PollIcon from '@mui/icons-material/Poll';
import {SearchContext} from '@/contexts/searchContext';
import AutoAwesomeIcon from '@mui/icons-material/AutoAwesome';
import Car from '../../../../public/car.png';

const SideNav = () => {
  const pathname = usePathname();
  const { searchTerm, setSearchTerm } = useContext(SearchContext);

  const menuItems = [
    {
      id: 1,
      icon: <DirectionsCarIcon/>,
      text: 'Оголошення та підбір параметрів дисків до автомобілів',
      path: '/cars/actual-car-activities'
    },
    // {
    //   id: 2,
    //   icon: <PollIcon/>,
    //   text: 'Статистичні дані',
    //   path: '/cars/statistics'
    // },
    {
      id: 3,
      icon: <AutoAwesomeIcon/>,
      text: 'ШІ-агент',
      path: '/cars/ai-agent-chat'
    }
  ];

  return (
    <div className={styles.sidenav}>
      <div style={{display: 'flex', alignItems: 'center', columnGap: 5, margin: 16}}>
        <Image src={Car} alt="wheel" width={24} height={24} />
        <Link href="/">
          <span style={{fontWeight: 800}}>Модуль аналізу попиту на автомобільні диски</span>
        </Link>
      </div>
      
      <div className={styles.searchContainer}>
        <input 
          type="text"
          placeholder="Пошук" 
          className={styles.searchInput}
          value={searchTerm}
          onChange={e => setSearchTerm(e.target.value)}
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
                <span className={`${styles.menuLink} ${pathname === item.path ? styles.active : ''}`}>
                  <span className={styles.menuIcon}>
                    {item.icon}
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