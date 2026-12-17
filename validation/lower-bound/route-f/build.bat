@echo off
rem Builds lattice_betti.exe with the Visual Studio 2022 Build Tools.
call "%ProgramFiles(x86)%\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d "%~dp0"
cl /nologo /O2 /EHsc lattice_betti.cpp /Fe:lattice_betti.exe
del lattice_betti.obj 2>nul
