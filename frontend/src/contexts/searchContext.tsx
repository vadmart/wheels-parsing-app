"use client"

import React, { createContext, useState } from 'react';

type SearchContextType = {
    searchTerm: string,
    setSearchTerm: React.Dispatch<React.SetStateAction<string>>
}

export const SearchContext = createContext<SearchContextType>({
    searchTerm: '',
    setSearchTerm: () => {}
});

export const SearchProvider = ({ children }: {children: any}) => {
  const [searchTerm, setSearchTerm] = useState('');

  return (
    <SearchContext.Provider value={{ searchTerm, setSearchTerm }}>
      {children}
    </SearchContext.Provider>
  );
};