import React from "react";
import { useLocation } from "react-router-dom";
import { Bar } from "react-chartjs-2";
import "chart.js/auto";

const Result = () => {
  const { state } = useLocation();
  if (!state) return null;

  const labels = state.top5.map((c) => c.career);
  const finalScores = state.top5.map((c) => c.final_score);

  const data = {
    labels,
    datasets: [
      {
        label: "Final Score (%)",
        data: finalScores,
      },
    ],
  };

  const options = {
    scales: {
      y: { min: 0, max: 100 },
    },
  };

  return (
    <div className="analysis-section">
      <h1>Career Analysis</h1>

      <Bar data={data} options={options} />

      {state.top5.map((c, i) => (
        <div className="career-card" key={i}>
          <h3>{c.career}</h3>
          <p>Model Score: {c.model_score}%</p>
          <p>Interest Match: {c.interest_score}%</p>
          <p><b>Final Score: {c.final_score}%</b></p>
        </div>
      ))}
    </div>
  );
};

export default Result;
