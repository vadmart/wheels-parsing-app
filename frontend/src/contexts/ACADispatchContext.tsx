import React from 'react';
import {MRT_ActualCarActivity} from "@/types/mrt";

export const ACADispatchContext = React.createContext<React.Dispatch<React.SetStateAction<MRT_ActualCarActivity[]>> | null>(null);

export default function ACADispatchProvider({ children, value }: { children: React.ReactNode,
    value: React.Dispatch<React.SetStateAction<MRT_ActualCarActivity[]>>
 }) {
    return (
        <ACADispatchContext.Provider value={value}>
            {children}
        </ACADispatchContext.Provider>
    )
};