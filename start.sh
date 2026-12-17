# venv should already be created by the time this script is run

source venv/bin/activate

# Installs new dependencies from requirements.txt for delveloping

pip install --upgrade pip

pip install -r requirements.txt 

# Run the main.py script

python3 sourcecode/main.py