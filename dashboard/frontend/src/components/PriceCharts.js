import {

LineChart,

Line,

XAxis,

YAxis,

CartesianGrid,

Tooltip,

ResponsiveContainer

}

from "recharts";


export default function PriceChart({

    data

}){

return(

<div
style={{
width:"100%",
height:400
}}
>

<ResponsiveContainer>

<LineChart
data={data}
>

<CartesianGrid/>

<XAxis
dataKey="Date"
/>

<YAxis/>

<Tooltip/>

<Line

type="monotone"

dataKey="Price"

/>

</LineChart>

</ResponsiveContainer>

</div>

);

}