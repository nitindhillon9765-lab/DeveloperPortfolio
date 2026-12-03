#!/bin/bash
set -e
mkdir -p "$HOME/Nitin/Backups"
tar --exclude=.git -czf "$HOME/Nitin/Backups/backup_$(date +%s).tar.gz" -C "$HOME/Nitin/DeveloperPortfolio" .
echo "Backup successful"
date
