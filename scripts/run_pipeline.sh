#!/bin/bash

echo "========================================"
echo "RETAIL SALES PIPELINE STARTED"
echo "Start Time: $(date)"
echo "========================================"

echo ""
echo "STEP 1: DATA PROFILING"
python3 data_profiler.py

if [ $? -ne 0 ]
then
    echo "❌ Data Profiling Failed"
    exit 1
fi

echo "✅ Data Profiling Completed"

echo ""
echo "STEP 2: DATA VALIDATION"
python3 validate_data.py

if [ $? -ne 0 ]
then
    echo "❌ Data Validation Failed"
    exit 1
fi

echo "✅ Data Validation Completed"

echo ""
echo "STEP 3: DATA CLEANING"
python3 clean_data.py

if [ $? -ne 0 ]
then
    echo "❌ Data Cleaning Failed"
    exit 1
fi

echo "✅ Data Cleaning Completed"

echo ""
echo "========================================"
echo "PIPELINE COMPLETED SUCCESSFULLY"
echo "End Time: $(date)"
echo "========================================"