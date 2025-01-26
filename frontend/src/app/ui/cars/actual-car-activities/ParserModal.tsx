'use client'
import {useState} from "react";
import {
    Modal,
    Button,
    Box,
    Typography,
    Input,
    TextField,
    FormLabel,
    OutlinedInput,
    FormHelperText
} from "@mui/material";
import AssignmentIcon from "@mui/icons-material/Assignment";
import {Grid} from "@mui/system";
import {styled} from '@mui/material/styles';
import Form from "next/form";

const FormGrid = styled(Grid)(() => ({
    display: 'flex',
    flexDirection: 'column',
    rowGap: 10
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
    const [modelName, setModelName] = useState<string>('');
    const [brandName, setBrandName] = useState<string>('');
    const [info, setInfo] = useState<string>('');
    const [isError, setIsError] = useState<boolean>(false);
    const handleOpen = () => setOpen(true);
    const handleClose = () => setOpen(false);

    const handleParserStart = (carBrand: string, carModel?: string) => async () => {
        let address = `http://localhost:8000/start-parsing?brand=${carBrand}`;
        if (carModel) {
            address += `&model=${carModel}`;
        }
        const response = await fetch(address);
        const data = await response.json();
        if (!response.ok) {
            setIsError(true)
        } else {
            setIsError(false);
        }
        setInfo(data.detail);
    }

    return (
        <div>
            <Button startIcon={<AssignmentIcon />}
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
                            <FormRow>
                                <FormLabel htmlFor={'car-brand'} required>Бренд авто</FormLabel>
                                <TextField id={'car-brand'}
                                               type={'name'}
                                               name={'car-brand'}
                                               required
                                               size='small'
                                               value={modelName}
                                               onChange={(event) => setModelName(event.target.value)}
                                               error={isError}
                                               helperText={info}
                                />
                            </FormRow>
                            <FormRow>
                                <FormLabel htmlFor={'car-model'} required>Модель авто</FormLabel>
                                <TextField id={'car-model'}
                                               type={'name'}
                                               name={'car-model'}
                                               required
                                               size='small'
                                               value={brandName}
                                               onChange={(event) => setBrandName(event.target.value)}
                                               error={isError}
                                               helperText={info}
                                />
                            </FormRow>
                            <FormRow sx={{justifyContent: 'center'}}>
                                <Button onClick={handleParserStart(modelName, brandName)}>Запустити парсер</Button>
                            </FormRow>
                        </FormGrid>
                    </Grid>
                </Box>
            </Modal>
        </div>
    )
}