'use client'
import {useEffect, useState} from "react";
import {
    Modal,
    Button,
    Box,
    Typography,
    Select,
    MenuItem, InputLabel, SelectChangeEvent, FormControl, TextField
} from "@mui/material";
import AssignmentIcon from "@mui/icons-material/Assignment";
import {Grid} from "@mui/system";
import {styled} from '@mui/material/styles';
import {Brand} from "@/types/api";
import ParserNumberField from "@/app/ui/cars/actual-car-activities/ParserNumberField";
import {end} from "@popperjs/core";

const FormGrid = styled(Grid)(() => ({
    display: 'flex',
    flexDirection: 'column',
    rowGap: 20,
    margin: 20
}))

const FormRow = styled(Grid)(() => ({
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center'
}))

const style = {
    position: 'absolute',
    top: '50%',
    left: '50%',
    width: 400,
    transform: 'translate(-50%, -50%)',
    border: '2px solid #000',
    bgcolor: 'background.paper',
    p: 4,
}

export default function ParserModal() {
    const [open, setOpen] = useState<boolean>(false);
    const [carsModels, setCarsModels] = useState<Brand[]>([]);
    const [selectedBrandId, setSelectedBrandId] = useState<number>(0);
    const [selectedModelId, setSelectedModelId] = useState<number>(0);
    const [startPage, setStartPage] = useState<number>(0);
    const [endPage, setEndPage] = useState<number>(0);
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

    const handleSetStartPage = (value: number) => {
        if (value <= endPage) {
            setStartPage(value);
        }
    }

    const handleSetEndPage = (value: number) => {
        if (value >= startPage) {
            setEndPage(value);
        }
    }

    const handleParserStart = (carBrand: number, carModel?: number) => async () => {
        let address = `http://localhost:8000/start-parsing?brand=${carBrand}`;
        if (carModel) {
            address += `&model=${carModel}`;
        }
        if (startPage) {
            address += `&start=${startPage}`
        }
        if (endPage) {
            address += `&end=${endPage}`
        }
        const response = await fetch(address);
        const data = await response.json();
        console.log(data);
        setInfo(data.detail);
    }

    useEffect(() => {
        async function fetchCarsModels () {
            const response = await fetch(`http://localhost:8000/cars/brands-and-models`);
            const data = await response.json();
            setCarsModels(data);
        }
        fetchCarsModels();
    }, [setCarsModels])

    return (
        <div>
            <Button startIcon={<AssignmentIcon/>}
                    onClick={handleOpen}>
                Parse data
            </Button>
            <Modal open={open}
                   onClose={handleClose}
                   aria-labelledby={'modal-modal-title'}
            >
                <Box sx={style}>
                    <Typography id={'modal-modal-title'} variant='h6' component={'h2'}>Data Parsing Options</Typography>
                    <Grid spacing={3}>
                            <FormGrid>
                                <FormControl>
                                    <InputLabel id={'car-brand-select-label'} required>Бренд авто</InputLabel>
                                    <Select label={'Бренд'}
                                            labelId={'car-brand-select-label'}
                                            id={'car-brand-select'}
                                            value={selectedBrandId}
                                            onChange={handleSelectBrand}
                                    >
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
                                            value={selectedModelId}
                                            onChange={handleSelectModel}
                                    >
                                        {models && models.map(model => (
                                            <MenuItem value={model.value} key={model.value}>{model.name}</MenuItem>
                                        ))}
                                    </Select>
                                </FormControl>
                                <FormRow>
                                    <FormRow sx={{columnGap: 10}}>
                                        <ParserNumberField label={'Від'} onChange={handleSetStartPage} value={startPage} />
                                        <ParserNumberField label={'До'} onChange={handleSetEndPage} value={endPage} />
                                    </FormRow>
                                </FormRow>
                                <FormRow sx={{justifyContent: 'center'}}>
                                    <Button onClick={handleParserStart(selectedBrandId,
                                        selectedModelId)} >Запустити парсер</Button>
                                </FormRow>
                            </FormGrid>
                    </Grid>
                </Box>
            </Modal>
        </div>
    )
}