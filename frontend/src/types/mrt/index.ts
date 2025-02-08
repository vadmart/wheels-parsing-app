import {ActualCarActivity, Car, WheelETRange, WheelRadiusesRange, WheelWidthRange} from "@/types";

export type MRT_ActualCarActivity = Omit<ActualCarActivity, 'car'>
                                & Omit<Car, 'wheel_et_range' | 'wheel_radiuses_range' | 'wheel_width_range'>
                                & WheelETRange
                                & WheelWidthRange
                                & WheelRadiusesRange

export type Shortened_MRT_ActualCarActivity = MRT_ActualCarActivity