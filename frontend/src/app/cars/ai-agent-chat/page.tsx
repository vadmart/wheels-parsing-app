'use client'

import React, {ChangeEvent, FormEventHandler, MouseEventHandler, useEffect, useRef, useState} from "react";
import { Box, Button, FormControl, Input, InputLabel, Typography } from "@mui/material";
import { Content, FileContent } from "@/types/ai-agent";
import "./Chat.css";
import { sendMessageToAIBot } from "@/helpers/api";
import Markdown from "react-markdown";
import remarkGfm from "remark-gfm";
import OllamaHostSelector from "@/app/ui/cars/actual-car-activities/OllamaHostSelector";
import Select from "@mui/material/Select";
import MenuItem from "@mui/material/MenuItem/MenuItem";


const TEST_DATA: Content[] = [
    {id: '1', role: 'user', content: 'Привет, как дела?'},
    {id: '2', role: 'assistant', content: 'Пока не родила. Что тебе нужно, мой друг?'},
    {id: '3', role: 'user', content: 'Расскажи историю'},
    {id: '4', role: 'assistant', content: `WebSocket и Server-Sent Events (SSE) — это оба протокола, которые позволяют серверу отправлять данные клиенту, но они отличаются по многим аспектам. Вот основные различия между ними:

1. Протокол
WebSocket — это двунаправленный протокол, основанный на TCP. Он использует специальный HTTP-запрос для установки соединения, после которого данные могут передаваться в обоих направлениях.
SSE — это односторонний протокол, основанный на HTTP. Он использует стандартные HTTP-запросы и позволяет серверу отправлять данные клиенту, но клиент не может отправлять данные обратно серверу.
2. Соединение
WebSocket устанавливает постоянное соединение между клиентом и сервером. Оно остается открытым до тех пор, пока не будет закрыто.
SSE использует HTTP-запрос, который может быть закрыт сервером в любой момент. Это делает его менее надежным для постоянной передачи данных, но более простым в реализации.
3. Типы сообщений
WebSocket поддерживает как текст, так и бинарные данные.
SSE работает только с текстовыми сообщениями, и каждое сообщение должно начинаться с события (event:), а затем содержать данные (data:).
4. Кэширование и прокси
WebSocket не поддерживает кэширование и не проходит через стандартные HTTP-прокси, что может вызывать проблемы в некоторых сетевых средах.
SSE может проходить через HTTP-прокси и кэширование, что делает его более совместимым с существующими сетевыми инфраструктурами.
5. Потоки данных
WebSocket позволяет передавать данные в обоих направлениях (клиент → сервер и сервер → клиент).
SSE позволяет только однонаправленную передачу данных (сервер → клиент).
6. Использование
WebSocket часто используется в приложениях, где требуется двухсторонняя коммуникация, например, в онлайн-играх, чатах, реального времени.
SSE обычно используется для уведомлений или обновлений, которые происходят на сервере, но клиент не должен отвечать, например, в системах уведомлений или обновлений статуса.
7. Сложность реализации
WebSocket требует более сложной реализации, особенно на серверной стороне.
SSE проще в реализации, так как он использует стандартные HTTP-механизмы.
8. Поддержка браузерами
Оба протокола поддерживаются современными браузерами, но SSE имеет более ограниченную поддержку в некоторых случаях.
Итог
| Характеристика         | WebSocket         | SSE               |
|------------------------|-------------------|-------------------|
| Соединение             | Двунаправленное   | Одностороннее     |
| Протокол               | TCP               | HTTP              |
| Поддержка бинарных данных | Да               | Нет               |
| Кэширование/Прокси     | Нет               | Да                |
| Двусторонняя коммуникация | Да               | Нет               |
| Сложность реализации   | Выше              | Ниже              |

Если тебе нужно выбрать между ними, учитывай, что WebSocket подходит для сложных, двухсторонних приложений, а SSE — для односторонних обновлений. `}
];


