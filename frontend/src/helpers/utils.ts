import {ActualCarActivity} from "@/types";
import {MRT_ActualCarActivity} from "@/types/mrt";


function createFlatObject(o: object): object {
    const output = {};
    for (let k in o) {
        if (typeof o[k] === 'object') {
            Object.assign(output, createFlatObject(o[k]));
        } else {
            output[k] = o[k];
        }
    }
    return output
}

export function transformActivitiesToMRTRow(data: ActualCarActivity[]) {
    return data.map((activity) => {
            const mrtActivity = createFlatObject(activity);
            return mrtActivity as MRT_ActualCarActivity;
        })
}

export function formatDate(dt: Date): string {
    return `${dt.toLocaleDateString()} ${dt.toLocaleTimeString()}`
}
