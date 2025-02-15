import React from "react";
import {transformActivitiesToMRTRow} from "@/helpers/utils";
import {ActualCarActivity} from "@/types";
import {MRT_ActualCarActivity} from "@/types/mrt";

export async function fetchActualCarActivities(setActivities: React.Dispatch<React.SetStateAction<MRT_ActualCarActivity[]>>) {
    try {
        const response = await fetch("http://localhost:8000/actual-car-activities");
        const data = await response.json() as ActualCarActivity[];
        const mrtData = transformActivitiesToMRTRow(data);
        setActivities(mrtData);
    } catch (e) {
        console.log(e);
    }
}