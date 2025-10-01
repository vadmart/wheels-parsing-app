import { MIMEType } from "node:util"

export type ContentBase = {
    id: string,
    role: 'assistant' | 'user' | 'tool' | 'system',
    content: string
};

export type FileContent = Omit<ContentBase, 'role'> & {
    role: 'file'
    filetype: 'application/pdf' | 'text/plain' | 'text/markdown',
    filename: string
};

export type Tool = ContentBase & {
    tool_name: string
};

export type Content = ContentBase | FileContent | Tool;

const content: FileContent = {id: '', content: '', role: 'file', filetype: 'application/pdf', filename: 'asdsa'}
