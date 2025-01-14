"use client"

import {useMemo, useEffect, useState} from "react"
import { MaterialReactTable, useMaterialReactTable, type MRT_ColumnDef } from 'material-react-table'
import styles from "./page.module.css";
import {Mate} from "next/dist/compiled/@next/font/dist/google";

interface Person {
  name: string,
  age: number
}

interface Car {
    car_brand: string,
    car_model: string,
    year_of_issue: number,
    is_new: boolean,
    wheel_radiuses_range_id: number,
    wheel_et_range_id: number,
    wheel_width_range_id: number,
    wheel_pcd: string,
    race: number
}

const data: Person[] = [
  {
    name: 'John', // key "name" matches `accessorKey` in ColumnDef down below
    age: 30, // key "age" matches `accessorKey` in ColumnDef down below
  },
  {
    name: 'Sara',
    age: 25,
  },
];


export default function Home() {
    const [cars, setCars] = useState([] as Car[]);

    useEffect(() => {
        async function fetchCars() {
            try {
                const response = await fetch("http://localhost:8000/cars");
                const data = await response.json() as Car[];
                setCars(data);
            } catch (e) {
                console.log(e);
            }
        }
        fetchCars();
    }, []);

  const columns = useMemo<MRT_ColumnDef<Person>[]>(
      () => [
        {
          header: 'Name',
          accessorKey: 'name',
          muiTableHeadCellProps: {style: {color: "green"}},
          enableHiding: false
        },
        {
          accessorFn: (originalRow) => parseInt(originalRow.age),
          id: 'age',
          header: 'Age'
        }
        ], []
  )

    const table = useMaterialReactTable({
        columns,
        data
    })

  return (
      <div className={styles.page}>
        <MaterialReactTable table={table} />
      </div>
  );
}
