"use client";

import React, { createContext, useEffect, useState } from "react";
import { ActualCarActivity, Announcement, Car } from "@/types/api";
import { fetchActualCarActivities } from "@/helpers/api";

function isValidCar(obj: unknown): obj is Car {
    if (typeof obj !== "object" || obj === null) return false;
    const car = obj as Record<string, unknown>;
    return (
        typeof car.car_brand_name === "string" &&
        typeof car.car_model_name === "string" &&
        typeof car.year_of_issue === "number" &&
        (car.wheel_radii_range === null || typeof car.wheel_radii_range === "object") &&
        (car.wheel_ets_range === null || typeof car.wheel_ets_range === "object") &&
        (car.wheel_widths_range === null || typeof car.wheel_widths_range === "object") &&
        typeof car.wheel_pcd === "string"
    );
}

function isValidAnnouncement(obj: unknown): obj is Announcement {
    if (typeof obj !== "object" || obj === null) return false;
    const ann = obj as Record<string, unknown>;
    return (
        isValidCar(ann.car) &&
        typeof ann.is_new === "boolean" &&
        (ann.car_race === null || typeof ann.car_race === "number") &&
        typeof ann.announcement_created_at !== "undefined" &&
        typeof ann.announcement_page_url === "string" &&
        typeof ann.external_announcement_id === "number"
    );
}

function validateActualCarActivity(obj: unknown): obj is ActualCarActivity {
    if (typeof obj !== "object" || obj === null) return false;
    const activity = obj as Record<string, unknown>;
    return (
        typeof activity.favorites_amount === "number" &&
        typeof activity.activity_id === "number" &&
        isValidAnnouncement(activity.announcement) &&
        typeof activity.fact_created_at === "string" &&
        typeof activity.views_amount === "number" &&
        typeof activity.price === "number"
    );
}

type AnnouncementsContextType = {
    activities: ActualCarActivity[];
    setActivities: React.Dispatch<React.SetStateAction<ActualCarActivity[]>>;
};

export const AnnouncementsContext = createContext<AnnouncementsContextType>({
    activities: [],
    setActivities: () => {},
});

export const AnnouncementsProvider = ({ children }: { children: React.ReactNode }) => {
    const [activities, setActivities] = useState<ActualCarActivity[]>([]);
    const [initialized, setInitialized] = useState(false);

    useEffect(() => {
        if (initialized) return;
        setInitialized(true);

        fetchActualCarActivities()
            .then((data) => setActivities(data))
            .catch(() => console.warn("Дані не було отримано!"));

        const eventSource = new EventSource(process.env.NEXT_PUBLIC_API_ORIGIN + "/sse");
        eventSource.addEventListener("createActivity", function (event) {
            try {
                const data = JSON.parse(event.data);
                if (!validateActualCarActivity(data)) {
                    console.warn("SSE: received malformed ActualCarActivity data", data);
                    return;
                }
                setActivities((prevVals) => [...prevVals, data]);
            } catch {
                console.warn("SSE: failed to parse event data", event.data);
            }
        });

        return () => {
            eventSource.close();
        };
    }, [initialized]);

    return (
        <AnnouncementsContext.Provider value={{ activities, setActivities }}>
            {children}
        </AnnouncementsContext.Provider>
    );
};
