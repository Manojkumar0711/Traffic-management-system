import "../styles/signalController.css";

function SignalController({ signalTimings }) {

    if (!signalTimings) {

        return null;

    }

    return (

        <div className="signal-controller">

            <h2>🚦 AI Traffic Signal Controller</h2>

            <div className="signal-grid">

                <div className="signal-card">
                    <h3>🟢 North</h3>
                    <p>{signalTimings.North} sec</p>
                </div>

                <div className="signal-card">
                    <h3>🟢 South</h3>
                    <p>{signalTimings.South} sec</p>
                </div>

                <div className="signal-card">
                    <h3>🟢 East</h3>
                    <p>{signalTimings.East} sec</p>
                </div>

                <div className="signal-card">
                    <h3>🟢 West</h3>
                    <p>{signalTimings.West} sec</p>
                </div>

            </div>

        </div>

    );

}

export default SignalController;