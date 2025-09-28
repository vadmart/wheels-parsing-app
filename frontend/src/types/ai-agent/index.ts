import { MIMEType } from "node:util"

export type ContentBase = {
    id: string,
    role: 'assistant' | 'user' | 'tool' | 'system',
    content: string
}

export type File = ContentBase & {
    role: 'file',
    filetype: 'application/pdf' | 'text/plain',
}

export type Content = File | ContentBase & {
    id: string,
    role: 'assistant' | 'user' | 'tool' | 'system',
    tool_name?: string
}

export type Message = Omit<Content, "id">
