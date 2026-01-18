# Smart Traffic Light System 🚦

A Python-based logic controller designed for city intersections. This system prioritizes emergency vehicles and manages standard traffic signals using conditional logic.

## 📋 Project Scenario
The controller evaluates two main inputs:
1. **Current Signal:** The state of the traffic light (RED, YELLOW, GREEN).
2. **Emergency Status:** A boolean flag indicating if an emergency vehicle (Ambulance, Fire Truck, etc.) is approaching.

## 🛠️ Logic Rules
- **Emergency Priority:** If an emergency vehicle is approaching, the output is **ALWAYS** `IMMEDIATE GREEN`.
- **Standard Flow:**
  - `RED` ➡️ `STOP`
  - `YELLOW` ➡️ `PREPARE TO STOP`
  - `GREEN` ➡️ `GO`
- **Error Handling:** Any unrecognized input returns `INVALID SIGNAL`.



## 🚀 How to Run
1. Ensure you have **Python 3.x** installed.
2. Clone this repository:
   ```bash
   git clone [https://github.com/incsngt/smart-traffic.git](https://github.com/incsngt/smart-traffic.git)
