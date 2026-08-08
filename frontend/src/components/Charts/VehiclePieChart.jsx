import {
    PieChart,
    Pie,
    Cell,
    Tooltip,
    Legend,
    ResponsiveContainer
} from "recharts";

const COLORS = [
    "#1976d2",
    "#43a047",
    "#fb8c00",
    "#e53935"
];

function VehiclePieChart({ trafficData }) {

    if (!trafficData) return null;

    const data = [

        {
            name: "Cars",
            value: trafficData.car_count
        },

        {
            name: "Bikes",
            value: trafficData.bike_count
        },

        {
            name: "Buses",
            value: trafficData.bus_count
        },

        {
            name: "Trucks",
            value: trafficData.truck_count
        }

    ];

    return (

        <div
            style={{
                background: "white",
                padding: "20px",
                borderRadius: "10px",
                marginTop: "20px"
            }}
        >

            <h2>Vehicle Distribution</h2>

            <ResponsiveContainer
                width="100%"
                height={350}
            >

                <PieChart>

                    <Pie
                        data={data}
                        dataKey="value"
                        nameKey="name"
                        outerRadius={120}
                        label
                    >

                        {data.map((entry, index) => (

                            <Cell
                                key={index}
                                fill={COLORS[index]}
                            />

                        ))}

                    </Pie>

                    <Tooltip />

                    <Legend />

                </PieChart>

            </ResponsiveContainer>

        </div>

    );

}

export default VehiclePieChart;