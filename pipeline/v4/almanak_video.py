"""Almanak video hikâyesi (Buğra, 1 Oca 2027: "video olarak yap"): başlık açılır, satırlar tek tek belirir, sonda tam liste bekler.
Kullanım: python3 pipeline/v4/almanak_video.py <spec.json> <cikti.mp4>"""
import copy, json, pathlib, subprocess, sys, tempfile
spec, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
base = json.load(open(spec))["slides"][0]; n = len(base["rows"])
tmp = pathlib.Path(tempfile.mkdtemp())
sl = []
for k in range(n + 1):
    x = copy.deepcopy(base); x["name"] = f"kare-{k:02d}"; x["goster"] = k; sl.append(x)
(tmp / "s.json").write_text(json.dumps({"slides": sl}, ensure_ascii=False))
subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("hikaye.py")), str(tmp / "s.json"), str(tmp) + "/"], check=True, capture_output=True)
T = 0.4; hold = [1.6] + [0.9] * (n - 1) + [4.0]
cmd = ["ffmpeg", "-y", "-loglevel", "error"]
for i in range(n + 1): cmd += ["-loop", "1", "-t", f"{hold[i] + 2 * T:.2f}", "-i", str(tmp / f"kare-{i:02d}.jpg")]
cmd += ["-f", "lavfi", "-t", "60", "-i", "anullsrc=r=44100:cl=stereo"]
f = []; prev = "[0:v]"; acc = 0
for i in range(1, n + 1):
    acc += hold[i - 1] + T; off = acc - T * i
    f.append(f"{prev}[{i}:v]xfade=transition=fade:duration={T}:offset={off:.2f}[x{i}]"); prev = f"[x{i}]"
end = acc - T * n + hold[-1] + T
cmd += ["-filter_complex", ";".join(f) + f";{prev}scale=1080:1920,format=yuv420p,fps=30[v]", "-map", "[v]", "-map", f"{n + 1}:a",
        "-t", f"{end:.2f}", "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(out)]
subprocess.run(cmd, check=True)
print(out, f"{end:.1f} sn")
