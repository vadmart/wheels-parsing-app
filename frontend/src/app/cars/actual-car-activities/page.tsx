"use client"

import {useMemo, useEffect, useState} from "react"
import {MaterialReactTable, useMaterialReactTable, type MRT_ColumnDef} from 'material-react-table'
import {ActualCarActivity} from "@/types";

export default function ActualCarActivity() {
    const [activities, setActivities] = useState([] as ActualCarActivity[]);

    useEffect(() => {
        async function fetchActualCarActivities() {
            try {
                const response = await fetch("http://localhost:8000/actual-car-activities");
                const data = await response.json() as ActualCarActivity[];
                setActivities(data);
            } catch (e) {
                console.log(e);
            }
        }

        fetchActualCarActivities();
    }, []);

    const columns = useMemo<MRT_ColumnDef<ActualCarActivity>[]>(
        () => [
            {
                header: 'ID факта',
                accessorKey: 'activity_id'
            },
            {
                header: 'ID авто',
                accessorKey: 'car_id'
            },
            {
                header: 'Факт создан',
                accessorKey: 'fact_created_at'
            },
            {
                header: 'Объявление создано',
                accessorKey: 'announcement_created_at'
            },
            {
                header: 'Количество просмотров',
                accessorKey: 'views_amount'
            },
            {
                header: 'Количество добавлений в "Избранное"',
                accessorKey: 'favorites_amount'
            },
            {
                header: 'Избранное / просмотры',
                accessorFn: (activity) => (activity.favorites_amount / activity.views_amount).toFixed(2)
            }
        ], []
    )

    const table = useMaterialReactTable({
        columns,
        data: activities
    })

    return (
        <div style={{display: "flex", justifyContent: "center"}}>
            <MaterialReactTable table={table}/>
        </div>
    );
}
