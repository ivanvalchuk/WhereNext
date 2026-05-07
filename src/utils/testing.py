import subprocess

def run_pytest(file):
    result = subprocess.run(
        ["pytest", file, "-v"],
        capture_output=True,
        text=True
    )
    print(result.stdout)
    print(result.stderr)

    if result.returncode != 0:
        raise Exception(f"{file} tests failed")