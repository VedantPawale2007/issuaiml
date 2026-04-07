import os
import time
import subprocess

CHECK_INTERVAL = 5  # seconds
BASE_PORT = 8080

running_streams = {}


def detect_cameras():
    cams = []
    for dev in os.listdir("/dev"):
        if dev.startswith("video"):
            cams.append(f"/dev/{dev}")
    return sorted(cams)


def is_running(device):
    return device in running_streams


def start_stream(device, port):
    print(f"[INFO] Starting stream for {device} on port {port}")

    cmd = [
        "mjpg_streamer",
        "-i", f"input_uvc.so -d {device} -r 640x480 -f 10",
        "-o", f"output_http.so -p {port}"
    ]

    process = subprocess.Popen(cmd)
    running_streams[device] = {
        "process": process,
        "port": port
    }


def stop_stream(device):
    print(f"[INFO] Stopping stream for {device}")
    proc = running_streams[device]["process"]
    proc.terminate()
    proc.wait()
    del running_streams[device]


def check_disconnected(active_cams):
    for device in list(running_streams.keys()):
        if device not in active_cams:
            stop_stream(device)


def assign_port(index):
    return BASE_PORT + index


def main():
    print("=== AI Camera Manager Started ===")

    while True:
        try:
            cameras = detect_cameras()

            # Start new cameras
            for i, cam in enumerate(cameras):
                if not is_running(cam):
                    port = assign_port(i)
                    start_stream(cam, port)

            # Stop removed cameras
            check_disconnected(cameras)

            # Print active streams
            for cam, info in running_streams.items():
                print(f"[RUNNING] {cam} → http://<PI-IP>:{info['port']}")

            time.sleep(CHECK_INTERVAL)

        except KeyboardInterrupt:
            print("\n[INFO] Shutting down...")
            for cam in list(running_streams.keys()):
                stop_stream(cam)
            break


if __name__ == "__main__":
    main()