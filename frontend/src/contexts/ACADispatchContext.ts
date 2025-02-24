import React from 'react';
import {MRT_ActualCarActivity} from "@/types/mrt";

const ACADispatchContext = React.createContext<React.Dispatch<React.SetStateAction<MRT_ActualCarActivity[]>> | null>(null);
export default ACADispatchContext;