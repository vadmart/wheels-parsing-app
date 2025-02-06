import * as React from 'react';
import {NumberField} from '@base-ui-components/react/number-field'
import styles from "./ParserModal/style.module.css"
import {ChangeEvent} from "react";

export default function ParserNumberField(props: {label: string, value?: number, onChange?: (value: number) => void}) {

    const id = React.useId();
    return (
        <NumberField.Root id={id}
                          value={props.value}
                          onValueChange={props.onChange}
                          min={0}
                          className={styles.Field}
        >
            <NumberField.ScrubArea>
                <label htmlFor={id}>
                    {props.label}
                </label>
            </NumberField.ScrubArea>
            <NumberField.ScrubAreaCursor />
        <NumberField.Group className={styles.Group}>
            <NumberField.Decrement>-</NumberField.Decrement>
            <NumberField.Input />
            <NumberField.Increment>+</NumberField.Increment>
        </NumberField.Group>
        </NumberField.Root>
    )
}