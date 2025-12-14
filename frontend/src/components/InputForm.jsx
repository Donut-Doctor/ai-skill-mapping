import React, { useState } from "react";
import axios from "axios";
import { useNavigate } from "react-router-dom";

const InputForm = () => {
  const navigate = useNavigate();

  const initialScores = {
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
  };

  const [scores, setScores] = useState(initialScores);
  const [interests, setInterests] = useState(["", "", "", "", ""]);
  const [error, setError] = useState("");

  const handleChange = (e) => {
    const value = e.target.value;
    if (value === "") {
      setScores({ ...scores, [e.target.name]: "" });
      return;
    }
    const num = Number(value);
    if (num < 0 || num > 100) {
      setError("Scores must be between 0 and 100");
      return;
    }
    setError("");
    setScores({ ...scores, [e.target.name]: num });
  };

  const submit = async () => {
    if (error) return;

    const payload = {
      ...Object.fromEntries(
        Object.entries(scores).map(([k, v]) => [k, v === "" ? 0 : v])
      ),
      interests,
    };

    const res = await axios.post("http://127.0.0.1:8000/predict", payload);
    navigate("/result", { state: res.data });
  };

  return (
    <div className="input-section">
      <h2>Skill Assessment</h2>

      {Object.keys(scores).map((k) => (
        <input
          key={k}
          name={k}
          type="number"
          placeholder="0"
          value={scores[k]}
          onChange={handleChange}
        />
      ))}

      <h3>Top Interests</h3>
      {interests.map((v, i) => (
        <input
          key={i}
          placeholder={`Interest ${i + 1}`}
          value={v}
          onChange={(e) => {
            const arr = [...interests];
            arr[i] = e.target.value;
            setInterests(arr);
          }}
        />
      ))}

      {error && <p className="error">{error}</p>}

      <button onClick={submit}>Analyze Career</button>
    </div>
  );
};

export default InputForm;
