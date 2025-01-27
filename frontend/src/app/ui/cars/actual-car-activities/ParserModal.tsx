'use client'
import {useEffect, useState} from "react";
import {
    Modal,
    Button,
    Box,
    Typography,
    Select,
    TextField,
    FormLabel,
    MenuItem, InputLabel, SelectChangeEvent, FormControl
} from "@mui/material";
import AssignmentIcon from "@mui/icons-material/Assignment";
import {Grid} from "@mui/system";
import {styled} from '@mui/material/styles';
import Form from "next/form";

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
    const [carsModels, setCarsModels] = useState<object>({});
    const [selectedBrand, setSelectedBrand] = useState<string>('');
    const [selectedModel, setSelectedModel] = useState<string>('');
    const [info, setInfo] = useState('');
    const handleOpen = () => setOpen(true);
    const handleClose = () => setOpen(false);
    const brands = Object.keys(carsModels);
    const models = selectedBrand && Object.keys(carsModels[selectedBrand].models);

    const handleSelectBrand = (event: SelectChangeEvent) => {
        setSelectedBrand(event.target.value);
    }

    const handleSelectModel = (event: SelectChangeEvent) => {
        setSelectedModel(event.target.value);
    }

    const handleParserStart = (carBrand: string, carModel?: string) => async () => {
        let address = `http://localhost:8000/start-parsing?brand=${carBrand}`;
        if (carModel) {
            address += `&model=${carModel}`;
        }
        const response = await fetch(address);
        const data = await response.json();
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
                                            value={selectedBrand}
                                            onChange={handleSelectBrand}
                                    >
                                        {brands.map(brand => (
                                            <MenuItem value={brand} key={carsModels[brand].id}>{brand}</MenuItem>
                                        ))}
                                    </Select>
                                </FormControl>
                                <FormControl>
                                    <InputLabel id={'car-model-select-label'}>Модель авто</InputLabel>
                                    <Select label={'Модель авто'}
                                            labelId={'car-model-select-label'}
                                            id={'car-model-select'}
                                            value={selectedModel}
                                            onChange={handleSelectModel}
                                    >
                                        {models && models.map(model => (
                                            <MenuItem value={model} key={carsModels[selectedBrand].models[model]}>{model}</MenuItem>
                                        ))}
                                    </Select>
                                </FormControl>
                                <FormRow sx={{justifyContent: 'center'}}>
                                    <Button onClick={handleParserStart(carsModels[selectedBrand]?.id,
                                        carsModels[selectedBrand]?.models[selectedModel])}>Запустити парсер</Button>
                                </FormRow>
                            </FormGrid>
                        }
                    </Grid>
                </Box>
            </Modal>
        </div>
    )
}