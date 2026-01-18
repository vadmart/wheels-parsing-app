export type ParserData = {
    brand_id: string,
    model_id: string,
    brand_name: string,
    model_name: string,
    duration?: number,
    start_page?: number | null,
    end_page?: number | null
};

export type ParserTaskInfo = {
    task_id: string,
    task_status: string
};

export type ParserTask = ParserData & ParserTaskInfo;