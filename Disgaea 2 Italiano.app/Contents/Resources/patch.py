import hashlib, struct, json, re, zlib, zipfile, io, os, sys, tempfile, subprocess
from pathlib import Path


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def u(b, p=0):
    return struct.unpack_from("<I", b, p)[0]


def put(b, p, v):
    struct.pack_into("<I", b, p, v)


def name(b):
    return b.split(b"\0")[0].decode("ascii")


def unpack(b):
    n, end, m = struct.unpack_from("<III", b, 4)
    out = bytearray()
    i = 16
    while i < end + 4:
        x = b[i]
        i += 1
        if x == m:
            d = b[i]
            i += 1
            if d != m:
                d -= int(d > m)
                l = b[i]
                i += 1
                out.extend(out[len(out) - d : len(out) - d + l])
                continue
        out.append(x)
    check(len(out) == n, "LZS")
    return bytes(out)


def compress(b):
    from collections import Counter

    counts = Counter(b)
    m = min(range(256), key=lambda x: counts[x])
    out = bytearray()
    i = 0
    from collections import defaultdict, deque

    history = defaultdict(lambda: deque(maxlen=16))
    while i < len(b):
        l = 3
        for j in history.get(b[i : i + 4], ()):
            dist = i - j
            if not 4 <= dist <= 254:
                continue
            limit = min(dist, len(b) - i)
            if limit <= l:
                continue
            size = 4
            while size < limit and b[i + size] == b[j + size]:
                size += 1
            if size > l:
                l, d = size, dist
        for pos in range(i, i + (l if l >= 4 else 1)):
            if pos >= 255:
                key = b[pos - 255 : pos - 251]
                if history[key][-1] == pos - 255:
                    del history[key]
            history[b[pos : pos + 4]].append(pos)
        if l >= 4:
            out.extend((m, d + (d >= m), l))
            i += l
        else:
            if b[i] == m:
                out.append(m)
            out.append(b[i])
            i += 1
    result = struct.pack("<4sIII", b"dat", len(b), len(out) + 12, m) + out
    check(unpack(result) == b, "Compression")
    return result


def plan(j):
    table = {}
    for cat, values in [
        ("database", {**j["nomi"], **j["descrizioni"]}),
        ("dialoghi", j["dialoghi"]),
        ("interfaccia", j["interfaccia"]),
    ]:
        for row in j["u_" + cat]:
            if row["id"] not in values:
                continue
            s = values[row["id"]]
            if row.get("spazio") == "ideo":
                s = s.replace(" ", "\u3000")
            for x in row["occ"]:
                key = (
                    (row["file"], x, row["gruppo"])
                    if cat == "database"
                    else tuple(x)
                    if isinstance(x, list)
                    else x
                )
                table[key] = s.encode()
    return table


def ui(b, t):
    n = u(b)
    out = bytearray(b[: 4 + n * 8])
    for i in range(n):
        p = 8 + 8 * i
        start = u(b, p) + 4
        put(out, p, len(out) - 3)
        out += b"\0" + t.pop(i, b[start : b.index(0, start)]) + b"\0"
    return out


def talk(b, t, file):
    n = u(b)
    base = 4 + n * 32
    out = bytearray(b[:base])
    boxes = re.compile(rb"(?:\x01(?=[^\x00-\x1f]*[A-Za-z])[^\x00-\x1f]+\0\0)+")
    for i in range(n):
        p = 4 + i * 32
        entry = b[base + u(b, p) : base + u(b, p + 32) if i + 1 < n else len(b)]
        put(out, p, len(out) - base)
        pos = 0
        for k, m in enumerate(boxes.finditer(entry)):
            text = t.pop((file, i, k), None)
            if text is None:
                continue
            out += entry[pos : m.start()]
            for line in text.split(b"\n"):
                out += b"\1" + line + b"\0\0"
            pos = m.end()
        out += entry[pos:]
    return out


# Fixed record sizes and text offsets in the two START containers
fields = {
    "mitem": (256, 0, 68),
    "char": (352, 0, 52),
    "magic": (256, 10, 62),
    "charhelp": (288, 0, 92, 184),
    "dungeon": (128, 0),
    "HABIT": (128, 0),
    "WISH2": (320, 38, 142),
    "music": (192, 16, 60),
    "WISH": (256, 10, 78),
    "zukan": (832, *range(72, 717, 92)),
    "darksun1": (96, 0),
    "darksun2": (96, 0),
    "judgment": (128, 0),
    "senator": (96, 1),
    "pirate": (160, 0),
    "THIEF": (64, 0),
}


def database(b, f, t):
    size, *offsets = fields[f[:-4]]
    out = bytearray(b)
    n = u(b)
    check(0 <= len(b) - 4 - n * size < 16, f)
    for i in range(n):
        lines = []
        for group in (
            ("nome", "titolo" if f == "char.dat" else "descrizione")
            if f[:-4] not in ("charhelp", "zukan")
            else ("aiuto" if f == "charhelp.dat" else "testo",)
        ):
            val = t.pop((f, i, group), None)
            lines.extend(val.split(b"\n") if val is not None else [None])
        for a, line in zip(offsets, lines + [b""] * len(offsets)):
            if line is None or (lines == [None]):
                continue
            start = 4 + i * size + a
            stop = b.index(0, start)
            end = max(stop, start + len(line))
            check(
                end < 4 + (i + 1) * size and not any(b[stop : end + 1]), (f, i, a, line)
            )
            out[start:end] = line.ljust(end - start, b"\0")
    return out


