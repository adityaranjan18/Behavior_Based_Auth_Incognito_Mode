import sys
import os

# Add the app's inner folder to Python's path
sys.path.append(os.path.join(os.path.dirname(__file__), "Behavior_based_Auth"))

from app import create_app

if __name__ == "__main__":
    app, socketio = create_app()
    # Start the Flask-SocketIO server
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)
