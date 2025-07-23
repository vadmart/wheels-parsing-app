export type ParserData = {
    brand_id: string,
    model_id: string,
    brand_name: string,
    model_name: string,
    start_page?: number,
    end_page?: number
};

export type ParserTaskInfo = {
    task_id: string,
    task_status: string
};

export type ParserTask = ParserData & ParserTaskInfo;