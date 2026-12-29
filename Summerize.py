From Pathlib import Path

Log_path = path(__file_).with_name("sample.log")
Log_text = log_path.read_text(encoding="utf-8").strip()

Print(f"Log: {log_text}")

if "DNS lookup failed" in log_text:
  print("Summary: The application could not resolve the hostname.")
  print("1. Check that the hostname is spelled correctly.")
  print("2. Test DNS resolution from the machine running the application.")
else:
  Print(" Summary: No DNS lookup failure found.")
