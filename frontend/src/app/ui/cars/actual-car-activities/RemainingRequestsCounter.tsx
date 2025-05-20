import {Box, Typography} from '@mui/material';
import {useState, useEffect} from "react";

const style = {
    display: 'flex',
    justifyContent: 'center',
    alignItems: 'center'
}


export default function RemainingRequestsCounter() {
    const [remainingRequests, setRemainingRequests] = useState(0);

    // useEffect(() => {
    //     const eventSource = new EventSource(process.env.NEXT_PUBLIC_API_ORIGIN + '/check-remaining-requests');
    //     eventSource.onmessage = function (event) {
    //         const data = JSON.parse(event.data);
    //         setRemainingRequests(data.remaining_reqs_amount);
    //     }

    //     return () => {
    //         eventSource.close();
    //     }
    // }, []);

    return (
        <Box sx={style}>
            <Typography variant='button' component={'span'}>Кількість запитів, що залишилися: {remainingRequests}</Typography>
        </Box>
    )
}