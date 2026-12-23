import sys

if sys.platform == "linux":
    from backends.linux import run

elif sys.platform == "win32":
    from backends.windows import run

else:
    raise RuntimeError("Unsupported operating system")

if __name__ == "__main__":
    run()