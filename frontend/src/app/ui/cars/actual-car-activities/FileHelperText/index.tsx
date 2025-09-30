import { Box } from "@mui/material"

const FileHelperContainerStyle = {
    display: "flex",
    justifyContent: "center"
}

export default function FileHelperText() {
    return <Box sx={FileHelperContainerStyle}>
        <i>*асистент згенерував файл*</i>
    </Box>
}