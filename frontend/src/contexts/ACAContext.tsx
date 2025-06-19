import React from 'react';
import {MRT_ActualCarActivity} from "@/types/mrt";

export const ACAContext = React.createContext<React.Dispatch<React.SetStateAction<MRT_ActualCarActivity[]>> | null>(null);

export default function ACADispatchProvider({ children, value }: { children: React.ReactNode,
    value: React.Dispatch<React.SetStateAction<MRT_ActualCarActivity[]>>
 }) {
    return (
        <ACAContext.Provider value={value}>
            {children}
        </ACAContext.Provider>
    )
};