import {transformActivitiesToMRTRow} from "@/helpers/utils";
import {ActualCarActivity, AnnouncementsAmountForBrand, StatisticsInfo} from "@/types/api";
import { CarBrand } from "@/types/api";
import { MRT_ActualCarActivity } from "@/types/mrt";
import { ParserData, ParserTask } from "@/types/parser";

export async function fetchActualCarActivities(): Promise<MRT_ActualCarActivity[]> {
    const response = await fetch(process.env.NEXT_PUBLIC_API_ORIGIN + "/actual-car-activities");
    const data = await response.json() as ActualCarActivity[];
    return transformActivitiesToMRTRow(data)
}

export async function fetchCarsModels(): Promise<CarBrand[]> {
    const response = await fetch(process.env.NEXT_PUBLIC_API_ORIGIN + '/cars/brands-and-models');
    return await response.json() as CarBrand[]
}

export async function startParser(parserData: ParserData[]): Promise<ParserTask[]> {
    const url = process.env.NEXT_PUBLIC_API_ORIGIN + '/start-parsing';
    const response = await fetch(url, {
        method: 'post',
        body: JSON.stringify(parserData),
        headers: {
            'content-type': 'application/json;charset=UTF-8'
        }
    });
    const {data, detail} = await response.json();
    if (response.ok) {
        return data
    } else {
        return Promise.reject(detail);
    }
}

export async function stopTask(taskId: string): Promise<undefined> {
    const url = process.env.NEXT_PUBLIC_API_ORIGIN + `/tasks/${taskId}/stop`;
    const response = await fetch(url, {
        method: 'post'
    });
    if (!response.ok) {
        const {detail} = await response.json();
        return Promise.reject(detail)
    }
}

export async function fetchStatistics(): Promise<StatisticsInfo[]> {
    const url = process.env.NEXT_PUBLIC_API_ORIGIN + `/statistics/average-views`;
    const response = await fetch(url);
    return await response.json() as StatisticsInfo[]
}

// export async function fetchMaxViewsStatistics(): Promise<StatisticsInfo[]> {
//     const url = process.env.NEXT_PUBLIC_API_ORIGIN + `/statistics/max-views`;
//     const response = await fetch(url);
//     return await response.json() as MaxViewsStatistics[]
// }

export async function fetchAnnouncementsAmount(): Promise<AnnouncementsAmountForBrand[]> {
    const url = process.env.NEXT_PUBLIC_API_ORIGIN + '/statistics/announcements-amount';
    const response = await fetch(url);
    return await response.json() as AnnouncementsAmountForBrand[]
}