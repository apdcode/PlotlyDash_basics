@echo off
for %%A in ("%cd%") do set "CURR=%%~nxA"
title %CURR%
call .\.venv\Scripts\activate