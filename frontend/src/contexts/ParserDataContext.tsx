import React, {createContext, useRef} from 'react';
import { ParserData } from '../types/parser';

export const ParsersDataContext = createContext<React.RefObject<ParserData[]> | null>(null);

function ParsersDataProvider({ children }: { children: React.ReactNode }) {
    const parsersDataRef = useRef<ParserData[]>([]);
    return <ParsersDataContext.Provider value={parsersDataRef}>{children}</ParsersDataContext.Provider>
}
export default ParsersDataProvider;