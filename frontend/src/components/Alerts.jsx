import "../styles/alerts.css";

function Alerts({ alerts }) {

    return (

        <div className="alerts">

            <h2>Recent Alerts</h2>

            {
                alerts.length === 0 ?

                (

                    <ul>
                        <li>✅ No Active Alerts</li>
                    </ul>

                )

                :

                (

                    <ul>

                        {
                            alerts.map((alert, index) => (

                                <li key={index}>
                                    {alert}
                                </li>

                            ))
                        }

                    </ul>

                )

            }

        </div>

    );

}

export default Alerts;