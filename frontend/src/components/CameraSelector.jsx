import "../styles/cameraSelector.css";

function CameraSelector({ selectedCamera, setSelectedCamera }) {

    const cameras = [

        "Camera 1",
        "Camera 2",
        "Camera 3",
        "Camera 4"

    ];

    return (

        <div className="camera-selector">

            <h2>📷 Cameras</h2>

            {

                cameras.map((camera) => (

                    <button

                        key={camera}

                        className={
                            selectedCamera === camera
                                ? "camera-btn active"
                                : "camera-btn"
                        }

                        onClick={() => setSelectedCamera(camera)}

                    >

                        {camera}

                    </button>

                ))

            }

        </div>

    );

}

export default CameraSelector;