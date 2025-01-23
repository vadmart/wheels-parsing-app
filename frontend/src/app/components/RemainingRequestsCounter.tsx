import {Box, Typography} from '@mui/material';
import {useState} from "react";

const style = {
    display: 'flex',
    justifyContent: 'center',
    alignItems: 'center'
}


export default function RemainingRequestsCounter() {
    const [remainingRequests, setRemainingRequests] = useState(0);

    return (
        <Box sx={style}>
            <Typography variant='button' component={'span'}>Кол-во оставшихся запросов: {remainingRequests}</Typography>
        </Box>
    )
}