import {ActualCarActivity} from "../types/api";
import {MRT_ActualCarActivity} from "../types/mrt";

// #TODO: refactor this code
function createFlatObject(o: Record<string, unknown>): MRT_ActualCarActivity {
    const output: Record<string, unknown> = {};
    for (const k in o) {
        if (o[k] instanceof Object) {
            Object.assign(output, createFlatObject(o[k] as Record<string, unknown>));
        } else {
            output[k] = o[k];
        }
    }
    return output as unknown as MRT_ActualCarActivity
}

export function transformActivitiesToMRTRow(data: ActualCarActivity[]) {
    return data.map((activity) => {
            return createFlatObject(activity);
        })
}

export function formatDate(dt: Date): string {
    return `${dt.toLocaleDateString()} ${dt.toLocaleTimeString()}`
}
