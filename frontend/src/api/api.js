import axios from "axios";

const submit = async () => {
  const payload = {
    Programming_Score: Number(programming) || 0,
    Data_Analysis_Score: Number(dataAnalysis) || 0,
    Web_Development_Score: Number(webDev) || 0,
    Database_Management_Score: Number(database) || 0,
    Cloud_Computing_Score: Number(cloud) || 0,
    Machine_Learning_Score: Number(machineLearning) || 0,
    Cybersecurity_Score: Number(cybersecurity) || 0,
    Written_Communication_Score: Number(written) || 0,
    Verbal_Communication_Score: Number(verbal) || 0,
    Presentation_Skills_Score: Number(presentation) || 0,
    Problem_Solving_Score: Number(problemSolving) || 0,
    interests: interests.filter(i => i.trim() !== "")
  };

  try {
    const res = await axios.post(
      "http://127.0.0.1:8000/predict",
      payload,
      { headers: { "Content-Type": "application/json" } }
    );
    console.log(res.data);
    setResult(res.data.top5);
  } catch (err) {
    console.error(err);
    alert("Backend connection failed or invalid input");
  }
};
