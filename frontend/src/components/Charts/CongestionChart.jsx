import {
    LineChart,
    Line,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    ResponsiveContainer
} from "recharts";

function CongestionChart({ data }) {

    return (

        <div
            style={{
                background: "white",
                padding: "20px",
                borderRadius: "10px",
                marginTop: "20px"
            }}
        >

            <h2>Congestion Trend</h2>

            <ResponsiveContainer
                width="100%"
                height={300}
            >

                <LineChart data={data}>

                    <CartesianGrid strokeDasharray="3 3"/>

                    <XAxis
                        dataKey="time"
                        tick={false}
                    />

                    <YAxis
                        domain={[0,2]}
                        ticks={[0,1,2]}
                        tickFormatter={(value)=>{

                            if(value===0) return "Low";
                            if(value===1) return "Medium";
                            return "High";

                        }}
                    />

                    <Tooltip
                        formatter={(value)=>{

                            if(value===0) return "Low";
                            if(value===1) return "Medium";
                            return "High";

                        }}
                    />

                    <Line
                        type="monotone"
                        dataKey="congestion_value"
                        stroke="#ff5722"
                        strokeWidth={3}
                        dot={{r:4}}
                        isAnimationActive={false}
                    />

                </LineChart>

            </ResponsiveContainer>

        </div>

    );

}

export default CongestionChart;