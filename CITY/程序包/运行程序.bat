@echo off
echo 正在运行艺康生成区县程序...
echo ================================

REM 检查原始表格文件是否存在
if not exist "原始表格.xlsx" (
    echo 错误: 未找到原始表格.xlsx文件
    echo 请确保原始表格.xlsx文件与本程序在同一目录下
    pause
    exit /b 1
)

REM 运行程序
echo 正在处理数据，请稍候...
"艺康生成区县.exe"

REM 检查是否成功运行
if %errorlevel% equ 0 (
    echo.
    echo 程序运行完成！
    echo.
    echo 如果输出文件.xlsx已生成，请查看结果
    echo 如果遇到权限错误，程序会自动尝试将文件保存到桌面或临时目录
) else (
    echo.
    echo 程序运行出现错误，错误代码: %errorlevel%
    echo.
    echo 可能的解决方案:
    echo 1. 右键点击本批处理文件，选择"以管理员身份运行"
    echo 2. 将所有文件复制到您有写入权限的目录（如桌面或文档目录）后再运行
    echo 3. 检查杀毒软件是否阻止了程序运行
)

pause