import time
from pathlib import Path
import shutil
from datetime import datetime

VAULT = Path(".")
INBOX = VAULT / "Inbox"
NEEDS_ACTION = VAULT / "Needs_Action"
LOG_DIR = VAULT / "Logs"
LOG_DIR.mkdir(exist_ok=True)

print("File Watcher started!")
print(f"Monitoring folder: {INBOX}")
print(f"New files will be copied here: {NEEDS_ACTION}")

processed = set()

while True:
    try:
        for item in INBOX.iterdir():
            if item.is_file() and item.name not in processed:
                dest = NEEDS_ACTION / f"FILE_{item.name}"
                shutil.copy2(item, dest)

                meta = dest.with_suffix(".md")
                meta.write_text(f"""---
type: file_drop
original_name: {item.name}
size_bytes: {item.stat().st_size}
dropped_at: {datetime.now().isoformat()}
status: pending
---

New file received for processing.
Please review and plan next steps.
""")

                # Create a processing plan
                plan_dir = VAULT / "Plans"
                plan_dir.mkdir(exist_ok=True)
                plan_file = plan_dir / f"PLAN_{item.name}.md"
                
                plan_content = f"""---
type: processing_plan
original_file: {item.name}
status: pending_analysis
created_at: {datetime.now().isoformat()}
---

Processing plan for {item.name}:
- File detected in Inbox
- Copied to Needs_Action folder
- Awaiting analysis for approval requirements
"""
                plan_file.write_text(plan_content)

                # Log the action
                log_file = LOG_DIR / f"actions_{datetime.now().strftime('%Y-%m-%d')}.md"
                log_entry = f"[{datetime.now().strftime('%Y-%m-%d %H:%M PKT')}] | ACTION: file_received | DETAILS: {item.name} copied to {dest.name} | RESULT: pending_processing\n"
                
                with open(log_file, 'a', encoding='utf-8') as f:
                    f.write(log_entry)

                print(f"Processed: {item.name} → {dest.name}")
                processed.add(item.name)

        time.sleep(20)  # check every 20 seconds

    except KeyboardInterrupt:
        print("\nWatcher stopped (by Ctrl+C)")
        break
    except Exception as e:
        print(f"Error: {e}")
        time.sleep(30)