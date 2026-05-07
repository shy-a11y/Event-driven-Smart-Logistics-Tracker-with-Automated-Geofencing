# 🚚 Real-Time Serverless Logistics Tracking System

A real-time logistics tracking and geofencing system built with OpenFaaS (Serverless), k3d (Kubernetes), and Mosquitto (MQTT). 

This project simulates a pipeline where GPS data from delivery trucks is transmitted via MQTT, processed by a serverless function to calculate distances, and determines if the truck is within a specific geofence (e.g., 5km radius of a logistics center).

## 🏗️ Architecture

1. **MQTT Broker (Mosquitto):** Receives real-time GPS coordinates (`latitude`, `longitude`) from trucks.
2. **Connector (Python):** Subscribes to the MQTT topic and triggers the OpenFaaS function upon receiving new data.
3. **Serverless Engine (OpenFaaS on k3d):** Hosts the geofencing logic.
4. **Geofencing Function (Python):** Calculates the distance using the Haversine formula and returns the truck's status.

## 🚀 Prerequisites

* Ubuntu OS
* Docker & Docker Compose
* `faas-cli`, `arkade`, `k3d`, `kubectl`, `helm`

## 🛠️ Installation & Setup

### 1. Start the Kubernetes Cluster & OpenFaaS
```bash
# Create k3d cluster
k3d cluster create mycluster

# Install OpenFaaS Community Edition via helm
helm repo add openfaas [https://openfaas.github.io/faas-netes/](https://openfaas.github.io/faas-netes/)
helm upgrade openfaas --install openfaas/openfaas \
  --namespace openfaas \
  --set functionNamespace=openfaas-fn \
  --set basic_auth=true \
  --set openfaasPro=false