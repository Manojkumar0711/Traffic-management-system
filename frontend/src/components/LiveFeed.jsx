function LiveFeed({ selectedCamera }) {

    return (

        <div className="live-feed">

            <h2>{selectedCamera}</h2>

            <img
                key={selectedCamera}
                src={`http://127.0.0.1:8000/video-feed/${encodeURIComponent(selectedCamera)}`}
                alt="Traffic"
                className="video-box"
            />

        </div>

    );

}

export default LiveFeed;