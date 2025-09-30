'use client'

import { ChangeEvent, useState } from "react";
import { Box, Button, FormControl, Input } from "@mui/material";
import { Content, FileContent } from "@/types/ai-agent";
import { FormRow } from "@/app/ui/cars/actual-car-activities/FormLayout";
import { sendMessageToAIBot } from "@/helpers/api";
import FileHelperText from "@/app/ui/cars/actual-car-activities/FileHelperText";

const TEST_FILE: FileContent = {id: crypto.randomUUID(), role: 'file', content: '0JLQsNC00Y7RiNC60LA=', filename: 'data.txt', filetype: 'text/plain'}

export default function AiAgentChatPage() {
    const [contents, setContents] = useState<Content[]>([TEST_FILE]);
    const [message, setMessage] = useState<string>("");

    async function handleMessageInput(ev: ChangeEvent<HTMLInputElement>) {
        setMessage(ev.target.value)
    }

    async function handleSendMessage() {
        const content: Content = {id: crypto.randomUUID(), role: 'user', content: message};
        const updatedContents = [...contents, content];
        setContents(updatedContents);
        setMessage("");
        const generator = sendMessageToAIBot(updatedContents);
        const firstChunk = (await generator.next()).value as Content;
        updatedContents.push(firstChunk);
        setContents([...updatedContents]);
        for await (const chunk of generator) {
            updatedContents.map((item, index, arr) => {
                if (item.id === chunk.id) {
                    updatedContents[index] = {...item, content: item.content + chunk.content};
                    return
                } else if (index === arr.length - 1) {
                    updatedContents.push(chunk);
                    return;
                }
            }
            );
            setContents([...updatedContents]);
            console.log(chunk);
        };
        const lastContent = updatedContents[updatedContents.length - 1];
        if (lastContent.role === 'file') {
            const buffer = Buffer.from(lastContent.content, 'base64');
            const blob = new Blob([buffer]);
            const link = URL.createObjectURL(blob);
            const linkButton = document.createElement('a');
            linkButton.href = link;
            linkButton.download = lastContent.filename;
            linkButton.click();
            URL.revokeObjectURL(link);
        }
    }

    return <Box style={{display: "flex", flexDirection: "column"}}>
        <Box className="message-container"> 
            <ul className="menu">
                {contents.map(content => {
                    return <li key={content.id} className="menu-item m-1">
                        <h3>
                            <i>
                                {(content.role === 'user') ? "Користувач: " 
                                : (content.role === 'assistant') && "Асистент: "}   
                            </i>
                            {
                                (content.role === 'file') ? <FileHelperText /> : content.content
                            } 
                        </h3>
                    </li>
                })}    
            </ul>
        </Box>
        <FormControl fullWidth={true} className="message-control">
            <FormRow style={{width: "100%", justifyContent: "normal"}}>
                <Input id="message" aria-describedby="message-input" fullWidth={true} onChange={handleMessageInput} value={message} />
                <Button onClick={handleSendMessage}>Відправити</Button>
            </FormRow>
        </FormControl>
    </Box>
}