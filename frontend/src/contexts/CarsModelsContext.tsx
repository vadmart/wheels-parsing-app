import { Brand } from '@/types/api';
import React from 'react';

const CarsModelsContext = React.createContext<Brand[]>([]);
export default CarsModelsContext;