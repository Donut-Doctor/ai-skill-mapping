import React, { useState } from "react";
import InputForm from "../components/InputForm";
import ResultCard from "../components/ResultCard";
import SkillRadar from "../components/SkillRadar";
import CareerBar from "../components/CareerBar";

const Home = () => {
  const [results, setResults] = useState([]);
  const [skills, setSkills] = useState(null);

  return (
    <div className="page">
      <section className="hero">
        <h1>AI Skill Mapping</h1>
        <p>Cyberpunk Career Intelligence System</p>
      </section>

      <InputForm setResults={setResults} setSkills={setSkills} />

      {skills && (
        <section className="results">
          <h2>Skill Radar</h2>
          <SkillRadar skills={skills} />
        </section>
      )}

      {results.length > 0 && (
        <section className="results">
          <h2>Career Analysis</h2>
          <CareerBar results={results} />

          <div className="card-grid">
            {results.map((item, i) => (
              <ResultCard key={i} data={item} />
            ))}
          </div>
        </section>
      )}
    </div>
  );
};

export default Home;
