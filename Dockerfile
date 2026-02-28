FROM ros:humble-ros-base

# Install dependencies
RUN apt-get update && apt-get install -y \
    python3-pip \
    python3-numpy \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /ros2_ws

# Copy everything into the container
COPY . src/guarded_control

# Build the workspace
RUN . /opt/ros/humble/setup.sh && colcon build

# The Entrypoint ensures we source the workspace before running any command
ENTRYPOINT ["/bin/bash", "-c", "source /opt/ros/humble/setup.bash && source /ros2_ws/install/setup.bash && \"$@\"", "--"]

# Default command (can be overridden by docker-compose)
CMD ["ros2", "run", "guarded_control", "supervisor"]
