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

function prepz(val: number): string {
    return val.toString().padStart(2, '0')
}

export function formatDate(dt: Date): string {
    return `${prepz(dt.getDate())}.${prepz((dt.getMonth() + 1))}.${dt.getFullYear()} ${prepz(dt.getHours())}:${prepz(dt.getMinutes())}:${prepz(dt.getSeconds())}`
}
