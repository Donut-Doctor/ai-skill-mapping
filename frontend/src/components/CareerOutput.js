const CareerOutput = ({ result }) => {
  if (!result) return null;

  return (
    <div>
      <h2>Model Predicted Role: {result.model_prediction}</h2>

      <h3>Top 5 Recommended Careers:</h3>
      <ul>
        {result.recommended_careers.map((career, index) => (
          <li key={index}>{career}</li>
        ))}
      </ul>
    </div>
  );
};

export default CareerOutput;