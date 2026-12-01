import sys, os, subprocess, time
from playwright.sync_api import sync_playwright

FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__))

def open_page(p):
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome",
                          args=["--force-device-scale-factor=1", "--disable-gpu", "--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    pg.goto("file://" + os.path.join(HERE, "film.html"))
    pg.evaluate("document.fonts.ready")
    pg.evaluate("Promise.all([...document.fonts].map(f=>f.load()))")
    return b, pg

def shot(pg):
    return pg.screenshot(type="jpeg", quality=92)

def stills(pairs):
    with sync_playwright() as p:
        b, pg = open_page(p)
        for i, t in pairs:
            pg.evaluate(f"draw({i},{t})")
            with open(f"stills/s{i:02d}_{t:.2f}.jpg", "wb") as f:
                f.write(shot(pg))
        b.close()

def scene(idxs):
    with sync_playwright() as p:
        b, pg = open_page(p)
        sc = pg.evaluate("window.SCENES")
        for i in idxs:
            s0, s1 = sc[i]
            f0, f1 = round(s0 * FPS), round(s1 * FPS)
            tmp, out = f"scenes/sc{i:02d}.tmp.mp4", f"scenes/sc{i:02d}.mp4"
            ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS),
                                   "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                                   "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
            t0 = time.time()
            for f in range(f0, f1):
                pg.evaluate(f"draw({i},{f / FPS - s0})")
                ff.stdin.write(shot(pg))
            ff.stdin.close()
            if ff.wait() == 0:
                os.replace(tmp, out)
                print(f"scene {i}: {f1 - f0} frames in {time.time() - t0:.0f}s", flush=True)
            else:
                print(f"scene {i} FAILED", flush=True)
        b.close()

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "stills"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "scenes"), exist_ok=True)
    os.chdir(HERE)
    if sys.argv[1] == "stills":
        pairs = [tuple(map(float, a.split(":"))) for a in sys.argv[2:]]
        stills([(int(i), t) for i, t in pairs])
    else:
        scene([int(x) for x in sys.argv[2:]])
