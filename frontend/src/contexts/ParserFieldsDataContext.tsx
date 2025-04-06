import {createContext} from 'react';
import { ParserData } from '@/types/parser';

export const ParserFieldDataContext = createContext<ParserData[]>([]);