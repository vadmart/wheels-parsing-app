'use client'

import {useMemo, useEffect, useState, useContext} from 'react';
import {useSearchParams} from "next/navigation";
import {
    MaterialReactTable,
    useMaterialReactTable,
    type MRT_ColumnDef, MRT_ToggleDensePaddingButton
} from 'material-react-table';
import {fetchActualCarActivities} from '@/helpers/api';
import {type MRT_ActualCarActivity} from '@/types/mrt';
import {formatDate, transformActivitiesToMRTRow} from '@/helpers/utils';
import TableTopBar from '@/app/ui/cars/actual-car-activities/TableTopBar';
import {Link} from '@mui/material';
import {SearchContext} from '@/contexts/searchContext';
import ACADispatchProvider from '@/contexts/ACADispatchContext';
import { ActualCarActivity } from '@/types/api';

export default function ActualCarActivityPage() {
    const [activities, setActivities] = useState([] as ActualCarActivity[]);
    const {searchTerm} = useContext(SearchContext);


    useEffect(() => {
        fetchActualCarActivities()
            .then((data) => setActivities(data))

        const eventSource = new EventSource(process.env.NEXT_PUBLIC_API_ORIGIN + '/check-remaining-requests');
        eventSource.addEventListener('createActivity', function (event) {
            const data = JSON.parse(event.data);
            if (!!data.map) {
                const trData = transformActivitiesToMRTRow(data)
                setActivities(prevVals => [...prevVals, ...trData].sort((actA, actB) => new Date(actA.fact_created_at).getDate() - new Date(actB.fact_created_at).getDate()));   
            }
        })
    }, []);

    const columns = useMemo<MRT_ColumnDef<ActualCarActivity>[]>(
        () => [
            {
                header: 'Ідентифікатор оголошення',
                accessorFn: aca => aca.announcement.external_announcement_id,
                id: 'announcement_id',
                Cell: ({ renderedCellValue, row }) => (
                    <Link href={row.original.announcement.announcement_page_url} target={"_blank"}>{renderedCellValue}</Link>
                )
            },
            {
                header: 'Бренд автомобіля',
                accessorKey: 'announcement.car.car_brand_name'
            },
            {
                header: 'Модель автомобіля',
                accessorKey: 'announcement.car.car_model_name'
            },
            {
                header: 'Рік випуску автомобіля',
                accessorKey: 'announcement.car.year_of_issue'
            },
            {
                header: 'Статус',
                accessorFn: aca => (aca.announcement.is_new) ? 'Новий' : 'Вживаний'
            },
            {
                header: 'Діапазон радіусів дисків',
                accessorFn: (aca) => (!!aca.announcement.car.wheel_radii_range) ? 
                `${aca.announcement.car.wheel_radii_range.wheel_min_radius} - ${aca.announcement.car.wheel_radii_range.wheel_max_radius}` : '-',
                id: 'wheels_radiuses_range'
            },
            {
                header: 'Діапазон вильотів дисків',
                accessorFn: (aca) => (!!aca.announcement.car.wheel_ets_range) ? 
                `${aca.announcement.car.wheel_ets_range.wheel_min_et} - ${aca.announcement.car.wheel_ets_range.wheel_max_et}` : '-',
                id: 'wheels_et_range'
            },
            {
                header: 'Діапазон ширин дисків',
                accessorFn: (aca) => (!!aca.announcement.car.wheel_widths_range) ? 
                `${aca.announcement.car.wheel_widths_range.wheel_min_width} - ${aca.announcement.car.wheel_widths_range.wheel_max_width}` : '-',
                id: 'wheels_widths_range'
            },
            {
                header: 'Розготівля автомобіля',
                accessorKey: 'announcement.car.wheel_pcd'
            },
            {
                header: 'Пробіг',
                accessorFn: (aca) => (!!aca.announcement.car_race) ? aca.announcement.car_race * 1000 : "-",
                id: 'race'
            },
            {
                header: 'Дата створення оголошення',
                accessorFn: (aca) => new Date(aca.announcement.announcement_created_at),
                id: 'announcement_created_at',
                Cell: ({cell}) => formatDate(cell.getValue<Date>())
            },
            {
                header: 'Кількість переглядів оголошення',
                accessorKey: 'views_amount'
            },
            {
                header: 'Кількість додавань до "Обраного" оголошення',
                accessorKey: 'favorites_amount'
            },
            // {
            //     header: 'Відношення "Обране / перегляди"',
            //     accessorFn: (activity) => (activity.views_amount !== 0) ? (activity.favorites_amount / activity.views_amount).toFixed(2) : "-",
            //     id: 'favorites_/_views'
            // },
            {
                header: 'Ціна',
                accessorKey: 'price'
            },
            {
                header: 'Дата створення факту',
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
        renderToolbarInternalActions: ({table}) => (
            <MRT_ToggleDensePaddingButton table={table}></MRT_ToggleDensePaddingButton>
        ),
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
            <ACADispatchProvider value={setActivities}>
                <MaterialReactTable table={table}/>
            </ACADispatchProvider>
        </div>
    );
}
