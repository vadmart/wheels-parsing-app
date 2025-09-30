import { MIMEType } from "node:util"

export type ContentBase = {
    id: string,
    role: 'assistant' | 'user' | 'tool' | 'system',
    content: string
};

export type File = Omit<ContentBase, 'role'> & {
    role: 'file'
    filetype: 'application/pdf' | 'text/plain',
    filename: string
};

export type Tool = ContentBase & {
    tool_name: string
};

export type Content = ContentBase | File | Tool;

const content: File = {id: '', content: '', role: 'file', filetype: 'application/pdf', filename: 'asdsa'}
