"use client";

import React, { createContext, useEffect, useState } from "react";
import { ActualCarActivity } from "@/types/api";
import { fetchActualCarActivities } from "@/helpers/api";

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
            const data = JSON.parse(event.data) as ActualCarActivity;
            setActivities((prevVals) => [...prevVals, data]);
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
