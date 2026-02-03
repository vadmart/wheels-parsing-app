import { Content } from "@/types/ai-agent";
import {ActualCarActivity, AnnouncementsAmountForBrand, StatisticsInfo} from "../types/api";
import { CarBrand } from "../types/api";
import { ParserData, ParserTask } from "../types/parser";

export async function fetchActualCarActivities(): Promise<ActualCarActivity[]> {
    const response = await fetch(process.env.NEXT_PUBLIC_API_ORIGIN + "/v2/actual-car-activities");
    const data = await response.json() as ActualCarActivity[];
    return data;
}

export async function fetchCarsModels(): Promise<CarBrand[]> {
    const response = await fetch(process.env.NEXT_PUBLIC_API_ORIGIN + '/v2/cars/brands-and-models');
    return await response.json() as CarBrand[]
}

export async function startParser(parserData: ParserData[]): Promise<ParserTask[]> {
    console.log("Start parser with data:", parserData);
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

export async function* sendMessageToAIBot(content: Content[]): AsyncGenerator<Content> {
    const url = process.env.NEXT_PUBLIC_API_ORIGIN + '/v2/ai-reporter/chat';
    const response = await fetch(url, {
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(content),
        method: "POST"
    })
    const reader = response.body?.getReader();
    if (!reader?.read) return;
    const decoder = new TextDecoder();
    while (true) {
        const {done, value} = await reader?.read();
        if (done) break;
        const decoded = decoder.decode(value, {stream: true});
        console.log(decoded);
        yield JSON.parse(decoded)
    }
    
    // return await response.json() as Content[]
}

export async function getModelsList(host_address: string): Promise<Array<string>> {
    const url = process.env.NEXT_PUBLIC_API_ORIGIN + '/v2/connect-to-ollama';
    const body = {ollama_address: host_address}
    const response = await fetch(url, {
        method: 'POST',
        body: body,
        headers: {}
    })
}