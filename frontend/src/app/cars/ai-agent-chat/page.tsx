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
        setContents(prevContents => [...prevContents, {id: crypto.randomUUID(), role: 'user', content: message}]);
        setMessage("");
        const generator = sendMessageToAIBot(message);
        const assistantContent: Content = {id: crypto.randomUUID(), role: 'assistant', content: ""};
        setContents(prevContents => [...prevContents, assistantContent]);
        for await (const chunk of generator) {
            setContents(prevContents => 
                prevContents.map(item => item.id === assistantContent.id ? {...item, content: item.content + chunk} : item)
            );
            console.log(chunk);
        };
    }

    return <Box style={{display: "flex", flexDirection: "column"}}>
        <Box className="ai-agent-chat messages"> 
            <ul>
                {contents.map(content => {
                    return <li key={content.id}>{content.content}</li>
                })}    
            </ul>
        </Box>
        <FormControl fullWidth={true}>
            <FormRow style={{width: "100%", justifyContent: "normal"}}>
                <Input id="message" aria-describedby="message-input" fullWidth={true} onChange={handleMessageInput} value={message} />
                <Button onClick={handleSendMessage}>Відправити</Button>
            </FormRow>
        </FormControl>
    </Box>
}