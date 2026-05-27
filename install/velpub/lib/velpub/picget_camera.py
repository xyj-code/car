#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import os
import time
from pathlib import Path

import cv2


def parse_args():
    parser = argparse.ArgumentParser(
        description="Preview the YOLO camera and save one image every N frames."
    )
    parser.add_argument(
        "--device",
        default="/dev/video0",
        help="Camera device to open. Current YOLO default is /dev/video0.",
    )
    parser.add_argument("--width", type=int, default=640, help="Capture width.")
    parser.add_argument("--height", type=int, default=480, help="Capture height.")
    parser.add_argument("--fps", type=int, default=30, help="Requested camera FPS.")
    parser.add_argument(
        "--interval",
        type=int,
        default=10,
        help="Save one image every N frames.",
    )
    parser.add_argument(
        "--output-dir",
        default=str(Path.home() / "Pictures" / "picget"),
        help="Directory for captured images.",
    )
    parser.add_argument(
        "--window-name",
        default="YOLO Camera",
        help="OpenCV preview window name.",
    )
    parser.add_argument(
        "--display",
        default=None,
        help="X11 display to use for preview, for example :0 on the Jetson screen.",
    )
    parser.add_argument(
        "--no-preview",
        action="store_true",
        help="Disable OpenCV preview window and only save images.",
    )
    return parser.parse_args()


def open_camera(device: str, width: int, height: int, fps: int):
    cap = cv2.VideoCapture(device, cv2.CAP_V4L2)
    if not cap.isOpened():
        numeric_device = device.removeprefix("/dev/video")
        if numeric_device.isdigit():
            cap.release()
            cap = cv2.VideoCapture(int(numeric_device), cv2.CAP_V4L2)

    if not cap.isOpened():
        return None

    cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc("M", "J", "P", "G"))
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    cap.set(cv2.CAP_PROP_FPS, fps)
    return cap


def save_frame(frame, output_dir: Path, saved_count: int) -> Path:
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    milliseconds = int((time.time() % 1.0) * 1000)
    filename = output_dir / f"yolo_{timestamp}_{milliseconds:03d}_{saved_count:05d}.jpg"
    ok = cv2.imwrite(str(filename), frame)
    if not ok:
        raise RuntimeError(f"failed to save image: {filename}")
    return filename


def prepare_display(display_arg: str | None) -> None:
    if display_arg:
        os.environ["DISPLAY"] = display_arg
        return

    if os.environ.get("DISPLAY"):
        return

    if Path("/tmp/.X11-unix/X0").exists():
        os.environ["DISPLAY"] = ":0"


def init_preview(window_name: str, enabled: bool) -> bool:
    if not enabled:
        return False
    try:
        cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
        return True
    except cv2.error as exc:
        print("WARN: cannot initialize OpenCV preview window.")
        print(f"WARN: {exc}")
        print("WARN: continuing in capture-only mode; images will still be saved.")
        print("WARN: if using the Jetson local screen from SSH, retry with: --display :0")
        return False


def main() -> int:
    args = parse_args()
    output_dir = Path(args.output_dir).expanduser()
    output_dir.mkdir(parents=True, exist_ok=True)

    cap = open_camera(args.device, args.width, args.height, args.fps)
    if cap is None:
        print(f"ERROR: cannot open camera {args.device}")
        return 1

    interval = max(1, int(args.interval))
    frame_count = 0
    saved_count = 0
    last_saved_path = ""

    print(f"camera: {args.device}")
    print(f"save directory: {output_dir}")
    print(f"save interval: every {interval} frames")
    prepare_display(args.display)
    preview_enabled = init_preview(args.window_name, not args.no_preview)
    if preview_enabled:
        print("press q or ESC in the preview window to quit")
    else:
        print("press Ctrl+C to quit")

    try:
        while True:
            ok, frame = cap.read()
            if not ok or frame is None:
                print("WARN: failed to read frame")
                time.sleep(0.02)
                continue

            frame_count += 1

            if frame_count % interval == 0:
                try:
                    last_saved_path = str(save_frame(frame, output_dir, saved_count))
                    saved_count += 1
                    print(f"saved: {last_saved_path}")
                except RuntimeError as exc:
                    print(f"ERROR: {exc}")

            preview = frame.copy()
            cv2.putText(
                preview,
                f"frame={frame_count} saved={saved_count}",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2,
            )
            if last_saved_path:
                cv2.putText(
                    preview,
                    Path(last_saved_path).name,
                    (10, 62),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.55,
                    (0, 255, 255),
                    2,
                )

            if preview_enabled:
                try:
                    cv2.imshow(args.window_name, preview)
                    key = cv2.waitKey(1) & 0xFF
                    if key in (ord("q"), 27):
                        break
                except cv2.error as exc:
                    print(f"WARN: preview failed during runtime: {exc}")
                    print("WARN: disabling preview; images will still be saved.")
                    preview_enabled = False
    finally:
        cap.release()
        if preview_enabled:
            cv2.destroyAllWindows()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
