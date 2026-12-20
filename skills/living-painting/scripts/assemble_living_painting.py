#!/usr/bin/env python3
"""장면 클립들을 크로스페이드로 이어 살아 있는 그림 영상으로 조립한다.

사용법:
    python3 assemble_living_painting.py scene1.mp4 scene2.mp4 scene3.mp4 \
        --width 1080 --height 1920 --xfade 1.0 \
        --music cafe_piano.wav --output final.mp4

규칙:
- 클립 비율이 목표 비율과 다르면 기본적으로 오류를 낸다. 레터박스 축소 배치는
  하지 않는다. 정말 필요하면 --allow-crop 으로 가운데 크롭을 명시한다.
- 클립 환경음은 acrossfade로 이어 낮게 깔고, 음악이 있으면 위에 얹는다.
- --dry-run 이면 실행하지 않고 ffmpeg 명령만 출력한다.

의존성: ffmpeg, ffprobe.
"""

import argparse
import json
import shlex
import subprocess
import sys


def probe(path):
    out = subprocess.check_output([
        "ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_format", "-show_streams", path,
    ], text=True)
    data = json.loads(out)
    video = next(s for s in data["streams"] if s["codec_type"] == "video")
    return {
        "width": video["width"],
        "height": video["height"],
        "duration": float(data["format"]["duration"]),
        "has_audio": any(s["codec_type"] == "audio" for s in data["streams"]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clips", nargs="+", help="장면 클립 파일들 (순서대로)")
    parser.add_argument("--width", type=int, default=1080)
    parser.add_argument("--height", type=int, default=1920)
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--xfade", type=float, default=1.0, help="전환 길이(초)")
    parser.add_argument("--music", help="배경음악 파일")
    parser.add_argument("--music-volume", type=float, default=1.0)
    parser.add_argument("--clip-volume", type=float, default=0.15,
                        help="클립 환경음 볼륨 (음악이 없을 때 기본 1.0으로 조정)")
    parser.add_argument("--crf", type=int, default=18)
    parser.add_argument("--allow-crop", action="store_true",
                        help="비율이 다르면 가운데 크롭 허용 (기본은 오류)")
    parser.add_argument("--output", default="living_painting.mp4")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    if len(args.clips) < 1:
        parser.error("클립이 최소 1개 필요합니다")
    infos = [probe(c) for c in args.clips]
    target_ratio = args.width / args.height
    for clip, info in zip(args.clips, infos):
        ratio = info["width"] / info["height"]
        if abs(ratio - target_ratio) > 0.02 and not args.allow_crop:
            sys.exit(
                f"오류: {clip} 비율 {info['width']}x{info['height']}가 목표 "
                f"{args.width}x{args.height}와 다릅니다. 레터박스로 줄이지 말고 "
                "해당 비율로 다시 제작하거나 --allow-crop 을 명시하세요."
            )
        if info["duration"] <= args.xfade:
            sys.exit(f"오류: {clip} 길이 {info['duration']:.2f}초가 전환 "
                     f"{args.xfade}초보다 짧습니다.")

    filters = []
    for i in range(len(args.clips)):
        if args.allow_crop:
            vf = (f"scale={args.width}:{args.height}:force_original_aspect_ratio=increase,"
                  f"crop={args.width}:{args.height}")
        else:
            vf = f"scale={args.width}:{args.height}:flags=lanczos"
        filters.append(f"[{i}:v]{vf},fps={args.fps},format=yuv420p[v{i}]")

    # 비디오 xfade 체인
    total = infos[0]["duration"]
    prev = "v0"
    for i in range(1, len(args.clips)):
        offset = total - args.xfade
        label = f"vx{i}"
        filters.append(
            f"[{prev}][v{i}]xfade=transition=fade:duration={args.xfade}"
            f":offset={offset:.3f}[{label}]"
        )
        total = total + infos[i]["duration"] - args.xfade
        prev = label
    filters.append(f"[{prev}]null[vout]")

    # 오디오: 클립 환경음 acrossfade + 음악 믹스
    clip_volume = args.clip_volume if args.music else 1.0
    audio_labels = []
    if all(info["has_audio"] for info in infos):
        for i in range(len(args.clips)):
            filters.append(
                f"[{i}:a]aresample=48000,volume={clip_volume}[a{i}]")
        prev_a = "a0"
        for i in range(1, len(args.clips)):
            label = f"ax{i}"
            filters.append(
                f"[{prev_a}][a{i}]acrossfade=d={args.xfade}[{label}]")
            prev_a = label
        audio_labels.append(prev_a)
    if args.music:
        music_index = len(args.clips)
        filters.append(
            f"[{music_index}:a]aresample=48000,volume={args.music_volume},"
            f"atrim=0:{total:.3f},afade=t=in:st=0:d=1,"
            f"afade=t=out:st={max(total - 2, 0):.3f}:d=2[music]")
        audio_labels.append("music")
    if len(audio_labels) == 2:
        filters.append(
            f"[{audio_labels[0]}][{audio_labels[1]}]"
            "amix=inputs=2:duration=first:dropout_transition=0[aout]")
    elif len(audio_labels) == 1:
        filters.append(f"[{audio_labels[0]}]anull[aout]")

    cmd = ["ffmpeg", "-y"]
    for clip in args.clips:
        cmd += ["-i", clip]
    if args.music:
        cmd += ["-i", args.music]
    cmd += ["-filter_complex", ";".join(filters), "-map", "[vout]"]
    if audio_labels:
        cmd += ["-map", "[aout]", "-c:a", "aac", "-b:a", "192k"]
    cmd += [
        "-c:v", "libx264", "-crf", str(args.crf), "-preset", "medium",
        "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-color_trc", "bt709",
        "-colorspace", "bt709", "-movflags", "+faststart",
        "-t", f"{total:.3f}", args.output,
    ]

    print(f"총 길이 약 {total:.1f}초, 장면 {len(args.clips)}개, "
          f"전환 {args.xfade}초")
    print(shlex.join(cmd))
    if args.dry_run:
        return
    subprocess.check_call(cmd)
    print(f"완료: {args.output}")


if __name__ == "__main__":
    sys.exit(main())
