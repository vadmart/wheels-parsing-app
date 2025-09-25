export type Content = {
    id: string,
    role: 'assistant' | 'user' | 'tool' | 'system',
    content: string,
    tool_name?: string
}

export type Message = Omit<Content, "id">