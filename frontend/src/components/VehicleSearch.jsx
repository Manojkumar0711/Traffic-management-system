import { useState } from "react";
import "../styles/VehicleSearch.css";

function VehicleSearch() {

    const [plate, setPlate] = useState("");

    const [history, setHistory] = useState([]);

    const [message, setMessage] = useState("");

    const [loading, setLoading] = useState(false);


    const searchVehicle = async () => {

        if (!plate.trim()) {
            setMessage("Please enter a vehicle number");
            return;
        }

        setLoading(true);
        setMessage("");
        setHistory([]);

        try {

            const cleanPlate = plate.trim().toUpperCase();

            const response = await fetch(
                `http://127.0.0.1:8000/vehicle-history/${encodeURIComponent(cleanPlate)}`
            );

            if (!response.ok) {

                setMessage("Vehicle Not Found");

                return;
            }

            const data = await response.json();

            if (!data || data.length === 0) {

                setMessage("Vehicle Not Found");

                return;
            }

            setHistory(data);

        } catch (error) {

            console.error("Vehicle Search Error:", error);

            setMessage("Server Error");

        } finally {

            setLoading(false);
        }
    };


    return (

        <div className="vehicle-search">

            <h2>Vehicle Journey Search</h2>


            <div className="search-box">

                <input
                    type="text"
                    placeholder="Enter Plate Number"
                    value={plate}
                    onChange={(e) =>
                        setPlate(e.target.value.toUpperCase())
                    }
                    onKeyDown={(e) => {

                        if (e.key === "Enter") {
                            searchVehicle();
                        }

                    }}
                />

                <button
                    onClick={searchVehicle}
                    disabled={loading}
                >

                    {loading ? "Searching..." : "Search"}

                </button>

            </div>


            {message && (

                <p className="search-message">
                    {message}
                </p>

            )}


            {history.length > 0 && (

                <div className="vehicle-history">

                    <h3>
                        Vehicle: {history[0].plate_number}
                    </h3>


                    <p className="camera-count">

                        Cameras Visited:{" "}

                        <b>
                            {
                                [
                                    ...new Set(
                                        history.map(
                                            item => item.camera_id
                                        )
                                    )
                                ].length
                            }
                        </b>

                    </p>


                    <div className="camera-path">

                        {
                            [
                                ...new Map(
                                    history.map(item => [
                                        item.camera_id,
                                        item
                                    ])
                                ).values()
                            ].map((item, index) => (

                                <div
                                    className="camera-item"
                                    key={index}
                                >

                                    <div className="camera-number">

                                        {index + 1}

                                    </div>


                                    <div className="camera-info">

                                        <h4>
                                            {item.camera_id}
                                        </h4>

                                        <p>
                                            Vehicle Type:{" "}
                                            {item.vehicle_type}
                                        </p>

                                        <p>
                                            Speed:{" "}
                                            {item.speed != null
                                                ? `${Number(
                                                    item.speed
                                                ).toFixed(1)} km/h`
                                                : "N/A"
                                            }
                                        </p>

                                        <p>
                                            Detected At:{" "}
                                            {new Date(
                                                item.detected_at
                                            ).toLocaleString()}
                                        </p>

                                    </div>

                                </div>

                            ))
                        }

                    </div>

                </div>

            )}

        </div>
    );
}

export default VehicleSearch;