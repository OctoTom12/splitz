# Create a virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

source venv/bin/activate
# Installs new dependencies from requirements.txt when delveloping
pip install --upgrade pip

pip install -r requirements.txt 
# Run the main.py script
python3 sourcecode/main.py