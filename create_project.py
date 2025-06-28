import os

PROJECT_STRUCTURE = {
    "config": [
        "system_config.py",
        "nodes_config.json",
        "network_config.py",
    ],
    "common": [
        "message_types.py",
        "protocol.py",
        "serializer.py",
        "constants.py",
        "utils.py",
    ],
    "network": [
        "udp_socket.py",
        "message_bus.py",
        "latency_tracker.py",
    ],
    "coordinator": [
        "server.py",
        "node_registry.py",
        "heartbeat_monitor.py",
        "telemetry_aggregator.py",
        "diagnostics_engine.py",
        "command_dispatcher.py",
    ],
    "nodes/tasks": [
        "telemetry_task.py",
        "heartbeat_task.py",
        "control_task.py",
        "fault_injection_task.py",
    ],
    "nodes/state_machine": [
        "states.py",
        "state_manager.py",
    ],
    "nodes/sensors": [
        "simulated_sensors.py",
        "battery_model.py",
    ],
    "nodes": [
        "base_node.py",
        "simulated_node.py",
    ],
    "simulation": [
        "simulator.py",
        "node_manager.py",
        "scenario_runner.py",
        "fault_scenarios.py",
    ],
    "monitoring": [
        "logger.py",
        "metrics_collector.py",
        "dashboard_backend.py",
    ],
    "logs/telemetry": [],
    "logs/diagnostics": [],
    "logs/latency": [],
    "tests": [
        "test_network.py",
        "test_nodes.py",
        "test_coordinator.py",
    ],
}

ROOT_FILES = [
    "README.md",
    "requirements.txt",
    "run_simulation.py",
]


def create_file(path):
    with open(path, "w") as f:
        f.write("# TODO: implement\n")


def main():
    base_dir = os.getcwd()

    # Create root files
    for file in ROOT_FILES:
        create_file(os.path.join(base_dir, file))

    # Create folder structure
    for folder, files in PROJECT_STRUCTURE.items():
        folder_path = os.path.join(base_dir, folder)
        os.makedirs(folder_path, exist_ok=True)

        for file in files:
            file_path = os.path.join(folder_path, file)
            create_file(file_path)

    print("Project structure created successfully!")


if __name__ == "__main__":
    main()