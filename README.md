# AI-Powered Industrial Safety Intelligence System

## Overview

The AI-Powered Industrial Safety Intelligence System is an Industrial IoT (IIoT) solution designed to monitor machine health and environmental conditions in real time and provide intelligent safety predictions before hazardous situations occur.

Traditional industrial systems react only after predefined thresholds are crossed. Our system focuses on predictive safety by analyzing sensor data continuously and identifying early signs of machine failure, unsafe environmental conditions, and potential operational risks.

The project combines IoT sensors, ESP32 microcontrollers, MQTT communication, Machine Learning models, and a centralized AI safety engine to create a proactive industrial safety platform.

---

## Problem Statement

Industrial accidents rarely occur without warning. Machines and environments often exhibit subtle changes before failures or hazardous events occur.

Current systems mainly provide threshold-based alarms, which react after a dangerous condition has already developed.

This project aims to:

* Monitor machine and environmental conditions continuously.
* Detect abnormal patterns before failures occur.
* Improve worker safety.
* Reduce downtime and maintenance costs.
* Enable predictive industrial decision-making.

---

## System Architecture

Sensors Layer
↓
Machine Safety AI
↓
Environment Safety AI
↓
Master Safety AI
↓
Dashboard + Alerts + Indicators

### Machine Monitoring

Sensors:

* ACS712 Current Sensor
* Hall Effect Sensor (RPM Monitoring)
* MPU6050 (Vibration Monitoring)
* DHT22 (Temperature and Humidity)

### Environment Monitoring

Sensors:

* DHT22
* LM35
* MQ2 Gas Sensor
* Flame Sensor
* MPU6050
* ACS712
* Hall Effect Sensor
* Dust Sensor

### Outputs

* Safety LEDs
* Traffic Signal Indicators
* Buzzer / Speaker Alerts
* LCD Display
* Relay Control
* Dashboard Visualization

---

## Technologies Used

### Hardware

* ESP32 (Master)
* ESP32 (Slave)
* Sensors
* Relay Modules
* LEDs
* Buzzer
* LCD Display

### Software

* Python
* MQTT (Mosquitto Broker)
* Paho MQTT
* Random Forest Machine Learning
* HTML Dashboard
* Joblib

### AI/ML

* Random Forest Classification
* Anomaly Detection
* Risk Prediction Engine
* Factory Health Assessment

---

## Features

### Real-Time Monitoring

Continuously collects industrial sensor data from machine and environment nodes.

### Predictive Safety Analysis

Uses machine learning models to estimate risk levels before failures occur.

### Intelligent Risk Classification

Possible statuses:

* NORMAL
* CAUTION
* DANGER

### Dashboard Integration

Displays:

* Machine Risk
* Environment Risk
* Factory Health Score
* Safety Status

Example Output:

{
"environment_risk": 20,
"environment_status": "NORMAL",
"machine_risk": 15,
"machine_status": "NORMAL",
"factory_health": 92,
"factory_status": "SAFE"
}

### MQTT Communication

Real-time communication between:

* ESP32 Devices
* AI Processing Engine
* Dashboard

---

## Project Workflow

1. Sensors collect industrial data.
2. ESP32 publishes data via MQTT.
3. Python AI engine receives sensor readings.
4. Machine Learning model analyzes data.
5. Risk scores are generated.
6. Dashboard updates in real time.
7. Alerts are triggered when required.

---

## Future Enhancements

* Edge AI using TinyML
* Cloud Analytics
* Predictive Maintenance Scheduling
* PLC Integration
* Multi-Machine Monitoring
* Computer Vision Based Safety Detection
* Digital Twin Integration
* Industrial Data Historian

---

## Project Objective

To develop a low-cost, scalable, and intelligent industrial safety platform capable of predicting hazardous conditions before they become critical, thereby improving worker safety, machine reliability, and operational efficiency.

---

## Team

Industrial Safety AI Development Team

Internship Project – Industrial IoT & Artificial Intelligence

2026
