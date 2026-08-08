import { useState, useEffect } from "react";

import AlertHistory from "../components/AlertHistory";
import Navbar from "../components/Navbar";
import StatCard from "../components/StatCard";
import LiveFeed from "../components/LiveFeed";
import Alerts from "../components/Alerts";

import VehicleChart from "../components/Charts/VehicleChart";
import VehiclePieChart from "../components/Charts/VehiclePieChart";
import SpeedChart from "../components/Charts/SpeedChart";
import CongestionChart from "../components/Charts/CongestionChart";

import SignalController from "../components/SignalController";
import RecommendationPanel from "../components/RecommendationPanel";
import CameraSelector from "../components/CameraSelector";
import VehicleSearch from "../components/VehicleSearch";

import {
FaCar,
FaMotorcycle,
FaBus,
FaTruck,
FaRoad,
FaTachometerAlt
} from "react-icons/fa";

import "../styles/dashboard.css";

function Dashboard() {


// --------------------------------
// Traffic data for all cameras
// --------------------------------

const [trafficData, setTrafficData] = useState({});

// --------------------------------
// Chart data for all cameras
// --------------------------------

const [chartData, setChartData] = useState({});

// --------------------------------
// Currently selected camera
// --------------------------------

const [selectedCamera, setSelectedCamera] = useState("Camera 1");


// --------------------------------
// Current selected camera data
// --------------------------------

const currentTrafficData =
    trafficData[selectedCamera] || {};


// --------------------------------
// Current selected camera chart data
// --------------------------------

const currentChartData =
    chartData[selectedCamera] || [];


// --------------------------------
// WebSocket
// --------------------------------

useEffect(() => {

    const ws =
        new WebSocket("ws://127.0.0.1:8000/ws");


    ws.onopen = () => {

        console.log(
            "✅ Connected to Backend"
        );

    };


    ws.onmessage = (event) => {

        try {

            const data =
                JSON.parse(event.data);


            console.log(
                "Received:",
                data
            );


            const cameraId =
                data.camera_id;


            if (!cameraId) {

                console.log(
                    "⚠️ Data does not contain camera_id"
                );

                return;

            }


            // --------------------------------
            // Save data according to camera
            // --------------------------------

            setTrafficData((prev) => ({

                ...prev,

                [cameraId]: data

            }));


            // --------------------------------
            // Update chart data
            // --------------------------------

            setChartData((prev) => {

                const previousCameraData =
                    prev[cameraId] || [];


                const newPoint = {

                    time:
                        new Date()
                            .toLocaleTimeString(),

                    vehicle_count:
                        data.vehicle_count || 0,

                    average_speed:
                        data.average_speed || 0,

                    congestion_value:

                        data.congestion === "Low"
                            ? 0
                            : data.congestion === "Medium"
                            ? 1
                            : 2

                };


                const updated = [

                    ...previousCameraData,

                    newPoint

                ];


                // Keep latest 20 points

                if (updated.length > 20) {

                    updated.shift();

                }


                return {

                    ...prev,

                    [cameraId]: updated

                };

            });

        }

        catch (error) {

            console.error(
                "WebSocket data error:",
                error
            );

        }

    };


    ws.onerror = (error) => {

        console.error(
            "❌ WebSocket Error:",
            error
        );

    };


    ws.onclose = () => {

        console.log(
            "🔌 WebSocket Closed"
        );

    };


    return () => {

        ws.close();

    };


}, []);


// --------------------------------
// Waiting for AI data
// --------------------------------

if (!trafficData[selectedCamera]) {

    return (

        <>

            <Navbar />

            <CameraSelector
                selectedCamera={selectedCamera}
                setSelectedCamera={setSelectedCamera}
            />

            <LiveFeed
                selectedCamera={selectedCamera}
            />

            <h2>
                Waiting for {selectedCamera} AI data...
            </h2>

        </>

    );

}


// --------------------------------
// Dashboard
// --------------------------------

return (

    <div className="dashboard">


        <Navbar />


        {/* --------------------------------
            Camera Selector
        -------------------------------- */}

        <CameraSelector

            selectedCamera={selectedCamera}

            setSelectedCamera={setSelectedCamera}

        />


        {/* --------------------------------
            Live Camera Feed
        -------------------------------- */}

        <LiveFeed

            selectedCamera={selectedCamera}

        />


        {/* --------------------------------
            Current Camera Statistics
        -------------------------------- */}

        <div className="cards">


            <StatCard

                title="Vehicle Count"

                value={
                    currentTrafficData.vehicle_count || 0
                }

                icon={<FaCar />}

            />


            <StatCard

                title="Cars"

                value={
                    currentTrafficData.car_count || 0
                }

                icon={<FaCar />}

            />


            <StatCard

                title="Bikes"

                value={
                    currentTrafficData.bike_count || 0
                }

                icon={<FaMotorcycle />}

            />


            <StatCard

                title="Buses"

                value={
                    currentTrafficData.bus_count || 0
                }

                icon={<FaBus />}

            />


            <StatCard

                title="Trucks"

                value={
                    currentTrafficData.truck_count || 0
                }

                icon={<FaTruck />}

            />


            <StatCard

                title="Density"

                value={
                    currentTrafficData.density || 0
                }

                icon={<FaRoad />}

            />


            <StatCard

                title="Average Speed"

                value={
                    `${
                        currentTrafficData.average_speed || 0
                    } km/h`
                }

                icon={<FaTachometerAlt />}

            />


            <StatCard

                title="Congestion"

                value={
                    currentTrafficData.congestion || "Unknown"
                }

                icon="🚦"

            />

        </div>


        {/* --------------------------------
            Vehicle Chart
        -------------------------------- */}

        <VehicleChart

            data={currentChartData}

        />


        {/* --------------------------------
            Vehicle Pie Chart
        -------------------------------- */}

        <VehiclePieChart

            trafficData={currentTrafficData}

        />


        {/* --------------------------------
            Speed Chart
        -------------------------------- */}

        <SpeedChart

            data={currentChartData}

        />


        {/* --------------------------------
            Congestion Chart
        -------------------------------- */}

        <CongestionChart

            data={currentChartData}

        />


        {/* --------------------------------
            AI Recommendation
        -------------------------------- */}

        <RecommendationPanel

            trafficData={currentTrafficData}

        />


        {/* --------------------------------
            Traffic Signal
        -------------------------------- */}

        <SignalController

            signalTimings={
                currentTrafficData.signal_timings || {}
            }

        />


        {/* --------------------------------
            Current Alerts
        -------------------------------- */}

        <Alerts

            alerts={
                currentTrafficData.alerts || []
            }

        />


        {/* --------------------------------
            Alert History
        -------------------------------- */}

        <AlertHistory

            selectedCamera={selectedCamera}

        />


        {/* --------------------------------
            Vehicle Search
        -------------------------------- */}

        <VehicleSearch

            selectedCamera={selectedCamera}

        />


    </div>

);


}

export default Dashboard;
