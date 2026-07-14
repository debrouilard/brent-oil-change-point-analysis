export default function EventTable({

    events

}){

return(

<table
border="1"
cellPadding="6"
>

<thead>

<tr>

<th>Date</th>

<th>Event</th>

<th>Category</th>

</tr>

</thead>

<tbody>

{

events.map((event,index)=>(

<tr key={index}>

<td>

{event.Date}

</td>

<td>

{event.Event}

</td>

<td>

{event.Category}

</td>

</tr>

))

}

</tbody>

</table>

);

}