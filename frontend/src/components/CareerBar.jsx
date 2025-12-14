import { Bar } from "react-chartjs-2";
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Tooltip,
  Legend,
} from "chart.js";

ChartJS.register(CategoryScale, LinearScale, BarElement, Tooltip, Legend);

const CareerBar = ({ results }) => {
  const data = {
    labels: results.map((r) => r.career),
    datasets: [
      {
        label: "Final Score",
        data: results.map((r) => r.final_score),
        backgroundColor: "#22d3ee",
      },
    ],
  };

  return <Bar data={data} />;
};

export default CareerBar;