# RTOS-Inspired Distributed Multi-Agent Control System with Fault-Tolerant Coordination

## Overview

This project is a distributed multi-agent control system that simulates RTOS-inspired coordination, monitoring, and fault-tolerance mechanisms commonly found in embedded and robotics applications.

The system consists of multiple autonomous nodes communicating with a centralized coordinator using UDP-based messaging. It supports heartbeat monitoring, failure detection, latency awareness, adaptive task assignment, mission execution, and fault recovery simulation.

The project was developed to explore distributed systems architecture, real-time coordination concepts, fault tolerance, and embedded-system-inspired scheduling mechanisms without requiring physical hardware.

---

## Features

### Distributed Multi-Agent Architecture

* Multiple independent nodes operating concurrently
* Centralized coordinator for supervision and task orchestration
* UDP-based communication between nodes and coordinator

### Heartbeat Monitoring

* Periodic node status updates
* Node health tracking
* Liveness monitoring

### Fault Detection & Recovery

* Automatic detection of unresponsive nodes
* OFFLINE state transitions
* Recovery detection when nodes reconnect
* Fault injection for resilience testing

### Real-Time Telemetry

* Continuous telemetry streaming
* Node status reporting
* System-wide visibility

### Adaptive Coordination

* Dynamic task assignment
* Mission-based execution workflow
* Coordinator-driven command distribution

### Reliability Testing

* Simulated node crashes
* Communication delays
* Packet loss scenarios
* System degradation analysis

---

## System Architecture

```text
+----------------------+
|      Coordinator     |
|----------------------|
| Health Monitoring    |
| Mission Controller   |
| Task Scheduler       |
| Fault Detection      |
+----------+-----------+
           |
           |
  ---------------------
  |         |         |
  v         v         v

+--------+ +--------+ +--------+
| Node 1 | | Node 2 | | Node 3 |
+--------+ +--------+ +--------+

Heartbeat
Telemetry
Task Execution
Status Updates
```

---

## Project Structure

```text
robot_simulation_platform/
│
├── coordinator/
│   └── server.py
│
├── nodes/
│   └── simulated_node.py
│
├── simulation/
│   └── node_manager.py
│
├── network/
│   └── udp_socket.py
│
├── config/
│   └── settings.json
│
└── README.md
```

---

## Technologies Used

* Python
* UDP Sockets
* Multiprocessing
* JSON Messaging
* Distributed Systems Concepts
* RTOS-Inspired Scheduling Concepts

---

## Core Concepts Demonstrated

### Distributed Systems

* Message passing
* Multi-node architecture
* Coordinator-worker model
* Fault tolerance

### Embedded Systems Concepts

* Periodic task execution
* Heartbeat mechanisms
* Watchdog-style monitoring
* RTOS-inspired scheduling behavior

### Reliability Engineering

* Failure detection
* Recovery monitoring
* Fault injection testing
* System health management

---

## Running the Project

### Start Coordinator

```bash
python3 -m coordinator.server
```

### Start Node Cluster

```bash
python3 -m simulation.node_manager
```

---

## Example Output

### Coordinator

```text
[NEW NODE] node_1
[NEW NODE] node_2
[NEW NODE] node_3

[MISSION] scan_area → node_1

[FAILURE] node_2 OFFLINE

[RECOVERY] node_2 came back online
```

### Node

```text
[node_1] EXECUTING scan_area
[node_2] EXECUTING collect_data
[node_3] STATUS UPDATE SENT
```

---

## Learning Outcomes

Through this project, the following concepts were explored:

* Distributed system design
* Event-driven communication
* Heartbeat-based health monitoring
* Fault-tolerant system design
* Multi-agent coordination
* Mission-based task scheduling
* RTOS-inspired architecture principles
* Network communication using UDP

---

## Future Enhancements

* Web-based monitoring dashboard
* Real-time telemetry visualization
* Dockerized node deployment
* ROS2 integration
* ESP32 + FreeRTOS implementation
* Distributed consensus mechanisms
* Autonomous task reassignment
* Swarm intelligence algorithms

---

## Disclaimer

This project is a software implementation inspired by RTOS and distributed robotics architectures. It models coordination, monitoring, and fault-tolerance concepts commonly found in embedded and multi-agent systems but does not execute a real RTOS kernel.
