import pyperclip, time

SNIPPETS = {
    ':email':   'your.name@company.com',
    ':sig':     'Best regards,\nYour Name\n+1 (555) 000-0000',
    ':todo':    '# TODO(yourname): ',
    ':lic':     'Copyright (c) 2025 Your Name. MIT License.',
    ':addr':    '123 Main St, San Francisco, CA 94102',
}

prev = pyperclip.paste()
print("Snippet watcher running... (Ctrl+C to stop)")
while True:
    current = pyperclip.paste()
    if current != prev:
        if current in SNIPPETS:
            pyperclip.copy(SNIPPETS[current])
            print(f"Expanded: {current}")
        prev = current
    time.sleep(0.3)
