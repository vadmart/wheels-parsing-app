"use client"

import {useMemo, useEffect, useState, useContext} from "react"
import {
    MaterialReactTable,
    useMaterialReactTable,
    type MRT_ColumnDef, MRT_ToggleDensePaddingButton, MRT_ToggleFullScreenButton,
} from 'material-react-table'
import {fetchActualCarActivities} from "@/helpers/api";
import {MRT_ActualCarActivity} from "@/types/mrt";
import {formatDate} from "@/helpers/utils";
import TableTopBar from "@/app/ui/cars/actual-car-activities/TableTopBar";
import {Link} from "@mui/material"
import ACADispatchContext from "@/contexts/ACADispatchContext";
import {SearchContext} from "@/contexts/searchContext";

export default function ActualCarActivity() {
    const [activities, setActivities] = useState([] as MRT_ActualCarActivity[]);
    const {searchTerm} = useContext(SearchContext);


    useEffect(() => {
        fetchActualCarActivities()
            .then((data) => setActivities(data))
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
        muiTablePaperProps: ({table}) => ({
            style: {
                position: 'static',
                width: '100%',
                overflow: 'hidden'
            }
        }),
        muiTableHeadRowProps: ({table}) => ({
            style: {
                position: 'sticky'
            }
        }),
        muiBottomToolbarProps: ({table}) => ({
            style: {
                width: '100%',
                boxSizing: 'border-box'
            }
        }),
        muiTableContainerProps: {
            style: {width: '100%'}
        },
        renderTopToolbarCustomActions: ({table}) => <TableTopBar table={table}/>,
        renderToolbarInternalActions: ({table}) => (<></>),
        enableColumnResizing: true,
        enableGlobalFilterModes: false,
        enableFullScreenToggle: false,
        initialState: {
            isFullScreen: true
        }
    })

    useEffect(() => {
        if (table) {
            table.setGlobalFilter(searchTerm);

        }
    }, [searchTerm, table])

    return (
        <div style={{display: "flex", justifyContent: "center"}}>
            {/*<DrawerMenu />*/}
            <ACADispatchContext.Provider value={setActivities}>
                <MaterialReactTable table={table}/>
            </ACADispatchContext.Provider>
        </div>
    );
}
