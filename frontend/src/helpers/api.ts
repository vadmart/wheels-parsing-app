import {transformActivitiesToMRTRow} from "@/helpers/utils";
import {ActualCarActivity} from "@/types";
import { ParserData } from "@/types/parser";

export async function fetchActualCarActivities() {
    const response = await fetch(process.env.NEXT_PUBLIC_API_ORIGIN + "/actual-car-activities");
    const data = await response.json() as ActualCarActivity[];
    return transformActivitiesToMRTRow(data)
}

export async function fetchCarsModels() {
    const response = await fetch(process.env.NEXT_PUBLIC_API_ORIGIN + '/cars/brands-and-models');
    return await response.json()
}

// export async function startParser(parserData: ParserData[]) {
//     let address = process.env.NEXT_PUBLIC_API_ORIGIN + '/start-parsing?start=${startPage}&end=${endPage}';
//     for (let carData of parserData) {
//         const {brandId, modelId, startPage, endPage} = carData;
//         if (!!carBrand) {
//             address += `&brand=${carBrand}`;
//         }
//         if (!!carModel) {
//             address += `&model=${carModel}`;
//         }
//         if (!!startPage) {
//             address += `&start=${startPage}`;
//         }
//         if (!!endPage) {
//             address += `&end=${endPage}`;
//         }
//         const response = await fetch(address);
//         return await response.json()
//     }
    
// }