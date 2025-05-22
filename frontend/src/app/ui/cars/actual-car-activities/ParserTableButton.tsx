import { Button, ButtonProps } from "@mui/material";
import React from "react";

const ButtonStyle: React.CSSProperties = {backgroundColor: 'transparent', 
                    border: 'none', 
                    color: 'red', 
                    boxSizing: 'content-box',
                textTransform: 'unset'};

function ParserTableButton(props: ButtonProps) {
    return <Button style={{...ButtonStyle, ...props.style}} {...props}>{props.children}</Button>
}
export default ParserTableButton;