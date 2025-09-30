'use client'

import { ChangeEvent, useState } from "react";
import { Box, Button, FormControl, Input } from "@mui/material";
import { Content } from "@/types/ai-agent";
import { FormRow } from "@/app/ui/cars/actual-car-activities/FormLayout";
import { sendMessageToAIBot } from "@/helpers/api";


export default function AiAgentChatPage() {
    const [contents, setContents] = useState<Content[]>([]);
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
        if (firstChunk.role === 'file') {
            firstChunk
        }
        setContents([...updatedContents, firstChunk]);
        for await (const chunk of generator) {
            setContents(prevContents => 
                prevContents.map(item => item.id === chunk.id ? {...item, content: item.content + chunk.content} : item)
            );
            console.log(chunk);
        };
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
                        {content.content}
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