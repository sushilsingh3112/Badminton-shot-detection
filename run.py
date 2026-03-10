from app import create_app, socketio

app = create_app("config.DevelopmentConfig")

if __name__ == "__main__":
    print("Starting Badminton Shot Detection API...")
    print("REST API:  http://localhost:5000/api/detect/image")
    print("WebSocket: ws://localhost:5000  (event: 'frame')")
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)
