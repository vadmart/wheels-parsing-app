"use client"

import {useMemo, useEffect, useState} from "react"
import {
    MaterialReactTable,
    useMaterialReactTable,
    type MRT_ColumnDef,
} from 'material-react-table'
import {ActualCarActivity} from "@/types";
import {MRT_ActualCarActivity} from "@/types/mrt";
import {transformActivitiesToMRTRow, formatDate} from "@/helpers/utils";
import TableTopBar from "@/app/ui/cars/actual-car-activities/TableTopBar";
import {Link} from "@mui/material"



export default function ActualCarActivity() {
    const [activities, setActivities] = useState([] as MRT_ActualCarActivity[]);


    useEffect(() => {
        async function fetchActualCarActivities() {
            try {
                const response = await fetch("http://localhost:8000/actual-car-activities");
                const data = await response.json() as ActualCarActivity[];
                const mrtData = transformActivitiesToMRTRow(data);
                setActivities(mrtData);
            } catch (e) {
                console.log(e);
            }
        }

        fetchActualCarActivities();
    }, []);

    const columns = useMemo<MRT_ColumnDef<MRT_ActualCarActivity>[]>(
        () => [
            {
                header: 'Car ID',
                accessorKey: 'car_id',
                Cell: ({ renderedCellValue, row }) => (
                    <Link href={row.original.car_page_url} target={"_blank"}>{renderedCellValue}</Link>
                )
            },
            {
                header: 'Brand',
                accessorKey: 'car_brand'
            },
            {
                header: 'Model',
                accessorKey: 'car_model'
            },
            {
                header: 'Year of issue',
                accessorKey: 'year_of_issue'
            },
            {
                header: 'Статус',
                accessorFn: car => (car.is_new) ? 'Новий' : 'Вживаний'
            },
            {
                header: 'Wheels radiuses range',
                accessorFn: (aca) => (aca.wheel_min_radius && aca.wheel_max_radius) ? `${aca.wheel_min_radius} - ${aca.wheel_max_radius}` : '-',
                id: 'wheels_radiuses_range'
            },
            {
                header: 'Wheels ET range',
                accessorFn: (aca) => (aca.wheel_min_et && aca.wheel_max_et) ? `${aca.wheel_min_et} - ${aca.wheel_max_et}` : '-',
                id: 'wheels_et_range'
            },
            {
                header: 'Wheels widths range',
                accessorFn: (aca) => (aca.wheel_min_width && aca.wheel_max_width) ? `${aca.wheel_min_width} - ${aca.wheel_max_width}` : '-',
                id: 'wheels_widths_range'
            },
            {
                header: 'Wheels PCD',
                accessorKey: 'wheel_pcd'
            },
            {
                header: 'Race',
                accessorFn: (aca) => (!!aca.race) ? aca.race * 1000 : "-",
                id: 'race'
            },
            {
                header: 'Announcement created at',
                accessorFn: (aca) => new Date(aca.announcement_created_at),
                id: 'announcement_created_at',
                Cell: ({cell}) => formatDate(cell.getValue<Date>())
            },
            {
                header: 'Views amount',
                accessorKey: 'views_amount'
            },
            {
                header: 'Favorites amount',
                accessorKey: 'favorites_amount'
            },
            {
                header: 'Favorites / views',
                accessorFn: (activity) => (activity.views_amount !== 0) ? (activity.favorites_amount / activity.views_amount).toFixed(2) : "-",
                id: 'favorites_/_views'
            },
            {
                header: 'Price',
                accessorKey: 'price'
            },
            {
                header: 'Fact created at',
                accessorFn: (aca) => new Date(aca.fact_created_at),
                id: 'fact_created_at',
                filterVariant: "date",
                Cell: ({ cell }) => formatDate(cell.getValue<Date>())
            }
            ], []
    )

    const table = useMaterialReactTable({
        columns,
        data: activities,
        enableRowSelection: true,
        defaultColumn: {
            minSize: 80,
            maxSize: 400,
            size: 180,
            grow: true
        },
        enableColumnResizing: true,
        renderTopToolbarCustomActions: ({table}) => <TableTopBar table={table}/>,
    })

    return (
        <div style={{display: "flex", justifyContent: "center"}}>
            {/*<DrawerMenu />*/}
            <MaterialReactTable table={table}/>
        </div>
    );
}
