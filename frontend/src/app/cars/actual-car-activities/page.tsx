"use client"

import {useMemo, useEffect, useState} from "react"
import {
    MaterialReactTable,
    useMaterialReactTable,
    type MRT_ColumnDef,
    type MRT_Row
} from 'material-react-table'
import {ActualCarActivity} from "@/types";
import {Button, Box} from "@mui/material";
import FileDownloadIcon from '@mui/icons-material/FileDownload'
import { mkConfig, generateCsv, download } from 'export-to-csv';

const config = mkConfig({useKeysAsHeaders: true})


export default function ActualCarActivity() {
    const [activities, setActivities] = useState([] as ActualCarActivity[]);

    const handleExportAllRowsToExcel = (rows: MRT_Row<ActualCarActivity>[]) => {
        const rowData = rows.map((row) => row.original);
        const csv = generateCsv(mkConfig)(rowData);
        download(config)(csv);
    }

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
                header: 'Brand',
                accessorFn: (aca) => aca.car.car_brand
            },
            {
                header: 'Model',
                accessorFn: (aca) => aca.car.car_model,
            },
            {
                header: 'Year of issue',
                accessorFn: (aca) => aca.car.year_of_issue
            },
            {
                header: 'Wheels radiuses range',
                accessorFn: (aca) => `${aca.car.wheel_radiuses_range.wheel_min_radius} - ${aca.car.wheel_radiuses_range.wheel_max_radius}`
            },
            {
                header: 'Wheels ET range',
                accessorFn: (aca) => `${aca.car.wheel_et_range.wheel_min_et} - ${aca.car.wheel_et_range.wheel_max_et}`
            },
            {
                header: 'Wheels widths range',
                accessorFn: (aca) => `${aca.car.wheel_width_range.wheel_min_width} - ${aca.car.wheel_width_range.wheel_max_width}`
            },
            {
                header: 'Wheels PCD',
                accessorFn: (aca) => aca.car.wheel_pcd
            },
            {
                header: 'Race',
                accessorFn: (aca) => aca.car.race * 1000
            },
            {
                header: 'Announcement created at',
                accessorKey: 'announcement_created_at'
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
                accessorFn: (activity) => (activity.views_amount !== 0) ? (activity.favorites_amount / activity.views_amount).toFixed(2) : "-"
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
            grow: false
        },
        renderTopToolbarCustomActions: ({ table }) => (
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
          startIcon={<FileDownloadIcon />}
        >
          Export All Data
        </Button>
        <Button
          disabled={table.getRowModel().rows.length === 0}
          //export all rows as seen on the screen (respects pagination, sorting, filtering, etc.)
          startIcon={<FileDownloadIcon />}
        >
          Export Page Rows
        </Button>
        <Button
          //only export selected rows
          startIcon={<FileDownloadIcon />}
        >
          Export Selected Rows
        </Button>
      </Box>
        ),
    })

    return (
        <div style={{display: "flex", justifyContent: "center"}}>
            <MaterialReactTable table={table}/>
        </div>
    );
}
