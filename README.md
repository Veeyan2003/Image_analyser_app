# 🛡️ Enterprise Image Analyzer

A powerful Streamlit-based image analysis application powered by Azure AI Vision. Built for Assignment 3, this application demonstrates advanced image analysis capabilities including object detection, probabilistic uncertainty handling, and interactive visualizations.

## Features

- **Object Detection & Spatial Analysis**: Automatically detects and highlights objects in images with bounding boxes
- **Probabilistic Uncertainty Handling**: Configurable confidence threshold to filter detection results
- **Interactive Visualizations**: 
  - Real-time probability distribution charts using Plotly
  - Color-coded bounding boxes (green for high confidence, red for low confidence)
- **JSON Response Parsing**: View raw API responses for debugging and analysis
- **Dark Mode UI**: Professional dark-themed interface

## Prerequisites

- Python 3.8 or higher
- Azure AI Vision API credentials (endpoint and key)

## Installation

1. **Clone the repository** (or navigate to the project directory)

2. **Create a virtual environment** (if not already created):
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**:
   - On Windows:
     ```powershell
     .venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**:
   - Copy the `.env` file and add your Azure AI Vision credentials:
     ```
     AZURE_VISION_ENDPOINT=your_endpoint_here
     AZURE_VISION_KEY=your_key_here
     ```

## Usage

1. **Start the Streamlit application**:
   ```bash
   streamlit run app.py
   ```

2. **Open your browser**:
   - The app will automatically open at `http://localhost:8501`
   - If it doesn't, navigate to the URL shown in the terminal

3. **Upload an image**:
   - Click "Upload Binary Image Data" in the main interface
   - Select an image file (JPG, PNG, or JPEG format)

4. **Adjust settings**:
   - Use the sidebar slider to adjust the confidence threshold (0.0 to 1.0)
   - Lower thresholds show more detections (including uncertain ones)
   - Higher thresholds show only high-confidence detections

5. **View results**:
   - **Left Panel**: Annotated image with bounding boxes and probability distribution chart
   - **Right Panel**: Model confidence metrics, AI-generated description, and detected entities list
   - **Expandable Section**: View raw JSON response from Azure AI Vision API

## Project Structure

```
image-analyzer-app/
├── app.py              # Main Streamlit application
├── engine.py           # Azure Vision API client wrapper
├── utils.py            # Image processing utilities
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (not committed)
└── README.md          # This file
```

## Key Implementation Points

1. **Infrastructure Handling**: Uses environment variables for secure credential management
2. **JSON Parsing**: Extracts insights from complex Azure AI Vision API responses
3. **Probabilistic Decisions**: Filters objects based on confidence thresholds
4. **Uncertainty Handling**: Visual indicators (color-coded bounding boxes) for confidence levels

## Technologies Used

- **Streamlit**: Web application framework
- **Azure AI Vision**: Image analysis API
- **Pillow (PIL)**: Image processing
- **Plotly**: Interactive data visualization
- **python-dotenv**: Environment variable management



## Notes

- Ensure your Azure AI Vision API credentials are valid and have sufficient quota
- The application processes images locally before sending to Azure
- All analysis results are displayed in real-time
