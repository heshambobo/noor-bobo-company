import os

report_lines = []

def log(department, message, ok=True):
    mark = "✅" if ok else "❌"
    line = f"{mark} {department}: {message}"
    print(line)
    report_lines.append(line)

def check_file(department, path):
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        log(department, f"تمام، الملف اتعمل ({os.path.getsize(path)} بايت)")
        return True
    log(department, f"في مشكلة، الملف ده مش موجود أو فاضي: {path}", ok=False)
    return False

def save_report(title="تقرير الشركة"):
    text = f"## {title}\n\n" + "\n\n".join(report_lines) + "\n"
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write(text)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write(text)
    print(text)
