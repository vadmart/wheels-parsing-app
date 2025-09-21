import {styled} from '@mui/material/styles';
import {Grid} from "@mui/system";


// export const FormColumn = styled(Grid)(() => ({
//     display: 'flex',
//     flexDirection: 'column',
//     rowGap: 20
// }))

// export const FormGrid = styled(FormColumn)(() => ({
//     margin: 20
// }))

// export const FormRow = styled(Grid)(() => ({
//     display: 'flex',
//     justifyContent: 'space-between',
//     alignItems: 'center'
// }))

export const FormGrid = styled(Grid)(() => ({
    display: 'flex',
    flexDirection: 'column',
    margin: 20,
    columnGap: 10
}))

export const FormColumn = styled(FormGrid)(() => ({
    rowGap: 20,
    margin: 0,
}))

export const FormRow = styled(FormGrid)(() => ({
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    margin: 0
}))