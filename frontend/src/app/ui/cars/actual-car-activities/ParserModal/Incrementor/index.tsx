import React from 'react';
import { Box, Button } from "@mui/material";


export default function Incrementor({componentsAmount, handlerAddComponent, handlerRemoveComponent}: 
            {componentsAmount?: number, handlerAddComponent: (e: React.MouseEvent<HTMLButtonElement>) => void, 
                handlerRemoveComponent: (e: React.MouseEvent<HTMLButtonElement>) => void}) {
                return (
        <Box style={{display: 'flex', flexDirection: 'column'}}>
            <Button onClick={handlerAddComponent} disabled={!componentsAmount || componentsAmount >= 5}>+</Button>
            <Button onClick={handlerRemoveComponent} disabled={!componentsAmount || componentsAmount <= 1}>-</Button>
        </Box>
    )
}