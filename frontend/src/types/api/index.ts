export type WheelRadiiRange = {
    wheel_min_radius: number,
    wheel_max_radius: number
}

export type WheelETsRange = {
    wheel_min_et: number,
    wheel_max_et: number
}

export type WheelWidthsRange = {
    wheel_min_width: number,
    wheel_max_width: number
}

export type Car = {
    car_brand_name: string,
    car_model_name: string,
    year_of_issue: number,
    wheel_radii_range: WheelRadiiRange | null,
    wheel_ets_range: WheelETsRange | null,
    wheel_widths_range: WheelWidthsRange | null,
    wheel_pcd: string,
}

export type Announcement = {
    car: Car,
    is_new: boolean,
    car_race: number | null,
    announcement_created_at: Date,
    announcement_page_url: string,
    external_announcement_id: number
}

export type ActualCarActivity = {
    favorites_amount: number,
    activity_id: number,
    announcement: Announcement,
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

// export type CarModel = {
//     name: string,
//     value: number
// }

// export type CarBrand = {
//     name: string,
//     value: number,
//     models: CarModel[]
// }

export type CarModel = {
    car_model_name: string,
    auto_ria_id: string
}

export type CarBrand = {
    car_brand_name: string,
    cars_models: CarModel[],
    auto_ria_id: string
}   