import {
    AreaChart,
    Area,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    ResponsiveContainer
} from "recharts";

function SpeedChart({ data }) {

    return (

        <div
            style={{
                background: "white",
                padding: "20px",
                borderRadius: "10px",
                marginTop: "20px"
            }}
        >

            <h2>Average Speed</h2>

            <ResponsiveContainer
                width="100%"
                height={300}
            >

                <AreaChart data={data}>

                    <CartesianGrid strokeDasharray="3 3"/>

                    <XAxis dataKey="time"/>

                    <YAxis/>

                    <Tooltip/>

                    <Area
                        type="monotone"
                        dataKey="average_speed"
                        stroke="#43a047"
                        fill="#43a047"
                        fillOpacity={0.3}
                        isAnimationActive={false}
                    />

                </AreaChart>

            </ResponsiveContainer>

        </div>

    );

}

export default SpeedChart;