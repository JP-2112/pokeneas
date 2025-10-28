def get_container_id() -> str:
    try:
        with open("/etc/hostname") as f:
            return f.read().strip()
    except Exception:
        return "local"
