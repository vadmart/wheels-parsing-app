import React, {createContext, useRef} from 'react';
import { ParserData } from '@/types/parser';

export const ParserDataContext = createContext<React.RefObject<ParserData[]> | null>(null);

function ParserDataProvider({ children }: { children: React.ReactNode }) {
    const parserDataRef = useRef<ParserData[]>([]);
    return <ParserDataContext.Provider value={parserDataRef}>{children}</ParserDataContext.Provider>
}
export default ParserDataProvider;