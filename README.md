# zoom-recording-organiser
Python script to organise Zoom recordings
# Zoom Recording Organizer

A Python script that automatically organizes Zoom cloud recordings into numbered folders based on their recording dates.

## What it does
- Scans your Downloads folder for Zoom recordings (files with GMT timestamps)
- Groups files from the same recording session
- Creates numbered folders (01, 02, 03, etc.)
- Moves related files into their respective folders

## Usage
1. Make sure your Zoom recordings are in your Downloads folder
2. Run: `python zoom_organizer.py`
3. Enter the starting number for your folders
4. Confirm the organization

## Requirements
- Python 3.6+
- No additional packages needed (uses standard library)

## Example
Before:
Downloads/
GMT20240315-123456_recording.mp4
GMT20240315-123456_chat.txt
GMT20240316-140000_recording.mp4

After:
Downloads/
01/
GMT20240315-123456_recording.mp4
GMT20240315-123456_chat.txt
02/
GMT20240316-140000_recording.mp4