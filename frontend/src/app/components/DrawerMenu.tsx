import React, {useState} from "react";
import {Drawer, List, ListItem, ListItemIcon, ListItemButton, Button, Box} from "@mui/material";
import FileDownloadIcon from "@mui/icons-material/FileDownload";
import {CloseIcon} from "next/dist/client/components/react-dev-overlay/internal/icons/CloseIcon";


export default function DrawerMenu() {
    const [isOpened, setIsOpened] = useState(false);

    const toggleDrawer = (opened: boolean) => () => {
        setIsOpened(opened);
    }

    const DrawerList = (
        <Box role={'presentation'} onClick={toggleDrawer(false)}>
            {['Export All Data', 'Export Page Rows', 'Export Selected Rows'].map(val => (
                <ListItem>
                    <ListItem>
                        <ListItemButton
                            //export all data that is currently in the table (ignore pagination, sorting, filtering, etc.)
                            startIcon={<FileDownloadIcon/>}>
                            {val}
                        </ListItemButton>
                    </ListItem>
                </ListItem>
            ))}
        </Box>
    )

    return (
        <div>
            <Button onClick={toggleDrawer(true)}><CloseIcon /></Button>
            <Drawer open={isOpened} onClose={toggleDrawer(false)}>
                {DrawerList}
            </Drawer>
        </div>
    )

}
