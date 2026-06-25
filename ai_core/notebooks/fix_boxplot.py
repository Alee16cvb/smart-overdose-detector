import glob
import re

for filename in glob.glob('*.ipynb'):
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace labels= with tick_labels= in boxplot calls
    # For example: bp = ax3.boxplot(data_box, patch_artist=True, labels=...
    new_content = re.sub(r'(boxplot\(.*?)labels=', r'\1tick_labels=', content)
    
    if new_content != content:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Fixed {filename}")
