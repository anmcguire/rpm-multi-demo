#!/usr/bin/env bash
echo "Host: $(hostname)"
echo "OS:   $(grep '^PRETTY_NAME=' /etc/os-release | cut -d= -f2- | tr -d '"')"
echo "Date: $(date)"
