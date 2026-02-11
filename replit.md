# CAPTCHA Solver

## Overview
This is a WebSocket-based CAPTCHA solver application that uses a CNN (Convolutional Neural Network) model in ONNX format to predict CAPTCHA text from images.

## Architecture
- **Backend**: Python Flask with Flask-SocketIO for WebSocket communication
- **ML Model**: ONNX-based character recognition model (`char_cnn_model.onnx`)
- **Image Processing**: OpenCV and PIL for image preprocessing

## How It Works
1. Client connects via WebSocket
2. Client sends a base64-encoded CAPTCHA image via the "predict" event
3. Server processes the image:
   - Converts GIF to static image if animated
   - Applies thresholding and morphological operations
   - Segments individual characters using contour detection
   - Predicts each character using the CNN model
4. Server emits the result back to the client

## API
- **HTTP GET /**: Health check endpoint
- **WebSocket Event "predict"**: Send `{"image": "base64_encoded_image"}` to get CAPTCHA prediction
- **WebSocket Event "result"**: Receives `{"text": "PREDICTED", "time": 0.123}` or `{"error": "message"}`

## Running
The application runs on port 5000 using eventlet for async WebSocket support.

## Dependencies
- Flask & Flask-SocketIO
- OpenCV (headless)
- ONNX Runtime
- NumPy
- Pillow
- Eventlet
