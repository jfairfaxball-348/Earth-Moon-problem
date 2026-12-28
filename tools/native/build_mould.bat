@echo off
rem Builds the moulding engine with the Visual Studio 2022 Build Tools.
call "%ProgramFiles(x86)%\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d "%~dp0"
cl /nologo /O2 /EHsc /std:c++17 /arch:AVX2 earth_moon_mould.cpp /Fe:earth_moon_mould.exe
del earth_moon_mould.obj 2>nul
