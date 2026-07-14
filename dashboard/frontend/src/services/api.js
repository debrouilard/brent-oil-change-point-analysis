import axios from "axios";

const API = "http://127.0.0.1:5000/api";

export const getPrices = () =>
    axios.get(`${API}/prices`);

export const getEvents = () =>
    axios.get(`${API}/events`);

export const getChangePoint = () =>
    axios.get(`${API}/change-point`);