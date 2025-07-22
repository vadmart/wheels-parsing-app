import {ActualCarActivity, Car, StatisticsInfo, WheelETsRange, WheelRadiiRange, WheelWidthsRange} from "@/types/api";

export type MRT_ActualCarActivity = Omit<ActualCarActivity, 'car'>
                                & Omit<Car, 'wheel_ets_range' | 'wheel_radii_range' | 'wheel_widths_range'>
                                & WheelETsRange
                                & WheelWidthsRange
                                & WheelRadiiRange

export type MRT_Statistics = StatisticsInfo;
