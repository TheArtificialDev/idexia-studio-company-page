#!/bin/bash
ENVNAME=${1:-.venv}
PYTHON=${2:-python3}

echo "Creating virtualenv: $ENVNAME"
$PYTHON -m venv $ENVNAME

echo "Activating..."
source $ENVNAME/bin/activate

if [ -f requirements.txt ]; then
  echo "Installing requirements..."
  pip install -r requirements.txt --quiet
fi

echo "Done! Run: source $ENVNAME/bin/activate"
