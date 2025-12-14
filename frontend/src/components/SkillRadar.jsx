export default function SkillForm({ skills, setSkills }) {
  const fields = [
    ["Programming_Score", "Programming Score"],
    ["Data_Analysis_Score", "Data Analysis Score"],
    ["Web_Development_Score", "Web Development Score"],
    ["Database_Management_Score", "Database Management Score"],
    ["Cloud_Computing_Score", "Cloud Computing Score"],
    ["Machine_Learning_Score", "Machine Learning Score"],
    ["Cybersecurity_Score", "Cybersecurity Score"],
    ["Written_Communication_Score", "Written Communication Score"],
    ["Verbal_Communication_Score", "Verbal Communication Score"],
    ["Presentation_Skills_Score", "Presentation Skills Score"],
    ["Problem_Solving_Score", "Problem Solving Score"],
  ];

  const handleChange = (key, value) => {
    if (value === "") value = 0;
    value = Number(value);
    if (value < 0 || value > 100) {
      alert("Score must be between 0 and 100");
      return;
    }
    setSkills({ ...skills, [key]: value });
  };

  return (
    <div className="section">
      <h2>Skill Assessment (0–100)</h2>
      <div className="grid">
        {fields.map(([key, label]) => (
          <div className="input-group" key={key}>
            <label>{label}</label>
            <input
              type="number"
              placeholder="0"
              value={skills[key] || ""}
              onChange={(e) => handleChange(key, e.target.value)}
            />
          </div>
        ))}
      </div>
    </div>
  );
}
