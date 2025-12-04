@echo off
echo 正在创建程序包...
echo ==================

REM 创建打包目录
if exist "程序包" rmdir /s /q "程序包"
mkdir "程序包"

REM 复制文件到打包目录
copy "艺康生成区县.exe" "程序包\"
copy "原始表格.xlsx" "程序包\"
copy "运行程序.bat" "程序包\"
copy "safe_runner.py" "程序包\"
copy "使用说明.txt" "程序包\"

echo.
echo 程序包创建完成！
echo.
echo 文件位置: 程序包\艺康生成区县.exe
echo.
pause