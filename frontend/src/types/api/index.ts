export type CarModel = {
    name: string,
    value: number
}

export type CarBrand = {
    name: string,
    value: number,
    models: CarModel[]
}