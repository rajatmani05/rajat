export default function CarCard({ car }) {
  return (
    <div
      style={{
        padding: 20,
        borderRadius: 10,
        background: "#fff",
        width: 250,
        boxShadow: "0 0 10px rgba(0,0,0,0.1)",
      }}
    >
      <h3>{car.name}</h3>
      <p>Model: {car.model}</p>
      <p>Year: {car.year}</p>
      <p>Mileage: {car.mileage} km</p>
      <p>Status: {car.status}</p>
    </div>
  );
}
