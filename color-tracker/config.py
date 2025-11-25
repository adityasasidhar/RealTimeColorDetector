import json

def save_config(lower, upper, min_area, filename='config.json'):
    """Save HSV configuration to JSON file"""
    config = {
        'lower_hsv': lower.tolist(),
        'upper_hsv': upper.tolist(),
        'min_area': int(min_area)
    }
    with open(filename, 'w') as f:
        json.dump(config, f, indent=4)
    print(f"Configuration saved to {filename}")

def load_config(filename='config.json'):
    """Load HSV configuration from JSON file"""
    try:
        with open(filename, 'r') as f:
            config = json.load(f)
        import numpy as np
        lower = np.array(config['lower_hsv'])
        upper = np.array(config['upper_hsv'])
        min_area = config['min_area']
        print(f"Configuration loaded from {filename}")
        return lower, upper, min_area
    except FileNotFoundError:
        print(f"No config file found: {filename}")
        return None