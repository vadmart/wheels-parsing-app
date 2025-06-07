'use client'
import React, {useEffect, useState, useContext, useMemo} from "react";
import {
    Modal,
    Button,
    Box,
    Typography
} from "@mui/material";
import {
    MaterialReactTable,
    useMaterialReactTable,
    type MRT_ColumnDef
} from 'material-react-table'
import AssignmentIcon from "@mui/icons-material/Assignment";
import {CarBrand} from "@/types/api";
import {fetchCarsModels, startParser, stopTask} from "@/helpers/api";
import styles from './style.module.css';
import Incrementor from "./Incrementor";
import CarsModelsContext from "@/contexts/CarsModelsContext";
import ParserForm from "./ParserForm";
import { FormGrid, FormRow, FormColumn } from "./Form";
import { ParserDataContext } from "@/contexts/ParserDataContext";
import { ParserTask, ParserTaskInfo } from "@/types/parser";
import ParserTableButton from "../ParserTableButton";


export default function ParserModal() {
    const parsersData = useContext(ParserDataContext);
    const [open, setOpen] = useState<boolean>(false);
    const [carsModels, setCarsModels] = useState<CarBrand[]>([]);
    const [runningTasks, setRunningTasks] = useState<ParserTask[]>([]);
    const [componentsAmount, setComponentsAmount] = useState(1);
    const [error, setError] = useState('');
    const handleOpen = () => setOpen(true);
    const handleClose = () => setOpen(false);

    const handleAddComponent = (event: React.MouseEvent<HTMLButtonElement>) => {
        setComponentsAmount(componentsAmount + 1);
    }

    const handleStopTask = (task_id: string) => {
        // stopTask()
    }

    const handleRemoveComponent = (event: React.MouseEvent<HTMLButtonElement>) => {
        setComponentsAmount(componentsAmount - 1);
    }

    const handleRemoveTask = (taskId: string) => {
        setRunningTasks((tasks) => {
            return tasks.filter(tsk => tsk.task_id !== taskId);
        })
    }

    const handleParserStart = async () => {
        console.log('Handle parser start :>> ', JSON.stringify(parsersData?.current));
        try {
            const data = await startParser(parsersData?.current!);
            setRunningTasks(data);
        } catch (e) {
           setError(e as string);
           setTimeout(setError, 5000, '');
        }   
    }

    const columns = useMemo<MRT_ColumnDef<ParserTask>[]>(() => [
        {
            header: 'Бренд',
            accessorKey: 'brand_name'
        },
        {
            header: 'Модель',
            accessorKey: 'model_name'
        },
        {
            header: 'Початкова сторінка',
            accessorKey: 'start_page'
        },
        {
            header: 'Кінцева сторінка',
            accessorKey: 'end_page'
        },
        {
            header: 'Статус',
            accessorKey: 'task_status'
        },
        {
            header: ' ',
            accessorKey: 'task_id',
            Cell: ({cell}) => {
                const taskId = cell.getValue<string>()
                return <Box>
                    <ParserTableButton onClick={() => {
                    handleRemoveTask(taskId);
                }}>Видалити задачу з переліку</ParserTableButton>
                <ParserTableButton onClick={() => {
                    stopTask(taskId);
                }}>Зупинити задачу</ParserTableButton>
                </Box>
            }
        }
    ], [])

    const parserTable = useMaterialReactTable({
        columns,
        data: runningTasks,
        enableTopToolbar: false,
        enableBottomToolbar: false,
        enableColumnActions: false,
        enableSorting: false,
        muiTableHeadCellProps: {
        }
    })

    useEffect(() => {
        fetchCarsModels().then((data) => {
            setCarsModels(data);
        })
    }, [])

    useEffect(() => {
        const eventSource = new EventSource(process.env.NEXT_PUBLIC_API_ORIGIN + '/check-remaining-requests');
        eventSource.addEventListener('onChangeTaskState', event => {
            const data: ParserTaskInfo = JSON.parse(event.data);
            setRunningTasks(tasks => {
                tasks.map((val) => {
                    if (val.task_id === data.task_id)
                        val.task_status = data.task_status;
                        return   
                    })
                return Array.from(tasks);
            })
            // const task = runningTasks.find(tsk => tsk.task_id);
            // if (task) {
            //     task.task_status = data.task_status;
            //     setRunningTasks(tasks => [task, ...tasks.filter(tsk => tsk.task_id !== task.task_id)]);
            // }
        })

        return () => {
            eventSource.close();
        }
    }, [])

    return (
        <CarsModelsContext.Provider value={carsModels}>
                <Button startIcon={<AssignmentIcon/>}
                        onClick={handleOpen}>
                    ЗПАРСИТИ ДАНІ
                </Button>
                <Modal open={open}
                    onClose={handleClose}
                    aria-labelledby={'modal-modal-title'}
                >
                    <Box className={styles.ParserBox}>
                        <Typography id={'modal-modal-title'}
                                    variant='h6'
                                    component={'h2'}
                                    align={'center'}
                        >Налаштування парсингу даних
                        </Typography>
                        <FormGrid>
                            <FormRow style={{justifyContent: 'center'}}>
                                {Array.from({length: componentsAmount}).map((_, index) => {
                                    return (
                                        <FormColumn key={index}>
                                            <ParserForm />
                                        </FormColumn>
                                    )
                                })}
                                <FormColumn>
                                    <Incrementor componentsAmount={componentsAmount} 
                                                handlerAddComponent={handleAddComponent}
                                                handlerRemoveComponent={handleRemoveComponent}
                                                />
                                </FormColumn>
                            </FormRow>
                            <FormRow sx={{justifyContent: 'center'}}>
                                <Button onClick={handleParserStart}>Запустити парсер</Button>
                            </FormRow>
                            <FormRow>
                                <MaterialReactTable table={parserTable} />
                            </FormRow>
                        </FormGrid>
                    </Box>
                </Modal>
        </CarsModelsContext.Provider>
    )
}