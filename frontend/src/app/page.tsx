"use client"

import {useMemo, useEffect, useState} from "react"
import {MaterialReactTable, useMaterialReactTable, type MRT_ColumnDef} from 'material-react-table'

interface Car {
    car_brand: string,
    car_model: string,
    year_of_issue: number,
    is_new: boolean,
    wheel_radiuses_range_id: number,
    wheel_et_range_id: number,
    wheel_width_range_id: number,
    wheel_pcd: string,
    race: number
}


export default function Home() {
    const [cars, setCars] = useState([] as Car[]);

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
                header: 'Brand',
                accessorKey: 'car_brand',
                muiTableHeadCellProps: {style: {color: "green"}},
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
            {
                header: 'Wheel min radius',
                accessorFn: () => {}
            },
            {
                header: "Race",
                accessorFn: (car => car.race * 1000),
                id: "race"
            }
        ], []
    )

    const table = useMaterialReactTable({
        columns,
        data: cars
    })

    return (
        <div style={{display: "flex", justifyContent: "center"}}>
            <MaterialReactTable table={table}/>
        </div>
    );
}