export default function AiAgentChatPage() {
    const [contents, setContents] = useState<Content[]>([]);
    const [message, setMessage] = useState<string>("");
    const [isLoading, setIsLoading] = useState<boolean>(false);
    const [host, setHost] = useState<string>("");
    const [models, setModels] = useState<Array<string>>([]);

    // Ref для контейнеру повідомлень
    const messagesEndRef = useRef<HTMLElement>(null);

    // Функція для плавної прокрутки донизу
    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    };

    // Прокручиваем вниз при появлении новых сообщений
    useEffect(() => {
        scrollToBottom();
    }, [contents]);

    async function handleMessageInput(ev: ChangeEvent<HTMLInputElement>) {
        setMessage(ev.target.value)
    }

    async function handleSendMessage() {
        const trimmedMessage = message.trim();
        if (!trimmedMessage) return;
        const content: Content = {id: crypto.randomUUID(), role: 'user', content: trimmedMessage};
        const updatedContents = [...contents, content];
        setContents([...updatedContents]);
        setMessage("");
        setIsLoading(true);
        const generator = sendMessageToAIBot(updatedContents);
        for await (const chunk of generator) {
            setIsLoading(false);
            if (chunk.role === 'file') {
                const buffer = Buffer.from(chunk.content, 'base64');
                const blob = new Blob([buffer]);
                const link = URL.createObjectURL(blob);
                const linkButton = document.createElement('a');
                linkButton.href = link;
                linkButton.download = chunk.filename;
                linkButton.click();
                URL.revokeObjectURL(link);
            } else {
                updatedContents.map((item, index, arr) => {
                    if (item.id === chunk.id) {
                        updatedContents[index] = {...item, content: item.content + chunk.content};
                        return
                    } else if (index === arr.length - 1) {
                        updatedContents.push(chunk);
                        return;
                    }
                    }
                )
                setContents([...updatedContents]);
                console.log(chunk);
            }
        }
    }

    const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSendMessage();
        }
    };

    const handleInputHost = (e: any) => {
        setHost(e.target.value)
    }

    const handleSetConnection = () => {

    }

    return <Box className="chat-container">
            <Box className="ollama-selector">
                <Box style={{display: "flex", width: "100%", justifyContent: 'center'}}>
                    <FormControl>
                        <InputLabel htmlFor="ollama-host-address">Ollama Host Address</InputLabel>
                        <Input id="ollama-host-address"
                               aria-describedby="ollama-host"
                               onInput={handleInputHost}
                               value={host}
                                rows={1}
                        />
                        <Button onClick={handleSetConnection}>Встановити зʼєднання</Button>
                    </FormControl>
                    <FormControl>
                        <InputLabel htmlFor="ollama-model-name">Choose model</InputLabel>
                        <Select variant={'filled'} id="oll'filledama-model-name" aria-describedby="ollama-host" name={"Ollama Model"}>
                            {models.map((value) => {
                                return <MenuItem value={value}>value</MenuItem>
                            })}
                        </Select>
                    </FormControl>
                </Box>
            </Box>
            <Box className="messages-area">
                {(contents.length === 0) ? 
                 <Box className={`empty-message`}>
                    <Typography>Почніть діалог із ШІ!</Typography>
                 </Box>
                : contents.map(content => (
                    <Box key={content.id} className={`message ${content.role}`}>
                        <Markdown remarkPlugins={[remarkGfm]}>
                            {content.content}
                        </Markdown>
                    </Box>
                ))}
                {isLoading && (
                    <Box className="message assistant">
                        <Box className="loading-dots">
                            <span></span>
                            <span></span>
                            <span></span>
                        </Box>
                    </Box>
                )}    
                <Box ref={messagesEndRef} />
            </Box>
            <Box className="input-area">
                <Input
                    id="message"
                    aria-describedby="message-input"
                    fullWidth={true}
                    onChange={handleMessageInput}
                    value={message}
                    onKeyDown={handleKeyDown}
                    rows={1}
                    />
                <Button onClick={handleSendMessage}
                    disabled={isLoading || !message.trim()}>Відправити
                </Button>
            </Box>
        </Box>
        
}