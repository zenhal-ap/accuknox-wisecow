#!/bin/bash

echo "================================"
echo "       SYSTEM HEALTH REPORT"
echo "================================"

echo "Hostname: $(hostname)"
echo "Date: $(date)"
echo

echo "---- CPU USAGE ----"
top -bn1 | grep "%Cpu" | head -1
echo

echo "---- MEMORY USAGE ----"
free -h
echo

echo "---- DISK USAGE ----"
df -h /
echo

echo "---- LOAD AVERAGE ----"
uptime
echo

echo "System health check completed."
