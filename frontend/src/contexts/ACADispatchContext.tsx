import React from 'react';
import {MRT_ActualCarActivity} from "@/types/mrt";
import { ActualCarActivity } from '@/types/api';

export const ACADispatchContext = React.createContext<React.Dispatch<React.SetStateAction<ActualCarActivity[]>> | null>(null);

export default function ACADispatchProvider({ children, value }: { children: React.ReactNode,
    value: React.Dispatch<React.SetStateAction<ActualCarActivity[]>>
 }) {
    return (
        <ACADispatchContext.Provider value={value}>
            {children}
        </ACADispatchContext.Provider>
    )
};