import { useEffect, useState } from "react";
import API from "../services/api";

import "../styles/alertHistory.css";

function AlertHistory({ selectedCamera }) {

    const [alerts, setAlerts] = useState([]);
    const [filter, setFilter] = useState("ALL");

    useEffect(() => {

        fetchAlerts();

        const interval = setInterval(fetchAlerts, 1000);

        return () => clearInterval(interval);

    }, [selectedCamera]);

    const fetchAlerts = async () => {

        try {

            const response = await API.get(`/alerts/${selectedCamera}`);

            setAlerts(response.data);

        }

        catch (error) {

            console.log(error);

        }

    };

    const clearHistory = async () => {

        const confirmDelete = window.confirm(
            "Are you sure you want to clear all alert history?"
        );

        if (!confirmDelete) return;

        try {

            await API.delete("/alerts");

            fetchAlerts();

        }

        catch (error) {

            console.log(error);

        }

    };





    return (

        <div className="alert-history">

            <h2>Alert History</h2>

            <div className="filter-bar">

                <label>Filter :</label>

                <select
                    value={filter}
                    onChange={(e) => setFilter(e.target.value)}
                >

                    <option value="ALL">All</option>

                    <option value="OVERSPEED">Overspeed</option>

                    <option value="STOPPED">Stopped</option>

                    <option value="CONGESTION">Congestion</option>

                    <option value="HIGH_DENSITY">High Density</option>

                    <option value="WRONG_WAY">Wrong Way</option>

                </select>

            <button
                className="clear-btn"
                onClick={clearHistory}
            >
                Clear History
            </button>


            </div>

            <table>

                <thead>

                    <tr>

                        <th>Time</th>

                        <th>Type</th>

                        <th>Message</th>

                    </tr>

                </thead>

                <tbody>

                    {alerts
                        .filter(
                            (alert) =>
                                filter === "ALL" ||
                                alert.alert_type === filter
                        )
                        .map((alert) => {

                        console.log(alert);

                        return (


                        <tr key={alert.id}>

                            <td>

                                {new Date(
                                    alert.created_at
                                ).toLocaleTimeString()}

                            </td>

                            <td>
                                <span className={`type ${alert.alert_type}`}>

                                    {alert.alert_type}

                                </span>
                            </td>

                            <td>{alert.message}</td>

                        </tr>
                         );
                    })}

                </tbody>


            


            </table>

        </div>

    );

}

export default AlertHistory;