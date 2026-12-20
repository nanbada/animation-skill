#!/usr/bin/env python3
"""참조영상의 사양·컷 위치·움직임량을 측정하고 컨택트시트를 만든다.

사용법:
    python3 analyze_reference.py reference.mp4
    python3 analyze_reference.py reference.mp4 --sheet sheet.jpg --json

의존성: ffmpeg, ffprobe. 움직임량 계산에는 numpy, 컨택트시트에는 Pillow가
있으면 쓰고, 없으면 해당 항목만 건너뛴다.
"""

import argparse
import json
import re
import subprocess
import sys


def run(cmd):
    return subprocess.check_output(cmd, text=True, stderr=subprocess.STDOUT)


def probe(path):
    out = run([
        "ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_format", "-show_streams", path,
    ])
    data = json.loads(out)
    video = next(s for s in data["streams"] if s["codec_type"] == "video")
    audio = [s for s in data["streams"] if s["codec_type"] == "audio"]
    return {
        "width": video["width"],
        "height": video["height"],
        "duration": float(data["format"]["duration"]),
        "fps": video.get("avg_frame_rate"),
        "codec": video.get("codec_name"),
        "has_audio": bool(audio),
    }


def scene_cuts(path, threshold=0.35):
    proc = subprocess.run(
        ["ffmpeg", "-i", path, "-filter:v",
         f"select='gt(scene,{threshold})',showinfo", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    cuts = []
    for line in proc.stderr.splitlines():
        if "showinfo" in line and "pts_time:" in line:
            m = re.search(r"pts_time:([0-9.]+)", line)
            if m:
                cuts.append(round(float(m.group(1)), 2))
    return cuts


def motion_amount(path):
    """2fps, 96x54 그레이스케일 프레임 차이의 평균/중앙값. numpy 필요."""
    try:
        import numpy as np
    except ImportError:
        return None
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", path,
        "-vf", "fps=2,scale=96:54,format=gray", "-f", "rawvideo", "-",
    ])
    size = 96 * 54
    n = len(raw) // size
    if n < 2:
        return None
    frames = np.frombuffer(raw[: n * size], dtype=np.uint8)
    frames = frames.reshape(n, size).astype(float)
    diffs = np.abs(np.diff(frames, axis=0)).mean(axis=1)
    return {
        "mean": round(float(diffs.mean()), 2),
        "median": round(float(np.median(diffs)), 2),
        "p90": round(float(np.percentile(diffs, 90)), 2),
        "max": round(float(diffs.max()), 2),
        "first_last_diff": round(float(np.abs(frames[0] - frames[-1]).mean()), 2),
    }


def contact_sheet(path, out, duration, count=6):
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return False
    import os
    import tempfile

    frames = []
    with tempfile.TemporaryDirectory() as tmp:
        for i in range(count):
            t = duration * (i + 0.5) / count
            frame = os.path.join(tmp, f"f{i}.jpg")
            subprocess.check_call([
                "ffmpeg", "-v", "error", "-ss", str(t), "-i", path,
                "-frames:v", "1", "-vf", "scale=320:-2", frame, "-y",
            ])
            frames.append(Image.open(frame).copy())
    height = max(f.height for f in frames)
    width = sum(f.width for f in frames)
    sheet = Image.new("RGB", (width, height + 24), "white")
    draw = ImageDraw.Draw(sheet)
    x = 0
    for frame in frames:
        sheet.paste(frame, (x, 24))
        x += frame.width
    draw.text((4, 4), f"{path} {duration:.1f}s", fill="black")
    sheet.save(out, quality=88)
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video")
    parser.add_argument("--sheet", help="컨택트시트 출력 경로 (jpg)")
    parser.add_argument("--threshold", type=float, default=0.35,
                        help="컷 검출 임계값 (기본 0.35)")
    parser.add_argument("--json", action="store_true", help="JSON으로 출력")
    args = parser.parse_args()

    info = probe(args.video)
    cuts = scene_cuts(args.video, args.threshold)
    segments = []
    bounds = [0.0] + cuts + [round(info["duration"], 2)]
    for start, end in zip(bounds, bounds[1:]):
        segments.append(round(end - start, 2))
    result = {
        "file": args.video,
        **info,
        "cuts": cuts,
        "segment_lengths": segments,
        "motion": motion_amount(args.video),
    }
    if args.sheet:
        result["sheet"] = args.sheet if contact_sheet(
            args.video, args.sheet, info["duration"]) else None

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=1))
        return
    print(f"사양: {info['width']}x{info['height']}, {info['duration']:.2f}초, "
          f"fps {info['fps']}, {info['codec']}, 오디오 {'있음' if info['has_audio'] else '없음'}")
    print(f"컷 {len(cuts)}개: {cuts}")
    print(f"장면 길이: {segments}")
    if result["motion"]:
        m = result["motion"]
        print(f"움직임량 평균 {m['mean']}, 중앙값 {m['median']}, p90 {m['p90']}, "
              f"최대 {m['max']}, 처음-끝 차이 {m['first_last_diff']}")
    else:
        print("움직임량: numpy가 없어 건너뜀")
    if args.sheet:
        print(f"컨택트시트: {result['sheet'] or 'Pillow가 없어 건너뜀'}")


if __name__ == "__main__":
    sys.exit(main())
