import "../styles/recommendation.css";

function RecommendationPanel({ trafficData }) {

    if (!trafficData) return null;

    const recommendations = [];

    if (trafficData.congestion === "High") {

        recommendations.push(
            "🚦 Heavy congestion detected. Increase green signal duration."
        );

    }

    if (trafficData.average_speed < 20) {

        recommendations.push(
            "🐢 Average speed is very low. Investigate traffic bottlenecks."
        );

    }

    if (trafficData.vehicle_count > 40) {

        recommendations.push(
            "🚗 High traffic volume detected. Give green light priority."
        );

    }

    if (recommendations.length === 0) {

        recommendations.push(
            "✅ Traffic conditions are normal."
        );

    }

    return (

        <div className="recommendation-panel">

            <h2>AI Recommendations</h2>

            <ul>

                {recommendations.map((item, index) => (

                    <li key={index}>{item}</li>

                ))}

            </ul>

        </div>

    );

}

export default RecommendationPanel;