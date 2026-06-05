FROM andrius/asterisk:latest

RUN apt-get update && apt-get install -y ffmpeg python3 python3-pip

RUN pip3 install --break-system-packages requests
RUN pip3 install --break-system-packages gtts