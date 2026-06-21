import { useEffect, useState } from "react";
import axios from "axios";

export default function Dashboard() {

  const [data, setData] = useState({});

  useEffect(() => {

    const token = localStorage.getItem("token");

    axios.get(
      "http://127.0.0.1:8000/dashboard/",
      {
        headers: {
          Authorization: `Bearer ${token}`
        }
      }
    )
    .then((res) => {
      setData(res.data);
    });

  }, []);

  return (
    <div>
      <h1>Dashboard</h1>

      <h3>
        Patients: {data.total_patients}
      </h3>

      <h3>
        Doctors: {data.total_doctors}
      </h3>

      <h3>
        Appointments: {data.total_appointments}
      </h3>

      <h3>
        Medical Records: {data.total_medical_records}
      </h3>

    </div>
  );
}