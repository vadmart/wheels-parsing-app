"use client"

import {useMemo, useEffect, useState} from "react"
import {MaterialReactTable, useMaterialReactTable, type MRT_ColumnDef} from 'material-react-table'
import {Car} from "@/types";

export default function Cars() {
    const [cars, setCars] = useState([] as Car[]);
    const [carsForTable, setCarsForTable] = useState([]);

    useEffect(() => {
        async function fetchCars() {
            try {
                const response = await fetch("http://localhost:8000/cars");
                const data = await response.json() as Car[];
                setCars(data);
            } catch (e) {
                console.log(e);
            }
        }

        fetchCars();
    }, []);

    const columns = useMemo<MRT_ColumnDef<Car>[]>(
        () => [
            {
                header: 'ID',
                accessorKey: 'car_id'
            },
            {
                header: 'Brand',
                accessorKey: 'car_brand',
                enableHiding: false
            },
            {
                header: 'Model',
                accessorKey: 'car_model',
                enableHiding: false
            },
            {
                header: 'Year of issue',
                accessorKey: 'year_of_issue',
                enableHiding: false
            },
            // {
            //     header: 'Is new',
            //     accessorKey: 'is_new',
            //     enableHiding: false
            // },
            {
                header: 'Wheel PCD',
                accessorKey: 'wheel_pcd',
                enableHiding: false
            },
            // {
            //     header: 'Wheel min radius',
            //     accessorFn: ({wheel_radiuses_range}) => wheel_radiuses_range.wheel_min_radius
            // },
            // {
            //     header: 'Wheel max radius',
            //     accessorFn: ({wheel_radiuses_range}) => wheel_radiuses_range.wheel_max_radius
            // },
            {
                header: 'Radiuses',
                accessorFn: ({wheel_radiuses_range}) => `${wheel_radiuses_range.wheel_min_radius} - ${wheel_radiuses_range.wheel_max_radius}`
            },
            {
              header: 'Wheel min ET',
              accessorFn: ({wheel_et_range}) => wheel_et_range.wheel_min_et
            },
            {
              header: 'Wheel max ET',
              accessorFn: ({wheel_et_range}) => wheel_et_range.wheel_max_et
            },
            {
              header: 'Wheel min width',
              accessorFn: ({wheel_width_range}) => wheel_width_range.wheel_min_width
            },
            {
              header: 'Wheel max width',
              accessorFn: ({wheel_width_range}) => wheel_width_range.wheel_max_width
            },
            {
                header: "Пробег",
                accessorFn: (car => car.race * 1000),
                id: "race"
            }
        ], []
    )

    const table = useMaterialReactTable({
        columns,
        data: cars,
        enableColumnResizing: true
    })

    return (
        <div style={{display: "flex", justifyContent: "center"}} className={'dark'}>
            <MaterialReactTable table={table}/>
        </div>
    );
}
