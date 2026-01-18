import { CarBrand, CarModel } from "@/types/api";
import Select, { SelectChangeEvent } from "@mui/material/Select";
import { useContext, useEffect, useState, useRef } from "react";
import CarsModelsContext from "@/contexts/CarsModelsContext";
import FormControl from "@mui/material/FormControl";
import InputLabel from "@mui/material/InputLabel";
import CustomNumberField from "@/app/ui/cars/actual-car-activities/NumberField";
import { FormRow } from "@/app/ui/cars/actual-car-activities/FormLayout";
import ParsingDurationInput from "@/app/ui/cars/actual-car-activities/ParserModal/ParsingDurationComponent";
import { ParserData } from "@/types/parser";
import MenuItem from "@mui/material/MenuItem/MenuItem";

export default function ParserForm({data,
                                    index,
                                    onFormChange
                                }: {data: ParserData,
                                    index: number,
                                    onFormChange: (index: number, fields: {[key: string]: ParserData[keyof ParserData]}) => void}) {
    console.log("ParserForm: component has mounted!");
    // const [carsBrands, setCarsBrands] = useState<CarBrand[]>([]);
    const carsBrands = useContext(CarsModelsContext);
    const carsModels = carsBrands.find(brand => brand.auto_ria_id === data.brand_id)?.cars_models || [];

    const handleFormChange = (fieldName: keyof ParserData, value: ParserData[keyof ParserData]) => {
        console.log("handleFormChange")
        const fields: {[key: string]: ParserData[keyof ParserData]} = {[fieldName]: value};
        switch (fieldName) {
            case "brand_name": // if brand_name, we also add brand_id to fields
                const brand_id = carsBrands.find(cm => cm.car_brand_name === value)?.auto_ria_id;
                if (brand_id) {
                    fields["brand_id"] = brand_id;
                    fields["model_name"] = "";
                    fields["model_id"] = "";
                } else {
                    console.warn("ParserForm: handleFormChange: brand_id is absent");
                    return
                }
                break;
            case "model_name":
                const model_id = carsModels?.find(mbb => mbb.car_model_name === value)?.auto_ria_id;
                if (model_id) {
                    fields["model_id"] =  model_id;                    
                } else {
                    console.warn("ParserForm: handleFormChange: model_id is absent");
                    return
                }
                break;
        }
        onFormChange(index, fields);
    }

    return (
        <>
            <FormControl>
                <InputLabel id={'car-brand-select-label'}>Бренд авто</InputLabel>
                <Select label={'Бренд'}
                        labelId={'car-brand-select-label'}
                        id={'car-brand-select'}
                        value={data.brand_name}
                        name="brand_name"
                        onChange={(e) => handleFormChange("brand_name", e.target.value)}
                >
                    {/* <MenuItem value={0}>Всі бренди</MenuItem> */}
                    {carsBrands.map(brand => (
                        <MenuItem value={brand.car_brand_name} key={brand.auto_ria_id}>{brand.car_brand_name}</MenuItem>
                    ))}
                </Select>
            </FormControl>
            <FormControl>
                <InputLabel id={'car-model-select-label'}>Модель авто</InputLabel>
                <Select label={'Модель авто'}
                        labelId={'car-model-select-label'}
                        id={'car-model-select'}
                        value={data.model_name}
                        onChange={(e) => handleFormChange("model_name", e.target.value)}
                        name="model_name"
                        // disabled={!data.model_name}
                >
                    {/* <MenuItem value={0}>Всі моделі</MenuItem> */}
                    {carsModels.map(model => (
                        <MenuItem value={model.car_model_name} key={model.auto_ria_id}>{model.car_model_name}</MenuItem>
                    ))}
                </Select>
            </FormControl>
            <FormRow>
                {/* <ParsingDurationInput onDurationChange={(duration) => handleFormChange("duration", duration)} /> */}
            </FormRow>
            <FormRow>
                <CustomNumberField label={'Початкова сторінка'}
                                   onChange={(value) => handleFormChange("start_page", value)}
                                   value={data.start_page} />
                <CustomNumberField label={'Кінцева сторінка'}
                                onChange={(value) => handleFormChange("end_page", value)}
                                value={data.end_page}
                                labelStyle={{textAlign: 'right'}}
                />
            </FormRow>
        </>
    );
}