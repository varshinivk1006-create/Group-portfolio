import os
import re

def fix_html(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace base64 logo with kle_logo.png
    # The logo src starts with data:image/jpeg;base64, and is quite long.
    # We'll use a regex to find the img tag with base64 src.
    new_content = re.sub(r'<img src="data:image/[^"]+" alt="KLE">', '<img src="kle_logo.png" alt="KLE Logo">', content)
    
    # In pg8.html, also ensure the gallery images are correct (though I already did one)
    if 'pg8.html' in file_path:
        # Just in case, replace any mech_*.png or mech_*.jpg with the correct paths
        new_content = new_content.replace('mech_1.png', 'photos/BASIC LINKAGE MECHANISM 1.jpeg')
        new_content = new_content.replace('mech_2.png', 'photos/BASIC LINKAGE MECHANISM 2.jpeg')
        new_content = new_content.replace('mech_3.png', 'photos/BASIC LINKAGE MECHANISM.png')
        new_content = new_content.replace('mech_1.jpg', 'photos/BASIC LINKAGE MECHANISM 1.jpeg')
        new_content = new_content.replace('mech_2.jpg', 'photos/BASIC LINKAGE MECHANISM 2.jpeg')
        new_content = new_content.replace('mech_3.jpg', 'photos/BASIC LINKAGE MECHANISM.png')

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)

group_dir = r'c:\Users\Varshini\OneDrive\文档\explor gs\Group'
fix_html(os.path.join(group_dir, 'pg7.html'))
fix_html(os.path.join(group_dir, 'pg8.html'))
print("Successfully updated pg7.html and pg8.html")
