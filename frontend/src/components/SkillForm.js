import React, { useState } from "react";
import axios from "axios";

const SkillForm = ({ setResult }) => {
  const [form, setForm] = useState({
    Programming_Score: "",
    Data_Analysis_Score: "",
    Web_Development_Score: "",
    Database_Management_Score: "",
    Cloud_Computing_Score: "",
    Machine_Learning_Score: "",
    Cybersecurity_Score: "",
    Written_Communication_Score: "",
    Verbal_Communication_Score: "",
    Presentation_Skills_Score: "",
    Problem_Solving_Score: "",
    Interest_1: "",
    Interest_2: "",
    Interest_3: "",
    Interest_4: "",
    Interest_5: ""
  });

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    const res = await axios.post("http://127.0.0.1:5000/predict", form);
    setResult(res.data);
  };

  return (
    <form onSubmit={handleSubmit}>
      {Object.keys(form).map((key) => (
        <div key={key}>
          <label>{key.replace(/_/g, " ")}</label>
          <input
            type="text"
            name={key}
            value={form[key]}
            onChange={handleChange}
            required
          />
        </div>
      ))}
      <button type="submit">Predict Career</button>
    </form>
  );
};

export default SkillForm;