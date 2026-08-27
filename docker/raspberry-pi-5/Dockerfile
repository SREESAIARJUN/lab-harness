# Raspberry Pi 5 test container — GPIO/I2C/SPI/UART tooling + hardware stubs
# Tests Linux interface code WITHOUT needing a real Pi

FROM debian:bookworm-slim

LABEL description="Pi 5 interface test container (gpiod/i2c/spi + stubs for cactus, lfm450m, esc, gps)"

RUN apt-get update && apt-get install -y --no-install-recommends \
 python3 \
 python3-pip \
 python3-venv \
 python3-gpiozero \
 python3-dev \
 openssh-server \
 i2c-tools \
 spi-tools \
 gpiod \
 libgpiod-dev \
 libgpiod2 \
 u-boot-tools \
 device-tree-compiler \
 socat \
 minicom \
 screen \
 git \
 curl \
 jq \
 procps \
 psmisc \
 lsof \
 netcat-openbsd \
 && rm -rf /var/lib/apt/lists/*

# SSH setup for LinuxBackend to connect
RUN mkdir -p /var/run/sshd && \
 echo 'PermitRootLogin yes' >> /etc/ssh/sshd_config && \
 echo 'PasswordAuthentication no' >> /etc/ssh/sshd_config && \
 echo 'PubkeyAuthentication yes' >> /etc/ssh/sshd_config && \
 mkdir -p /root/.ssh && chmod 700 /root/.ssh && \
 echo "root:labharness" | chpasswd

WORKDIR /opt/pi5-testbed

# Copy hardware stubs into container
COPY backends/__init__.py ./backends/__init__.py
COPY backends/linux/__init__.py ./backends/linux/__init__.py
COPY backends/linux/stubs/__init__.py ./backends/linux/stubs/__init__.py
COPY backends/linux/stubs/hardware/ ./backends/linux/stubs/hardware/
COPY backends/mcu/__init__.py ./backends/mcu/__init__.py
COPY backends/eda/__init__.py ./backends/eda/__init__.py
COPY instruments/__init__.py ./instruments/__init__.py
COPY instruments/bugbuster/__init__.py ./instruments/bugbuster/__init__.py
COPY instruments/serial_rtt/__init__.py ./instruments/serial_rtt/__init__.py
COPY requirements.txt ./requirements.txt

RUN pip3 install --no-cache-dir -r requirements.txt 2>/dev/null || true

EXPOSE 2222

# Start SSH — LinuxBackend connects here
CMD ["/usr/sbin/sshd", "-D", "-e"]
