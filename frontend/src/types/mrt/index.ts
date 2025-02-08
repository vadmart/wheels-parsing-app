import {ActualCarActivity, Car, WheelETRange, WheelRadiusesRange, WheelWidthRange} from "@/types";

export type MRT_ActualCarActivity = Omit<ActualCarActivity, 'car'>
                                & Omit<Car, 'wheel_et_range' | 'wheel_radiuses_range' | 'wheel_width_range'>
                                & WheelETRange
                                & WheelWidthRange
                                & WheelRadiusesRange