def build(src, j, z):
    t = plan(j)
    images = set(z.namelist())

    def change(container, f, b):
        key = container + "/" + f
        if key in images:
            images.remove(key)
            raw = unpack(b) if f.endswith(".lzs") else b
            mask = z.read(key)
            check(len(raw) == len(mask), key)
            data = (
                int.from_bytes(raw, "little") ^ int.from_bytes(mask, "little")
            ).to_bytes(len(raw), "little")
            return compress(data) if f.endswith(".lzs") else data
        if f.startswith("talk"):
            return talk(b, t, f[:-4])
        if f[:-4] in fields:
            return database(b, f, t)
        return b

    def container(c, b):
        if c.startswith("STRING"):
            return ui(b, t)
        if c.startswith("START"):
            raw = unpack(b)
            base = 16 + 32 * u(raw)
            out = bytearray(raw[:base])
            i = base
            for p in range(16, base, 32):
                end = base + u(raw, p)
                f = name(raw[p + 4 : p + 32])
                out += change(c, f, raw[i:end])
                put(out, p, len(out) - base)
                i = end
            return compress(bytes(out))
        if c == "UITXP.DAT":
            out = bytearray(b)
            for p in range(16, 16 + 48 * u(b, 8), 48):
                s, o = u(b, p + 40), u(b, p + 44)
                out[o : o + s] = change(c, name(b[p : p + 40]), b[o : o + s])
            return out
        end = 16 + 44 * u(b, 12)
        out = bytearray(b[:end])
        for p in range(16, end, 44):
            o, s = u(b, p + 32), u(b, p + 36)
            data = change(c, name(b[p : p + 32]), b[o : o + s])
            out += bytes(-len(out) % 2048)
            put(out, p + 32, len(out))
            put(out, p + 36, len(data))
            out += data
        return out

    out = bytearray(src[:512])
    for p in sorted(range(16, 16 + 52 * 8, 52), key=lambda p: u(src, p + 48)):
        o, s = u(src, p + 48), u(src, p + 44)
        c = name(src[p : p + 44])
        data = container(c, src[o : o + s])
        print(c, len(data), flush=True)
        put(out, p + 44, len(data))
        put(out, p + 48, len(out))
        out += data
        out += bytes(512 - len(data) % 512)
    check(not images and not t, (images, len(t), list(t)[:3]))
    return out


ORIGINAL = "5ee6cded283f106bd76d0684d1c63731c6a4c5567f2d9e0dd46c0b61c7ba2968"
ITALIAN = "2cf1a7740c48cd25b6d564d5d49a5140dc62009f071bd7dc3ea557be13531151"
EXE = "6062530cb5641953dcad6f4ebea2ce1402f2502d5cf961b6255f188439f20447"


def payload(path):
    # Parse only the two data entries from this exact release.
    b = path.read_bytes()
    check(sha(b) == EXE, "Wrong installer. Expected the original v1.0 EXE.")
    footer = b.rindex(b"MEI\014\013\012\013\016")
    size, offset, length = struct.unpack_from(">III", b, footer + 8)
    start = footer + 88 - size
    pos = start + offset
    result = {}
    while pos < start + offset + length:
        step, at, n, raw, packed = struct.unpack_from(">IIIIB", b, pos)
        key = b[pos + 18 : pos + step].rstrip(b"\0")
        if key in (b"carico\\testi.json", b"carico\\immagini.zip"):
            chunk = b[start + at : start + at + n]
            result[key] = zlib.decompress(chunk) if packed else chunk
        pos += step
    return json.loads(result[b"carico\\testi.json"]), zipfile.ZipFile(
        io.BytesIO(result[b"carico\\immagini.zip"])
    )


def idle():
    check(
        subprocess.run(
            ["/usr/bin/pgrep", "-x", "disgaea2app"], capture_output=True
        ).returncode
        == 1,
        "Quit Disgaea 2 first.",
    )


def run(folder, exe, action):
    game = folder / "SUB_DATA.DAT"
    backup = folder / "SUB_DATA.DAT.original-mac"
    check(game.is_file() and not game.is_symlink(), "Missing or linked game data")
    src = game.read_bytes()
    if action == "restore":
        check(sha(src) == ITALIAN, "Unexpected archive. Restore stopped.")
        check(
            not backup.is_symlink() and sha(backup.read_bytes()) == ORIGINAL,
            "Invalid backup",
        )
        idle()
        os.replace(backup, game)
        return
    check(sha(src) == ORIGINAL, "Expected unmodified Mac Steam game data.")
    out = build(src, *payload(exe))
    check(sha(out) == ITALIAN, "Translated file did not match. No changes made.")
    if action == "verify":
        return
    check(action == "install", "Unknown action")
    check(not os.path.lexists(backup), "Backup already exists. Nothing overwritten.")
    with tempfile.NamedTemporaryFile(dir=folder, delete=False) as tmp:
        path = Path(tmp.name)
        try:
            tmp.write(out)
            tmp.flush()
            os.fsync(tmp.fileno())
            check(
                sha(path.read_bytes()) == ITALIAN
                and sha(game.read_bytes()) == ORIGINAL,
                "Files changed",
            )
            idle()
            os.link(game, backup)
            os.replace(path, game)
        finally:
            path.unlink(missing_ok=True)


if __name__ == "__main__":
    try:
        home = Path.home()
        folder = (
            home / "Library/Application Support/Steam/steamapps/common/Disgaea 2 PC"
        )
        exe = Path(sys.argv[2]) if len(sys.argv) > 2 else (
            Path(__file__).resolve().parents[3] / "Disgaea 2 PC - Traduzione italiana v1.0.exe"
        )
        check(
            (folder / "disgaea2app.app/Contents/MacOS/disgaea2app").is_file(),
            "Mac Steam installation missing.",
        )
        run(folder, exe, sys.argv[1])
    except Exception as error:
        print(str(error)[:350], file=sys.stderr)
        sys.exit(1)
