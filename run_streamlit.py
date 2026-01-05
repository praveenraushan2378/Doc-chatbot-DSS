import os
import sys
from pathlib import Path

# Get absolute path to the project root and add it to Python path
root_dir = Path(__file__).parent.absolute()
sys.path.insert(0, str(root_dir))

# Set PYTHONPATH environment variable to include the project root
os.environ["PYTHONPATH"] = str(root_dir)

# Get absolute path to the streamlit app
app_path = os.path.join(root_dir, 'src', 'new_streamlit_app.py')

# Run streamlit with absolute path
if __name__ == "__main__":
    try:
        # Check if streamlit is installed
        import streamlit
        print(f"Starting Streamlit app from: {app_path}")
        result = os.system(f'streamlit run "{app_path}"')
        if result != 0:
            print(f"Error running Streamlit app. Exit code: {result}")
    except ImportError:
        print("Streamlit is not installed. Please install it using: pip install streamlit")
