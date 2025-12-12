@echo off
echo 正在清理调试文件...
echo ======================

REM 删除日志文件
del *.log 2>nul
del 运行日志*.log 2>nul
echo 已删除日志文件

REM 删除测试文件
del test_*.py 2>nul
del debug_*.py 2>nul
del simple_*.py 2>nul
del *_test.py 2>nul
del *test*.py 2>nul
del final_*.py 2>nul
del analyze_conflict_address.py 2>nul
del fix_conflict_address.py 2>nul
del improved_geo_api.py 2>nul
del fixed_艺康生成区县.py.patch 2>nul
del safe_runner.py 2>nul
echo 已删除测试文件

REM 注意：不自动删除输出文件，由用户决定是否保留
REM del 输出文件.xlsx 2>nul

REM 注意：不删除重要的说明和命令文件
REM 保留以下文件：
REM - 使用说明.txt
REM - 打包说明.txt
REM - 打包说明更新.txt
REM - 打包命令.txt
REM - build_exe.py (打包脚本)
REM - pack_exe.py (打包脚本)

echo.
echo 清理完成！重要说明文件和打包脚本已保留。
pause