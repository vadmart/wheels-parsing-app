'use client'
import {useEffect, useState} from "react";
import {
    Modal,
    Button,
    Box,
    Typography,
    Select,
    MenuItem, InputLabel, SelectChangeEvent, FormControl
} from "@mui/material";
import AssignmentIcon from "@mui/icons-material/Assignment";
import {Grid} from "@mui/system";
import {styled} from '@mui/material/styles';
import {Brand} from "@/types/api";
import ParserNumberField from "@/app/ui/cars/actual-car-activities/ParserNumberField";
import {fetchCarsModels, startParser} from "@/helpers/api";
import styles from './style.module.css';

const FormColumn = styled(Grid)(() => ({
    display: 'flex',
    flexDirection: 'column',
    rowGap: 20,
}))

const FormGrid = styled(FormColumn)(() => ({
    margin: 20
}))

const FormRow = styled(Grid)(() => ({
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center'
}))

export default function ParserModal() {
    const [open, setOpen] = useState<boolean>(false);
    const [carsModels, setCarsModels] = useState<Brand[]>([]);
    const [selectedBrandId, setSelectedBrandId] = useState<number>(0);
    const [selectedModelId, setSelectedModelId] = useState<number>(0);
    const [startPage, setStartPage] = useState<number>(1);
    const [endPage, setEndPage] = useState<number>(1);
    const models = carsModels.find(brand => brand.value === selectedBrandId)?.models;
    const [info, setInfo] = useState('');
    const handleOpen = () => setOpen(true);
    const handleClose = () => setOpen(false);

    const handleSelectBrand = (event: SelectChangeEvent) => {
        setSelectedBrandId(Number(event.target.value));
    }

    const handleSelectModel = (event: SelectChangeEvent) => {
        setSelectedModelId(Number(event.target.value));
    }

    const handleSetStartPage = (value: number | null) => {
        if (value && value <= endPage) {
            setStartPage(value);
        }
    }

    const handleSetEndPage = (value: number | null) => {
        if (value && value >= startPage) {
            setEndPage(value);
        }
    }

    const handleParserStart = (carBrand: number, carModel?: number) => async () => {
        const data = await startParser(carBrand, startPage, endPage, carModel);
        setInfo(data.detail);
    }

    useEffect(() => {
        fetchCarsModels().then((data) => {
            setCarsModels(data);
        })
    }, [])

    return (
        <div>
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
                    <Grid spacing={3}>
                            <FormGrid>
                                <FormColumn>
                                    <FormControl>
                                        <InputLabel id={'car-brand-select-label'}>Бренд авто</InputLabel>
                                        <Select label={'Бренд'}
                                                labelId={'car-brand-select-label'}
                                                id={'car-brand-select'}
                                                value={selectedBrandId.toString()}
                                                onChange={handleSelectBrand}
                                        >
                                            <MenuItem value={""} selected>Всі бренди</MenuItem>
                                            {carsModels.map(brand => (
                                                <MenuItem value={brand.value} key={brand.value}>{brand.name}</MenuItem>
                                            ))}
                                        </Select>
                                    </FormControl>
                                    <FormControl>
                                        <InputLabel id={'car-model-select-label'}>Модель авто</InputLabel>
                                        <Select label={'Модель авто'}
                                                labelId={'car-model-select-label'}
                                                id={'car-model-select'}
                                                value={selectedModelId.toString()}
                                                onChange={handleSelectModel}
                                        >
                                            {models && models.map(model => (
                                                <MenuItem value={model.value} key={model.value}>{model.name}</MenuItem>
                                            ))}
                                        </Select>
                                    </FormControl>
                                    <FormRow>
                                    <ParserNumberField label={'Початкова сторінка'} onChange={handleSetStartPage} value={startPage} />
                                    <ParserNumberField label={'Кінцева сторінка'}
                                                       onChange={handleSetEndPage}
                                                       value={endPage}
                                                       labelStyle={{textAlign: 'right'}}
                                    />
                                </FormRow>
                               </FormColumn>
                                <FormRow sx={{justifyContent: 'center'}}>
                                    <Button onClick={handleParserStart(selectedBrandId,
                                        selectedModelId)} >Запустити парсер</Button>
                                    <Typography>{info}</Typography>
                                </FormRow>
                            </FormGrid>
                    </Grid>
                </Box>
            </Modal>
        </div>
    )
}