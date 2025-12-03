@echo off
setlocal enabledelayedexpansion

rem Defaults
set "FORCE=0"
set "DAY="
set "BASE=%CD%"

:parse
if "%~1"=="" goto after_parse

if /i "%~1"=="-f" (
  set "FORCE=1"
  shift
  goto parse
)

if /i "%~1"=="-d" (
  shift
  if "%~1"=="" (
    echo Missing directory after -d
    goto usage
  )
  set "BASE=%~1"
  shift
  goto parse
)

if "%~1"=="--" (
  shift
  goto parse
)

if defined DAY (
  echo Extra argument: %~1
  goto usage
)

set "DAY=%~1"
shift
goto parse

:after_parse
if not defined DAY goto usage

rem Remove trailing backslash unless root like C:\
set "LAST=%BASE:~-1%"
if "%LAST%"=="\" set "BASE=%BASE:~0,-1%"

set "DIR=%BASE%\Day_%DAY%"
if not exist "%DIR%" mkdir "%DIR%"

for %%i in (1 2) do (
  set "PY=%DIR%\day%DAY%_%%i.py"
  set "IN=%DIR%\day%DAY%_%%i.in"

  if exist "!PY!" (
    if "!FORCE!"=="1" del /f /q "!PY!"
  )
  if not exist "!PY!" (
    call :write_py "!PY!" "%%i"
  )

  if exist "!IN!" (
    if "!FORCE!"=="1" del /f /q "!IN!"
  )
  if not exist "!IN!" (
    call :write_in "!IN!" "%%i"
  )
)

echo Created/updated files in %DIR% (force=%FORCE%)
endlocal
exit /b 0

:write_py
rem %~1 = path, %~2 = part number
> "%~1" echo #!/usr/bin/env python3
>> "%~1" echo.
>> "%~1" echo def main^():
>> "%~1" echo     print^("TODO: implement day %DAY% part %~2"^)
>> "%~1" echo.
>> "%~1" echo if __name__ == "__main__"^:
>> "%~1" echo     main^()
exit /b 0

:write_in
rem %~1 = path, %~2 = part number
> "%~1" echo # input placeholder for day %DAY% part %~2
exit /b 0

:usage
echo Usage: %~nx0 [-f] [-d DIR] DAY
echo Examples:
echo   %~nx0 1
echo   %~nx0 -d `C:\Users\grade\Downloads\repos\AdventOfCode\AoC_2025` 1
echo   %~nx0 -f -d `C:\path\to\project` 2
exit /b 1