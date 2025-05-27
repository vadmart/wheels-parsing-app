'use client';

import { MaterialReactTable, MRT_ColumnDef, useMaterialReactTable } from "material-react-table";
import { Box } from "@mui/material";
import { useEffect, useMemo, useState } from "react";
import { MRT_Statistics } from "@/types/mrt";
import { Statistics } from "@/types";
import { fetchStatistics } from "@/helpers/api";

export default function StatisticsPage() {
    const [statistics, setStatistics] = useState<Statistics[]>([]);

    useEffect(() => {
        fetchStatistics().then(data => setStatistics(data))
    }, [])

    const columns = useMemo<MRT_ColumnDef<MRT_Statistics>[]>(
        () => [
            {
             header: 'PCD',
             accessorKey: 'wheel_pcd'
            },
            {
                header: 'Діапазон радіусів дисків',
                accessorFn: (statisticsData) => `${statisticsData.wheel_min_radius} - ${statisticsData.wheel_max_radius}`
            },
            {
                header: 'Діапазон вильотів дисків',
                accessorFn: (statisticsData) => `${statisticsData.wheel_min_et} - ${statisticsData.wheel_max_et}`
            },
            {
                header: 'Середня кількість переглядів',
                accessorKey: 'average_views'
            }
        ], []
    )

    const table = useMaterialReactTable<Statistics>({
        columns,
        data: statistics,
        enableTopToolbar: false,
        enableCellActions: false,
        initialState: {
            density: 'compact',
            pagination: {
                pageSize: 5,
                pageIndex: 0
            }
        },
        muiPaginationProps: {
            showRowsPerPage: false
        },
    })
    return (
    <Box>
        <section style={{display: 'grid', gridTemplateColumns: '1fr 1fr'}}>
            {/* Section with rating by PCD and disks radiuses */}
            <Box></Box>
            <Box>
                <MaterialReactTable table={table}/>
            </Box>
        </section>
        <section>
            {/* Section with auto brands rating */}
        </section>
    </Box>
    )
}