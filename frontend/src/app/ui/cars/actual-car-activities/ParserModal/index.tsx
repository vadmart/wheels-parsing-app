'use client'
import React, {useEffect, useState, useContext} from "react";
import {
    Modal,
    Button,
    Box,
    Typography
} from "@mui/material";
import AssignmentIcon from "@mui/icons-material/Assignment";
import {Brand} from "@/types/api";
import {fetchCarsModels} from "@/helpers/api";
import styles from './style.module.css';
import Incrementor from "./Incrementor";
import CarsModelsContext from "@/contexts/CarsModelsContext";
import ParserForm from "./ParserForm";
import { FormGrid, FormRow, FormColumn } from "./Form";


export default function ParserModal() {
    const [open, setOpen] = useState<boolean>(false);
    const [carsModels, setCarsModels] = useState<Brand[]>([]);
    const [componentsAmount, setComponentsAmount] = useState(1);
    const [info, setInfo] = useState('');
    const handleOpen = () => setOpen(true);
    const handleClose = () => setOpen(false);

    const handleAddComponent = (event: React.MouseEvent<HTMLButtonElement>) => {
        setComponentsAmount(componentsAmount + 1);
    }

    const handleRemoveComponent = (event: React.MouseEvent<HTMLButtonElement>) => {
        setComponentsAmount(componentsAmount - 1);
    }

    const handleParserStart = (carBrand: number, carModel?: number) => async () => {
        // const data = await startParser(carBrand, startPage, endPage, carModel);
        // setInfo(data.detail);
    }

    useEffect(() => {
        fetchCarsModels().then((data) => {
            setCarsModels(data);
        })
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
                        <FormRow>
                            {[...Array(componentsAmount)].map((_, index) => {
                                
                                return (
                                    <FormColumn key={crypto.randomUUID()}>
                                        <ParserForm />
                                    </FormColumn>
                                )
                            })}
                            <FormColumn key={crypto.randomUUID()}>
                                <Incrementor componentsAmount={componentsAmount} 
                                             handlerAddComponent={handleAddComponent}
                                             handlerRemoveComponent={handleRemoveComponent}
                                             />
                            </FormColumn>
                        </FormRow>
                        <FormRow sx={{justifyContent: 'center'}}>
                            <Button>Запустити парсер</Button>
                            <Typography>{info}</Typography>
                        </FormRow>
                    </FormGrid>
                </Box>
            </Modal>
        </CarsModelsContext.Provider>
    )
}