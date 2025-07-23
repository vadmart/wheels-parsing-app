'use client'

// eslint-disable-next-line @typescript-eslint/ban-ts-comment
// @ts-expect-error
import * as XLSX from 'xlsx/xlsx.mjs';
import {Box, Button} from "@mui/material";
import FileDownloadIcon from "@mui/icons-material/FileDownload";
import RefreshIcon from '@mui/icons-material/Refresh';
import type {MRT_Row, MRT_TableInstance} from "material-react-table";
import {MRT_ActualCarActivity} from "@/types/mrt";
import ParserModal from "@/app/ui/cars/actual-car-activities/ParserModal";
import RemainingRequestsCounter from "@/app/ui/cars/actual-car-activities/RemainingRequestsCounter";
import {fetchActualCarActivities} from "@/helpers/api";
import {useContext} from "react";
import {ACADispatchContext} from "@/contexts/ACADispatchContext";
import ParsersDataProvider from '@/contexts/ParserDataContext';
import { ActualCarActivity } from '@/types/api';

export default function TableTopBar({table}: {table: MRT_TableInstance<ActualCarActivity>}) {
    console.log(table.getRowModel());
    const setActivities = useContext(ACADispatchContext);
    const handleExportRowsToExcel = (rows: MRT_Row<ActualCarActivity>[]) => {
        const formattedData = rows.map((row) => {
            const rowData: Record<string, never> = {};
            row.getAllCells().forEach(cell => {
                if (!cell.id || cell.id.includes('select')) return;
                rowData[cell.column.columnDef.header] = row.getValue(cell.column.id);
            })
            return rowData
        });
        const workbook = XLSX.utils.book_new();
        const worksheet = XLSX.utils.json_to_sheet(formattedData);
        XLSX.utils.book_append_sheet(workbook, worksheet);
        XLSX.writeFile(workbook, 'ActualCarActivity.xlsx');
    }

    return (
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
                onClick={() => handleExportRowsToExcel(table.getRowModel().rows)}
                startIcon={<FileDownloadIcon/>}
            >
                ЕКСПОРТУВАТИ РЯДКИ СТОРІНКИ
            </Button>
            <Button
                disabled={table.getRowModel().rows.length === 0}
                //export all rows as seen on the screen (respects pagination, sorting, filtering, etc.)
                onClick={() => handleExportRowsToExcel(table.getPrePaginationRowModel().rows)}
                startIcon={<FileDownloadIcon/>}
            >
                ЕКСПОРТУВАТИ ВСІ РЯДКИ
            </Button>
            <Button
                //only export selected rows
                startIcon={<FileDownloadIcon/>}
                onClick={() => handleExportRowsToExcel(table.getSelectedRowModel().rows)}
                disabled={!table.getIsSomeRowsSelected() && !table.getIsAllRowsSelected()}
            >
                ЕКСПОРТУВАТИ ОБРАНІ РЯДКИ
            </Button>
            {/* <Button
                //only export selected rows
                onClick={async () => {
                    const data = await fetchActualCarActivities();
                    if (!!setActivities) {
                        setActivities(data);
                    }
                }}
                startIcon={<RefreshIcon/>}
            >
                ОНОВИТИ ДАНІ
            </Button> */}
            <ParsersDataProvider>
                <ParserModal />
            </ParsersDataProvider>
        </Box>
    )
}