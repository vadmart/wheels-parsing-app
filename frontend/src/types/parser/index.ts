export type ParserData = {
    brand_id: number,
    model_id: number,
    start_page?: number,
    end_page?: number
}

export type ParserTask = {
    car_brand: string,
    car_model: string,
    start_page?: number
    end_page?: number
}