# Guarded Control System: VLA-to-RL Supervisor Bridge

This repository contains a high-reliability robotic control stack designed to bridge the gap between high-level **Vision-Language-Action (VLA)** models and low-level **Reinforcement Learning (RL)** controllers.

## 1. Quick Start (Deployment)

This system is fully containerized using Docker. To deploy the entire stack on a production machine:

### Prerequisites
* **Docker** (Engine 20.10+)
* **Docker Compose** (V2+)

### Launching the System
1. Clone this repository to your host machine.
2. Navigate to the project root directory.
3. Execute the following command:

docker-compose up --build

## 2. Technical Architecture & Logic

The core challenge addressed by this system is the Control Frequency Disparity between AI reasoning and hardware execution.

![Robot Diagram](system_structure.png)

### The Disparity Problem

* *VLA Models (The Brain):*  
Typically run at low frequencies (~5Hz) due to computational inference costs. Direct execution of these commands results in "jittery" or "steppy" motion.

* *RL Policies (The Muscles):* 
Require high-frequency execution (~50Hz) to ensure control stability and protect mechanical hardware.

### The Supervisor Solution
The Behavior Tree Supervisor node acts as a safety-critical middleware that performs two primary functions:

### A. Data Integrity Guarding

Every packet received from the VLA is intercepted and validated:

* Integrity Filtering: Blocks NaN (Not a Number) or null values from reaching the motor controllers.

* Kinematic Limits: Enforces hard joint constraints (e.g., $\pm 3.14$ radians) to prevent self-collision or hardware damage.

* Liveliness Monitoring: If the VLA stream hangs for $>500$ms, the supervisor triggers an immediate safe-hold.

### B. Exponential Smoothing Algorithm

To convert the sparse 5Hz signal into a fluid 50Hz trajectory, the supervisor implements a First-Order Low-Pass Filter

### 3. Operational Observations

Upon running docker-compose up, users should observe the following in the unified log stream:

* Nominal Tracking:
The RL node outputs smooth, incrementing joint values toward the VLA target (e.g., 1.22, 1.25, 1.28...).

* Fault Rejection:
When the Mock VLA injects "Poisoned Data," the Supervisor will log:
[WARN] [behavior_tree_node]: GUARD: Rejected Bad VLA Packet!

* Fail-Safe:
During a fault state, the RL node maintains the last safe position, ensuring zero-downtime safety.