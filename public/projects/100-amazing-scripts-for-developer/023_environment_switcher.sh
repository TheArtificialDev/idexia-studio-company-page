#!/bin/bash
ENV=$1
ENVS=("dev" "staging" "prod")
if [[ ! " ${ENVS[@]} " =~ " $ENV " ]]; then
  echo "Usage: $0 [dev|staging|prod]"; exit 1
fi
echo "Switching to: $ENV"
read -p "Are you sure? (y/N) " confirm
[[ "$confirm" == "y" ]] || { echo "Aborted."; exit 0; }
cp ".env.$ENV" ".env"
echo "Active env: $ENV"
