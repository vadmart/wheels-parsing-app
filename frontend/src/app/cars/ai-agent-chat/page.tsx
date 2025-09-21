'use client'

import { useState } from "react";
import { Box, Button, FormControl, Input } from "@mui/material";
import { Content } from "@/types/ai-agent";
import AutoAwesomeIcon from '@mui/icons-material/AutoAwesome';

export default function AiAgentChatPage() {
        const [contents, setContents] = useState<Content[]>([]);

    return <Box style={{display: "flex", alignItems: "end"}}>
        <Box className="ai-agent-chat messages"></Box>
        <Box className="ai-agent-chat toolbox">
            <FormControl>
                <Input />
            </FormControl>
        </Box>
    </Box>
}