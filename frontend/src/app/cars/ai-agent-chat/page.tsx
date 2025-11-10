'use client'

import { ChangeEvent, useEffect, useRef, useState } from "react";
import { Box, Button, FormControl, Input, Typography } from "@mui/material";
import { Content, FileContent } from "@/types/ai-agent";
import "./Chat.css";
import { sendMessageToAIBot } from "@/helpers/api";


const TEST_DATA: Content[] = [
    {id: '1', role: 'user', content: 'Привет, как дела?'},
    {id: '2', role: 'assistant', content: 'Пока не родила. Что тебе нужно, мой друг?'},
    {id: '3', role: 'user', content: 'Расскажи историю'},
    {id: '4', role: 'assistant', content: `**Загадка в старинном замке**  

В тихом графстве, где даже ветер шепчет истории прошлоего, в старинном 
замке *Кардиналь* произошла загадочная кража. В подвале, где хранились 
артефакты, исчезла *Кристаллическая Маска* — древний артефакт, созданный в 
эпоху магических церемоний. Маска, по легендам, способна открыть двери в 
параллельные миры, но в действительности её ценность заключалась в её 
способности скрывать тайны.  

**Главный герой** — молодой детектив **Лукас Вейн**, приехавший в замок, 
чтобы помочь графу, чьё семейство владело замком вот уже три столетия. 
Лукас был известен своей интуицией и любовью к деталям, но в этот раз ему 
предстояло разобраться в краже, которая, как он быстро понял, не была 
простой.  

**Подозреваемые**:  
1. **Мария**, графиня, которая наследовала замок после смерти отца. Её 
глаза смотрели вдаль, будто она знала что-то, что не хотела говорить.  
2. **Томас**, старый лакей, который служил в замке больше ста лет. Его 
руки тряслись, когда он упоминал маску.  
3. **Альберт**, молодой учёный, приехавший из Парижа, чтобы изучить 
артефакты. Его багаж был полон странных инструментов.  
4. **Лиза**, дочь графа, которая утверждала, что маска — это символ её 
семьи, и её исчезновение — это шанс разобраться в прошлом.  

**Следы**:  
- В подвале оставалась запах неприятного химиката, который не мог быть 
частью старинного замка.  
- На стенах были найдены неизвестные символы, напоминавшие руны из старых 
рукописей.  
- Лукас заметил, что Лиза часто смотрела на маску, как будто она знала её 
тайну.  

**Поворот сюжета**:  
Пока Лукас разбирался в следах, он обнаружил, что маска не просто скрывала 
тайны — она *притягивала* их. В подвале, где она хранилась, оставалась 
тень, которая двигалась, когда не было людей. Однажды Лукас решил следить 
за тенью и обнаружил, что она ведёт к скрытой комнате в подвале, где 
хранились старые письма графа.  

В письмах он прочитал, что маска была создана для защиты замка от 
проклятия, которое преследовало семейство Кардиналов. Но проклятие было не 
врагом — это был *памятник* их прошлых ошибок. Маска не просто хранила 
тайны — она *помогала* тем, кто заслуживал их узнать.  

**Развязка**:  
Кража маски — это был *план*. Лиза, у которой была скрытая связь с 
прошлым, решила открыть тайну, чтобы спасти семью. Томас, в свою очередь, 
хотел использовать маску для своих экспериментов, а Альберт — для 
доказательства своей теории о магии.  

Лукас, разобрав все следы, понял, что маска не была украдена, а 
*отправлена*. Она ушла в другую реальность, где её можно было найти только 
тем, кто знал, как её найти. В итоге Лукас помог Лизе вернуть маску в 
замок, а графиня, в свою очередь, призналась, что её мотивы были не только 
личными — она хотела, чтобы семья оправдала свою историю.  

**Эпилог**:  
С тех пор в замке *Кардиналь* больше не было краж. Но иногда, когда ветер 
шепчет в старые стены, говорят, что маска всё ещё ждёт, кто будет готов 
раскрыть её тайну.  `}
];


export default function AiAgentChatPage() {
    const [contents, setContents] = useState<Content[]>([]);
    const [message, setMessage] = useState<string>("");
    const [isLoading, setIsLoading] = useState<boolean>(false);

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
        };
    }

    const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSendMessage();
        }
    };

    return <Box className="chat-container"> 
            <Box className="messages-area">
                {(contents.length === 0) ? 
                 <Box className={`empty-message`}>
                    <Typography>Почніть діалог із ШІ!</Typography>
                 </Box>
                : contents.map(content => (
                    <Box key={content.id} className={`message ${content.role}`}>
                        <p>{content.content}</p>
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