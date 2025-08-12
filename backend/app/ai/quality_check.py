def analyze_image(image_path: str):
    # Minimal stub: pretend we analyze and sometimes find a crack
    import os, random
    name = os.path.basename(image_path).lower()
    if 'bad' in name or random.random() < 0.2:
        return ['possible_crack', 'surface_issue']
    return []
