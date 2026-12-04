from pathlib import Path
import re

input_file = Path(__file__).parent / "day_4_input.md"
output_file = Path(__file__).parent / "new_day_4_input.md"

content = input_file.read_text()
content = re.sub(r"\s+", "", content)

output_file.write_text(content)
