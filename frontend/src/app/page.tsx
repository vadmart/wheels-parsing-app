"use client"

import {useMemo} from "react"
import { MaterialReactTable, useMaterialReactTable, type MRT_ColumnDef } from 'material-react-table'
import styles from "./page.module.css";
import {Mate} from "next/dist/compiled/@next/font/dist/google";

interface Person {
  name: string,
  age: number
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
