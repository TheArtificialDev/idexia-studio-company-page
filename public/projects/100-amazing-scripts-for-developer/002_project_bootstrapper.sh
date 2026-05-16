#!/bin/bash
PROJECT=$1
mkdir -p $PROJECT/{src,tests,docs,scripts}
cd $PROJECT
git init
echo "# $PROJECT" > README.md
echo "node_modules/\n.env\n*.log\ndist/" > .gitignore
echo "Project '$PROJECT' initialized!"
