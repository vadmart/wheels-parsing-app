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
    wheel_pcd: string,
    race: number,
    announcement_created_at: string,
    car_page_url: string
}

export type ActualCarActivity = {
    favorites_amount: number,
    activity_id: number,
    car: Car,
    fact_created_at: string,
    views_amount: number,
    price: number
}

export type StatisticsInfo = {
    wheel_pcd: string,
    wheel_min_radius: number,
    wheel_max_radius: number,
    wheel_min_et: number,
    wheel_max_et: number,
    average_views: number
    max_views: number   
}

export type AnnouncementsAmountForBrand = {
    car_brand: string,
    is_new: string,
    announcements_amount: number
}