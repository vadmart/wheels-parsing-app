export type WheelRadiusesRange = {
    wheel_min_radius: number,
    wheel_max_radius: number
}

export type WheelETRange = {
    wheel_min_et: number,
    wheel_max_et: number
}

export type WheelWidthRange = {
    wheel_min_width: number,
    wheel_max_width: number
}

export type Car = {
    car_id: number,
    car_brand: string,
    car_model: string,
    year_of_issue: number,
    is_new: boolean,
    wheel_radiuses_range: WheelRadiusesRange,
    wheel_et_range: WheelETRange,
    wheel_width_range: WheelWidthRange,
    // wheel_radiuses_range_id: number,
    // wheel_et_range_id: number,
    // wheel_width_range_id: number,
    wheel_pcd: string,
    race: number
}

export type ActualCarActivity = {
    favorites_amount: number,
    activity_id: number,
    car: Car,
    announcement_created_at: string,
    fact_created_at: string,
    views_amount: number
}