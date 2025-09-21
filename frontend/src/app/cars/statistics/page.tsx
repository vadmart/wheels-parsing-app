'use client';

import { MaterialReactTable, MRT_ColumnDef, useMaterialReactTable } from "material-react-table";
import { Box } from "@mui/material";
import { useContext, useEffect, useMemo, useState } from "react";
import { MRT_Statistics } from "../../../types/mrt";
import { AnnouncementsAmountForBrand, StatisticsInfo} from "../../../types/api";
import { fetchAnnouncementsAmount, fetchStatistics } from "../../../helpers/api";
import { SearchContext } from "../../../contexts/searchContext";
import { PieChart } from "@mui/x-charts/PieChart";
import { BarChart } from "@mui/x-charts";

export default function StatisticsPage() {
    const [statisticsInfo, setStatisticsInfo] = useState<StatisticsInfo[]>([]);
    const [announcentAmountForBrand, setAnnouncementsAmountForBrand] = useState<AnnouncementsAmountForBrand[]>([]);
    const {searchTerm} = useContext(SearchContext);


    useEffect(() => {
        fetchStatistics().then(data => setStatisticsInfo(data));
        fetchAnnouncementsAmount().then(data => setAnnouncementsAmountForBrand(data));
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
                header: 'Середня кіл-ть переглядів',
                accessorFn: (statisticsData) => {return statisticsData.average_views}
            }
        ], []
    )


    const table = useMaterialReactTable<StatisticsInfo>({
        columns,
        data: statisticsInfo,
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

    useEffect(() => {
        if (table) {
            table.setGlobalFilter(searchTerm);
        }
    }, [table, searchTerm])

    return (
    <Box>
        <h1 style={{textAlign: 'center', paddingTop: '1rem', paddingBottom: '1rem'}}>Статистичні дані за автомобільними дисками</h1>
        <section style={{padding: 16}}>
            <h2 style={{textAlign: 'center', marginBottom: 16}}>Середня кількість переглядів</h2>
            {/* Section with rating by PCD and disks radiuses */}
            <Box style={{display: 'grid', gridTemplateColumns: '1fr 1fr'}}>
                 <Box>
                    <MaterialReactTable table={table}/>
                </Box>
                <Box>
                    <PieChart
                        series={[
                                    {
                                        data: table.getRowModel().rows.map((row, id) => {
                                            return {id, 'label': `PCD: ${row.original.wheel_pcd} ET: ${row.original.wheel_min_et} - ${row.original.wheel_max_et}\nRadiuses: ${row.original.wheel_min_radius} – ${row.original.wheel_max_radius}`, 'value': row.original.average_views}
                                        }),
                                        highlightScope: { fade: 'global', highlight: 'item' },
                                    },  
                                ]}
                        width={240}
                        height={240}
                    />
                </Box>
            </Box>
        </section>
        <section style={{padding: 16}}>
            <h2 style={{textAlign: 'center', marginBottom: 16}}>Максимальна кількість переглядів</h2>
            <BarChart
                dataset={statisticsInfo}
                xAxis={[{
                    data: table.getRowModel().rows.map((row, id) => {
                        return `PCD: ${row.original.wheel_pcd} ET: ${row.original.wheel_min_et} - ${row.original.wheel_max_et}\nRadiuses: ${row.original.wheel_min_radius} – ${row.original.wheel_max_radius}`
                    })
                }]}
                series={[{
                    data: table.getRowModel().rows.map((row, id) => {
                        return row.original.max_views
                    })
                }]}
                height={300}
                // layout="horion"
            />
        </section>
    </Box>
    )
}