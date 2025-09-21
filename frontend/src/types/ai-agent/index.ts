export type Content = {
    id: string,
    role: 'assistant' | 'user' | 'tool',
    content: string
}