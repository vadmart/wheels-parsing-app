import { CarBrand } from '../types/api';
import React from 'react';

const CarsModelsContext = React.createContext<CarBrand[]>([]);
export default CarsModelsContext;