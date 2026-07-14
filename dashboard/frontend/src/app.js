import React,{
useEffect,
useState
}

from "react";

import Header from "./components/Header";

import Filters from "./components/Filters";

import PriceChart from "./components/PriceChart";

import EventTable from "./components/EventTable";

import{

getPrices,

getEvents,

getChangePoint

}

from "./services/api";

function App(){

const[
prices,
setPrices
]=useState([]);

const[
events,
setEvents
]=useState([]);

const[
filtered,
setFiltered
]=useState([]);

const[
category,
setCategory
]=useState("");

const[
changePoint,
setChangePoint
]=useState({});

useEffect(()=>{

loadData();

},[]);

const loadData=async()=>{

const p=await getPrices();

const e=await getEvents();

const c=await getChangePoint();

setPrices(p.data);

setEvents(e.data);

setFiltered(e.data);

setChangePoint(c.data);

};

const filterCategory=(value)=>{

setCategory(value);

if(value===""){

setFiltered(events);

}else{

setFiltered(

events.filter(

x=>x.Category===value

)

);

}

};

const categories=[

...new Set(

events.map(

x=>x.Category

)

)

];

return(

<div
style={{
padding:"20px"
}}
>

<Header/>

<h3>

Estimated Change Point

</h3>

<p>

{changePoint.estimated_change_point}

</p>

<Filters

categories={categories}

selected={category}

onChange={filterCategory}

/>

<PriceChart

data={prices}

/>

<h3>

Historical Events

</h3>

<EventTable

events={filtered}

/>

</div>

);

}

export default App;