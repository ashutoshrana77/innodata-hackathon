"""Runs candidate code against pytest tests in an isolated temp dir + subprocess with a timeout.
NOTE: subprocess isolation is fine for a hackathon prototype; for untrusted model code in production
run this inside a container (Docker / Harbor)."""
import subprocess, sys, tempfile, os, re


def run_pytest(solution_code: str, tests_code: str, timeout: int = 30):
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, "solution.py"), "w").write(solution_code)
        open(os.path.join(d, "test_solution.py"), "w").write(tests_code)
        try:
            p = subprocess.run(
                [sys.executable, "-m", "pytest", "-q", "--tb=line", "-p", "no:cacheprovider", "test_solution.py"],
                cwd=d, capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return False, "timeout"
        out = (p.stdout + p.stderr).strip()
        if p.returncode == 0:
            return True, out.splitlines()[-1] if out else ""
        lines = [l.strip() for l in out.splitlines()]
        key = next((l for l in lines if "SyntaxError" in l or "IndentationError" in l), None) or next((l for l in lines if l.startswith("E ") and "assert" in l or l.startswith("E   ") ), None) \
            or next((l for l in lines if l.startswith("FAILED")), None) or (lines[-1] if lines else "no output")
        key = re.sub(r"/tmp/\S+/", "", key)
        return False, key[:140] + "\n" + out[:4000]


def classify_failure(detail: str) -> str:
    d = detail.lower()
    if "timeout" in d: return "timeout"
    if "syntaxerror" in d or "indentationerror" in d: return "syntax_error"
    if "no code" in d: return "no_code_returned"
    if "attributeerror" in d or "importerror" in d or "nameerror" in d: return "missing_or_wrong_api"
    if any(x in d for x in ("typeerror", "valueerror", "indexerror", "keyerror", "zerodivision")): return "runtime_exception"
    return "wrong_output"
