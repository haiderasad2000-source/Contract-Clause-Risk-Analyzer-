#!/bin/bash
echo "Starting Contract Clause Risk Analyzer..."

mkdir -p backend/reports

cd backend
pip install -r requirements.txt
python run.py &
BACKEND_PID=$!

cd ../frontend
pip install streamlit requests pandas
streamlit run streamlit_app.py --server.port=8501

trap "kill $BACKEND_PID" EXIT
