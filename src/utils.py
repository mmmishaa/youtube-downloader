def get_size_str(f, duration):
    size_bytes = f.get('filesize') or f.get('filesize_approx')

    if not size_bytes and duration:
        bitrate = f.get('tbr') or f.get('vbr') or f.get('abr')
        if bitrate:
            size_bytes = (bitrate * 1000 / 8) * duration

    if not size_bytes:
        return "N/A"

    for unit in ["B", "KB", "MB", "GB"]:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} TB"

def ask_restart() -> bool:
    print('Download another video? (y - Yes, n - Exit): ', end='', flush=True)

    while True:
        try:
            ans = input().strip().lower()
        except (EOFError, KeyboardInterrupt):
            return False

        if ans in ("y", "д", "yes", "да"):
            return True
        elif ans in ("n", "н", "no", "нет"):
            return False
