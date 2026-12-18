#!/bin/bash

# Check whether the user provided a name
if [ $# -eq 0 ]; then
    echo "Usage: ./hello.sh <name>"
    exit 1
fi

# Get the name from the command-line argument
name="$1"

# Get current date and time in Indian timezone
current_time=$(TZ="Asia/Kolkata" date '+%Y-%m-%d %H:%M:%S %Z')

# Display greeting
echo "Hello $name, right now the time is $current_time"
