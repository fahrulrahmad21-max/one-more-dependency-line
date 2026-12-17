LINE = "Just one more: a tiny package to tell me which of the 900 packages I installed to avoid writing three lines is now abandoned."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
