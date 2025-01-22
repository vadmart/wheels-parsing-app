"use client"

import {useMemo, useEffect, useState} from "react"
import {
    MaterialReactTable,
    useMaterialReactTable,
    type MRT_ColumnDef,
    type MRT_Row
} from 'material-react-table'
import {ActualCarActivity} from "@/types";
import {MRT_ActualCarActivity} from "@/types/mrt";
import {Button, Box} from "@mui/material";
import FileDownloadIcon from '@mui/icons-material/FileDownload'
import {mkConfig, generateCsv, download} from 'export-to-csv';
import {transformActivitiesToMRTRow, formatDate} from "@/helpers/utils";
import * as XLSX from 'xlsx/xlsx.mjs';


const config = mkConfig({
    useKeysAsHeaders: true,

})


export default function ActualCarActivity() {
    const [activities, setActivities] = useState([] as MRT_ActualCarActivity[]);

    const handleExportAllRowsToExcel = (rows: MRT_Row<MRT_ActualCarActivity>[]) => {
        const rowData = rows.map((row) => row.original);
        // const csv = generateCsv(config)(rowData);
        // download(config)(csv);
        const workbook = XLSX.utils.book_new();
        const worksheet = XLSX.utils.json_to_sheet(rowData);
        XLSX.utils.book_append_sheet(workbook, worksheet)
        XLSX.writeFile(workbook, 'ActualCarActivity.xlsx')
    }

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
                header: 'Wheels radiuses range',
                accessorFn: (aca) => `${aca.wheel_min_radius} - ${aca.wheel_max_radius}`,
                id: 'wheels_radiuses_range'
            },
            {
                header: 'Wheels ET range',
                accessorFn: (aca) => `${aca.wheel_min_et} - ${aca.wheel_max_et}`,
                id: 'wheels_et_range'
            },
            {
                header: 'Wheels widths range',
                accessorFn: (aca) => `${aca.wheel_min_width} - ${aca.wheel_max_width}`,
                id: 'wheels_widths_range'
            },
            {
                header: 'Wheels PCD',
                accessorKey: 'wheel_pcd'
            },
            {
                header: 'Race',
                accessorFn: (aca) => aca.race * 1000,
                id: 'race'
            },
            {
                header: 'Announcement created at',
                accessorFn: (aca) => formatDate(new Date(aca.announcement_created_at)),
                id: 'announcement_created_at'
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
                accessorFn: (aca) => formatDate(new Date(aca.fact_created_at)),
                id: 'fact_created_at'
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
        renderTopToolbarCustomActions: ({table}) => (
            <Box
                sx={{
                    display: 'flex',
                    gap: '16px',
                    padding: '8px',
                    flexWrap: 'wrap',
                }}
            >
                <Button
                    //export all data that is currently in the table (ignore pagination, sorting, filtering, etc.)
                    onClick={() => handleExportAllRowsToExcel(table.getRowModel().rows)}
                    startIcon={<FileDownloadIcon/>}
                >
                    Export All Data
                </Button>
                <Button
                    disabled={table.getRowModel().rows.length === 0}
                    //export all rows as seen on the screen (respects pagination, sorting, filtering, etc.)
                    onClick={() => handleExportPageToExcel(table.getPrePaginationRowModel().rows)}
                    startIcon={<FileDownloadIcon/>}
                >
                    Export Page Rows
                </Button>
                <Button
                    //only export selected rows
                    startIcon={<FileDownloadIcon/>}
                >
                    Export Selected Rows
                </Button>
            </Box>
        ),
    })

    return (
        <div style={{display: "flex", justifyContent: "center"}}>
            {/*<DrawerMenu />*/}
            <MaterialReactTable table={table}/>
        </div>
    );
}
