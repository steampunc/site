#!/bin/bash

rm debug.txt
cd /home/finn/content/vital-bk/
python3 monitor_attendance.py
rm geckodriver.log

