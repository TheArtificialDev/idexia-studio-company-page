#!/bin/bash
APP=$1
echo "Removing $APP and associated files..."
# Remove app bundle
sudo rm -rf "/Applications/$APP.app"
# Remove preferences and support files
rm -rf ~/Library/Preferences/*$(echo $APP | tr '[:upper:]' '[:lower:]')*
rm -rf ~/Library/Application\ Support/*$APP*
rm -rf ~/Library/Caches/*$APP*
rm -rf ~/Library/Logs/*$APP*
echo "Done. Empty the Trash to finish."
