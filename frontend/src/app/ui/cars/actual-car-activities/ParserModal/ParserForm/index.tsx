import { Brand, Model } from "@/types/api";
import Select, { SelectChangeEvent } from "@mui/material/Select";
import { useContext, useEffect, useState, useRef } from "react";
import CarsModelsContext from "@/contexts/CarsModelsContext";
import { FormControl, InputLabel, MenuItem } from "@mui/material";
import ParserNumberField from "../../ParserNumberField";
import { FormColumn, FormRow } from "../Form";
import { ParserDataContext } from "@/contexts/ParserDataContext";

export default function ParserForm() {
    const carsModels = useContext(CarsModelsContext);
    const parsersData = useContext(ParserDataContext);
    // Keep track of this component's index in the array
    const dataIndRef = useRef<number>(-1);
    const [selectedBrand, setSelectedBrand] = useState<Omit<Brand, 'models'>>();
    const [selectedModel, setSelectedModel] = useState<Model>();
    const [startPage, setStartPage] = useState<number>(1);
    const [endPage, setEndPage] = useState<number>(1);
    
    const modelsByBrand = carsModels.find(brand => brand.value === selectedBrand?.value)?.models;
    
    // Initialize the form's data in the ref array
    useEffect(() => {
        if (parsersData?.current && !!selectedBrand && !!selectedModel) {
            // Add a new entry and store its index
            dataIndRef.current = parsersData.current.push({
                brand_id: selectedBrand.value,
                brand_name: selectedBrand.name,
                model_id: selectedModel.value,
                model_name: selectedModel.name,
                start_page: startPage,
                end_page: endPage
            }) - 1;
            
            console.log('Parser data:', parsersData.current);
            
            // Cleanup - remove this specific form's data
            return () => {
                if (parsersData?.current && dataIndRef.current !== -1) {
                    parsersData.current.splice(dataIndRef.current, 1);
                    console.log('Parser data after removal:', parsersData.current);
                }
            };
        }
    }, []);
    
    // Update the ref whenever the selected values change
    useEffect(() => {
        if (parsersData?.current 
            && dataIndRef.current !== -1
            && !!selectedBrand
            && !!selectedModel
        ) {
            parsersData.current[dataIndRef.current] = {
                brand_name: selectedBrand.name,
                brand_id: selectedBrand.value,
                model_name: selectedBrand.name,
                model_id: selectedModel.value,
                start_page: startPage,
                end_page: endPage
            };
            console.log('Updated parser data:', parsersData.current);
        }
    }, [selectedBrand?.value, selectedModel?.value, startPage, endPage]);
    
    const handleSelectBrand = (event: SelectChangeEvent) => {
        setSelectedBrand(JSON.parse(event.target.value));
        // Reset model when brand changes
        setSelectedModel(undefined);
    }

    const handleSelectModel = (event: SelectChangeEvent) => {
        setSelectedModel(JSON.parse(event.target.value));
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
                        value={(selectedBrand) ? JSON.stringify(selectedBrand) : ''}
                        onChange={handleSelectBrand}
                >
                    {/* <MenuItem value={0}>Всі бренди</MenuItem> */}
                    {carsModels.map(brand => (
                        <MenuItem value={JSON.stringify({...brand, models: undefined})} key={brand.value}>{brand.name}</MenuItem>
                    ))}
                </Select>
            </FormControl>
            <FormControl>
                <InputLabel id={'car-model-select-label'}>Модель авто</InputLabel>
                <Select label={'Модель авто'}
                        labelId={'car-model-select-label'}
                        id={'car-model-select'}
                        value={(!!selectedModel) ? JSON.stringify(selectedModel) : ''}
                        onChange={handleSelectModel}
                        disabled={!selectedBrand}
                >
                    {/* <MenuItem value={0}>Всі моделі</MenuItem> */}
                    {modelsByBrand && modelsByBrand.map(model => (
                        <MenuItem value={JSON.stringify(model)} key={model.value}>{model.name}</MenuItem>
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