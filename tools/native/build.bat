@echo off
rem Builds the optional native libraries with the Visual Studio 2022 Build Tools.
call "%ProgramFiles(x86)%\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d "%~dp0"
cl /nologo /O2 /EHsc /LD earth_moon_planar.cpp /Fe:earth_moon_planar.dll
cl /nologo /O2 /EHsc /LD earth_moon_discovery.cpp /Fe:earth_moon_discovery.dll
del earth_moon_planar.obj earth_moon_planar.lib earth_moon_planar.exp 2>nul
del earth_moon_discovery.obj earth_moon_discovery.lib earth_moon_discovery.exp 2>nul
