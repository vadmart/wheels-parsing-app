import { Brand } from "@/types/api";
import Select, { SelectChangeEvent } from "@mui/material/Select";
import { useContext, useEffect, useState, useRef } from "react";
import CarsModelsContext from "@/contexts/CarsModelsContext";
import { FormControl, InputLabel, MenuItem } from "@mui/material";
import ParserNumberField from "../../ParserNumberField";
import { FormColumn, FormRow } from "../Form";
import { ParserDataContext } from "@/contexts/ParserDataContext";

export default function ParserForm() {
    const carsModels = useContext(CarsModelsContext);
    const parserDataRef = useContext(ParserDataContext);
    // Keep track of this component's index in the array
    const dataIndRef = useRef<number>(-1);
    
    const [selectedBrandId, setSelectedBrandId] = useState<number>(0);
    const [selectedModelId, setSelectedModelId] = useState<number>(0);
    const [startPage, setStartPage] = useState<number>(1);
    const [endPage, setEndPage] = useState<number>(1);
    
    const modelsByBrand = carsModels.find(brand => brand.value === selectedBrandId)?.models;
    
    // Initialize the form's data in the ref array
    useEffect(() => {
        if (parserDataRef?.current) {
            // Add a new entry and store its index
            dataIndRef.current = parserDataRef.current.push({
                brand_id: selectedBrandId,
                model_id: selectedModelId,
                start_page: startPage,
                end_page: endPage
            }) - 1;
            
            console.log('Parser data:', parserDataRef.current);
            
            // Cleanup - remove this specific form's data
            return () => {
                if (parserDataRef?.current && dataIndRef.current !== -1) {
                    parserDataRef.current.splice(dataIndRef.current, 1);
                    console.log('Parser data after removal:', parserDataRef.current);
                }
            };
        }
    }, []);
    
    // Update the ref whenever the selected values change
    useEffect(() => {
        if (parserDataRef?.current && dataIndRef.current !== -1) {
            parserDataRef.current[dataIndRef.current] = {
                brand_id: selectedBrandId,
                model_id: selectedModelId,
                start_page: startPage,
                end_page: endPage
            };
            console.log('Updated parser data:', parserDataRef.current);
        }
    }, [selectedBrandId, selectedModelId, startPage, endPage]);
    
    const handleSelectBrand = (event: SelectChangeEvent) => {
        setSelectedBrandId(Number(event.target.value));
        // Reset model when brand changes
        setSelectedModelId(0);
    }

    const handleSelectModel = (event: SelectChangeEvent) => {
        setSelectedModelId(Number(event.target.value));
    }

    const handleSetStartPage = (value: number | null) => {
        if (!!value && value <= endPage) {
            setStartPage(value);
        }
    }

    const handleSetEndPage = (value: number | null) => {
        if (!!value && value >= startPage) {
            setEndPage(value);
        }
    }

    return (
        <>
            <FormControl>
                <InputLabel id={'car-brand-select-label'}>Бренд авто</InputLabel>
                <Select label={'Бренд'}
                        labelId={'car-brand-select-label'}
                        id={'car-brand-select'}
                        value={selectedBrandId.toString()}
                        onChange={handleSelectBrand}
                >
                    <MenuItem value={0}>Всі бренди</MenuItem>
                    {carsModels.map(brand => (
                        <MenuItem value={brand.value} key={brand.value}>{brand.name}</MenuItem>
                    ))}
                </Select>
            </FormControl>
            <FormControl>
                <InputLabel id={'car-model-select-label'}>Модель авто</InputLabel>
                <Select label={'Модель авто'}
                        labelId={'car-model-select-label'}
                        id={'car-model-select'}
                        value={selectedModelId.toString()}
                        onChange={handleSelectModel}
                        disabled={!selectedBrandId}
                >
                    <MenuItem value={0}>Всі моделі</MenuItem>
                    {modelsByBrand && modelsByBrand.map(model => (
                        <MenuItem value={model.value} key={model.value}>{model.name}</MenuItem>
                    ))}
                </Select>
            </FormControl>
            <FormRow>
                <ParserNumberField label={'Початкова сторінка'} onChange={handleSetStartPage} value={startPage} />
                <ParserNumberField label={'Кінцева сторінка'}
                                onChange={handleSetEndPage}
                                value={endPage}
                                labelStyle={{textAlign: 'right'}}
                />
            </FormRow>
        </>
    );
}