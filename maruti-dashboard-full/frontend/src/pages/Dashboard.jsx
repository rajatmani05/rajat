import { useEffect, useState } from "react";
import axios from "axios";
import CarCard from "../components/CarCard";
import Navbar from "../components/Navbar";

export default function Dashboard() {
  const [cars, setCars] = useState([]);

  useEffect(() => {
    axios.get("http://maruti-backend:8080/api/cars")
      .then((res) => setCars(res.data));
  }, []);

  return (
    <>
      <Navbar />
      <div style={{ padding: 20 }}>
        <h1>🚗 Maruti Cars Dashboard</h1>
        <div style={{ display: "flex", gap: 20, flexWrap: "wrap" }}>
          {cars.map((car) => (
            <CarCard key={car.id} car={car} />
          ))}
        </div>
      </div>
    </>
  );
}
