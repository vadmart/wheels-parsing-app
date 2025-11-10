import { CarBrand, CarModel } from "@/types/api";
import Select, { SelectChangeEvent } from "@mui/material/Select";
import { useContext, useEffect, useState, useRef } from "react";
import CarsModelsContext from "@/contexts/CarsModelsContext";
import { FormControl, InputLabel, MenuItem } from "@mui/material";
import CustomNumberField from "@/app/ui/cars/actual-car-activities/NumberField";
import { FormColumn, FormRow } from "@/app/ui/cars/actual-car-activities/FormLayout";
import { ParsersDataContext } from "@/contexts/ParserDataContext";
import { DateCalendar } from "@mui/x-date-pickers/DateCalendar";
import ParsingDurationInput from "@/app/ui/cars/actual-car-activities/ParserModal/ParsingDurationComponent";


export default function ParserForm() {
    const carsModels = useContext(CarsModelsContext);
    const parsersData = useContext(ParsersDataContext);
    // Keep track of this component's index in the array
    const dataIndRef = useRef<number>(-1);
    const [selectedBrand, setSelectedBrand] = useState<Omit<CarBrand, 'models'>>();
    const [selectedModel, setSelectedModel] = useState<CarModel>();
    const [duration, setDuration] = useState<number | undefined>();
    const [startPage, setStartPage] = useState<number>(1);
    const [endPage, setEndPage] = useState<number>(1);
    
    const modelsByBrand = carsModels.find(brand => brand.auto_ria_id === selectedBrand?.auto_ria_id)?.cars_models;
    
    // Initialize the form's data in the ref array
    useEffect(() => {
        if (parsersData?.current) {
            // Add a new entry and store its index
            dataIndRef.current = parsersData.current.push({
                brand_id: '',
                brand_name: '',
                model_id: '',
                model_name: '',
                duration: undefined,
                start_page: startPage,
                end_page: endPage
            }) - 1;
            
            
            // Cleanup - remove this specific form's data
            return () => {
                if (parsersData?.current && dataIndRef.current !== -1) {
                    parsersData.current.splice(dataIndRef.current, parsersData.current.length);
                    console.log('Parser data after removal:', parsersData.current);
                }
            };
        }
    }, []);
    
    // Update the ref whenever the selected values change
    useEffect(() => {
        if (parsersData?.current 
            && dataIndRef.current !== -1
        ) {
            const currParsersData = parsersData.current[dataIndRef.current];
            parsersData.current[dataIndRef.current] = {
                brand_name: selectedBrand?.car_brand_name || currParsersData.brand_name,
                brand_id: selectedBrand?.auto_ria_id || currParsersData.brand_id,
                model_name: selectedModel?.car_model_name || currParsersData.model_name,
                model_id: selectedModel?.auto_ria_id || currParsersData.model_id,
                duration,
                start_page: startPage,
                end_page: endPage
            };

            console.log('Updated parser data:', parsersData.current);
        }
    }, [selectedBrand?.auto_ria_id, selectedModel?.auto_ria_id, startPage, endPage, duration]);
    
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
                        <MenuItem value={JSON.stringify({...brand, models: undefined})} key={brand.auto_ria_id}>{brand.car_brand_name}</MenuItem>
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
                        <MenuItem value={JSON.stringify(model)} key={model.auto_ria_id}>{model.car_model_name}</MenuItem>
                    ))}
                </Select>
            </FormControl>
            <FormRow>
                <ParsingDurationInput onDurationChange={setDuration}/>
            </FormRow>
            <FormRow>
                <CustomNumberField label={'Початкова сторінка'} onChange={handleSetStartPage} value={startPage} />
                <CustomNumberField label={'Кінцева сторінка'}
                                onChange={handleSetEndPage}
                                value={endPage}
                                labelStyle={{textAlign: 'right'}}
                />
            </FormRow>
        </>
    );
}