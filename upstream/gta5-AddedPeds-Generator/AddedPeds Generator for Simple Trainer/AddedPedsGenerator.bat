echo off

set FILENAME_INPUT=AddedPeds.csv
set FILENAME_OUTPUT=AddedPeds.ini



setlocal ENABLEDELAYEDEXPANSION



if exist "%FILENAME_OUTPUT%" (
  del "%FILENAME_OUTPUT%"
)

set /a LINENO = 1

for /f "eol=; tokens=1-4 delims=," %%i in (%FILENAME_INPUT%) do (
  if !LINENO! == 1 (
    set KEY1=%%i
    set KEY2=%%j
    set KEY3=%%k
    set KEY4=%%l
  ) else (

    set KEY3VALUE=%%k
    set KEY3VALUE=!KEY3VALUE:%%1=%%i!
    set KEY3VALUE=!KEY3VALUE:%%2=%%j!
    set KEY3VALUE=!KEY3VALUE:%%3=%%k!
    set KEY3VALUE=!KEY3VALUE:%%4=%%l!

    set KEY4VALUE=%%l
    set KEY4VALUE=!KEY4VALUE:%%1=%%i!
    set KEY4VALUE=!KEY4VALUE:%%2=%%j!
    set KEY4VALUE=!KEY4VALUE:%%3=%%k!
    set KEY4VALUE=!KEY4VALUE:%%4=%%l!

    echo !KEY2!%%i=%%j>>         "%FILENAME_OUTPUT%"
    echo !KEY3!%%i=!KEY3VALUE!>> "%FILENAME_OUTPUT%"
    echo !KEY4!%%i=!KEY4VALUE!>> "%FILENAME_OUTPUT%"
  )

  set /a LINENO += 1
)



endlocal



