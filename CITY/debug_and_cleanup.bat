@echo off
echo 调试程序并自动清理
echo ==================

REM 运行您的主程序（这里以艺康生成区县.exe为例）
echo 正在运行程序...
"艺康生成区县.exe"

REM 程序运行完毕后，自动清理调试文件
echo.
echo 程序运行完毕，正在清理调试文件...
call cleanup_debug_files.bat

echo.
echo 调试和清理全部完成！
pause