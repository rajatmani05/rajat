import React, { useEffect, useState } from "react";

export default function App() {
  const [states, setStates] = useState([]);
  const [hospitals, setHospitals] = useState([]);
  const [diseases, setDiseases] = useState([]);
  const [patients, setPatients] = useState([]);
  const [filters, setFilters] = useState({ state: "", hospital: "", disease: "" });

  useEffect(() => {
    fetch("http://localhost:5001/states")
      .then(res => res.json())
      .then(setStates);
  }, []);

  const fetchHospitals = (state) => {
    fetch(`http://localhost:5001/hospitals?state=${state}`)
      .then(res => res.json())
      .then(setHospitals);
  };

  const fetchDiseases = (state, hospital) => {
    fetch(`http://localhost:5001/diseases?state=${state}&hospital=${hospital}`)
      .then(res => res.json())
      .then(setDiseases);
  };

  const fetchPatients = () => {
    const query = new URLSearchParams(filters).toString();
    fetch(`http://localhost:5001/patients?${query}`)
      .then(res => res.json())
      .then(setPatients);
  };

  const handleAddPatient = async (e) => {
    e.preventDefault();
    const form = e.target;
    const newPatient = {
      name: form.name.value,
      age: parseInt(form.age.value),
      mobile: form.mobile.value,
      state: form.state.value,
      address: form.address.value,
      disease: form.disease.value,
      hospital: form.hospital.value,
      total_bill: parseInt(form.total_bill.value),
      paid_bill: parseInt(form.paid_bill.value)
    };
    await fetch("http://localhost:5001/add_patient", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(newPatient)
    });
    fetchPatients();
    form.reset();
  };

  return (
    <div style={{ padding: "20px" }}>
      <h1>Patient Data Dashboard</h1>

      <form onSubmit={handleAddPatient}>
        <h3>Add New Patient</h3>
        <input name="name" placeholder="Name" required />
        <input name="age" placeholder="Age" type="number" required />
        <input name="mobile" placeholder="Mobile" required />
        <input name="state" placeholder="State" required />
        <input name="address" placeholder="City/Address" required />
        <input name="disease" placeholder="Disease" required />
        <input name="hospital" placeholder="Hospital" required />
        <input name="total_bill" placeholder="Total Bill" type="number" required />
        <input name="paid_bill" placeholder="Paid Bill" type="number" required />
        <button type="submit">Add Patient</button>
      </form>

      <h3>Filter Patients</h3>
      <select onChange={(e) => { setFilters({ ...filters, state: e.target.value }); fetchHospitals(e.target.value); }}>
        <option value="">All States</option>
        {states.map(s => <option key={s} value={s}>{s}</option>)}
      </select>

      <select onChange={(e) => { setFilters({ ...filters, hospital: e.target.value }); fetchDiseases(filters.state, e.target.value); }}>
        <option value="">All Hospitals</option>
        {hospitals.map(h => <option key={h} value={h}>{h}</option>)}
      </select>

      <select onChange={(e) => setFilters({ ...filters, disease: e.target.value })}>
        <option value="">All Diseases</option>
        {diseases.map(d => <option key={d} value={d}>{d}</option>)}
      </select>

      <button onClick={fetchPatients}>Search</button>

      <h3>Patient Table</h3>
      <table border="1" cellPadding="5">
        <thead>
          <tr>
            <th>Name</th>
            <th>Age</th>
            <th>Hospital</th>
            <th>Disease</th>
            <th>Total Bill</th>
            <th>Paid</th>
            <th>Pending</th>
          </tr>
        </thead>
        <tbody>
          {patients.map(p => (
            <tr key={p._id}>
              <td>{p.name}</td>
              <td>{p.age}</td>
              <td>{p.hospital}</td>
              <td>{p.disease}</td>
              <td>{p.total_bill}</td>
              <td>{p.paid_bill}</td>
              <td>{p.pending_bill}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
