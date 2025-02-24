"use server"

import './globals.css';
import {redirect} from "next/navigation";

export default async function Home() {
    redirect('/cars/actual-car-activities');
}