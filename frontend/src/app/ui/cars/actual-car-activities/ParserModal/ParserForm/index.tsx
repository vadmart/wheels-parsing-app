import { Brand } from "@/types/api";
import Select, { SelectChangeEvent } from "@mui/material/Select";
import { useContext, useEffect, useState } from "react";
import CarsModelsContext from "@/contexts/CarsModelsContext";
import { FormControl, InputLabel, MenuItem } from "@mui/material";
import ParserNumberField from "../../ParserNumberField";
import { FormColumn, FormRow } from "../Form";
import { ParserFieldDataContext } from "@/contexts/ParserFieldsDataContext";

export default function ParserForm() {
    const carsModels = useContext(CarsModelsContext);
    const parserData = useContext(ParserFieldDataContext);
    let dataInd = 0;
    const [selectedBrandId, setSelectedBrandId] = useState<number>(0);
    const [selectedModelId, setSelectedModelId] = useState<number>(0);
    const [startPage, setStartPage] = useState<number>(1);
    const [endPage, setEndPage] = useState<number>(1);
    const modelsByBrand = carsModels.find(brand => brand.value === selectedBrandId)?.models;
    
    const handleSelectBrand = (event: SelectChangeEvent) => {
        setSelectedBrandId(Number(event.target.value));
        parserData[dataInd].brandId = selectedBrandId;
    }

    const handleSelectModel = (event: SelectChangeEvent) => {
        setSelectedModelId(Number(event.target.value));
        parserData[dataInd].modelId = selectedModelId;
    }

    const handleSetStartPage = (value: number | null) => {
        if (value && value <= endPage) {
            setStartPage(value);
        }
    }

    const handleSetEndPage = (value: number | null) => {
        if (value && value >= startPage) {
            setEndPage(value);
        }
    }

    useEffect(() => {
        dataInd = parserData.push({brandId: 0, modelId: 0}) - 1;
        console.log('Parser data:', parserData);
        return () => {
            parserData.pop();
            console.log('Parser data:', parserData);
        }
    }, [])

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
                    <MenuItem value={""} selected>Всі бренди</MenuItem>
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
                >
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
    )
}