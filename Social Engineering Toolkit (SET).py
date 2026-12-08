#!/bin/bash

echo "SOCIAL ENGINEERING TOOLKIT"

echo "1. Checking SET Installation"
command -v setoolkit

echo "2. Checking Version"
setoolkit --help

echo "3. Starting SET"
sudo setoolkit
