import React from "react";

const ResultCard = ({ data }) => {
  return (
    <div className="result-card">
      <h3>{data.career}</h3>
      <p>Model Score: {data.model_probability}</p>
      <p>Interest Match: {data.interest_score}</p>
      <p className="final">Final Score: {data.final_score}</p>
    </div>
  );
};

export default ResultCard;