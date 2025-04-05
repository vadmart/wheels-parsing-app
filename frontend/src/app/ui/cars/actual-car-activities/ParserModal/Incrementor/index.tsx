import React from 'react';
import { Box, Button } from "@mui/material";


export default function Incrementor({componentsAmount, handlerAddComponent}: 
            {componentsAmount: number, handlerAddComponent: (e: React.MouseEvent<HTMLButtonElement>) => void}) {
    
                return (
        <Box style={{display: 'flex', flexDirection: 'column'}}>
            <Button onClick={handlerAddComponent}>+</Button>
            <Button disabled={componentsAmount <= 1}>-</Button>
        </Box>
    )
}