import pandas as pd

# 读取输出文件
df = pd.read_excel('输出文件.xlsx')

# 查找特定地址的结果
target_address = "江苏省无锡市江阴市忠义街店6-116、6-117、6-208無夕小笼店"
result = df[df['目的地地址'].str.contains('江阴市忠义街店', na=False)]

if not result.empty:
    print("找到江阴市地址的处理结果:")
    print(f"目的地省份: {result.iloc[0]['目的地省份']}")
    print(f"目的地城市: {result.iloc[0]['目的地城市']}")
    print(f"目的地区（县）: {result.iloc[0]['目的地区（县）']}")
    print(f"完整地址: {result.iloc[0]['目的地地址']}")
else:
    print("未找到江阴市地址的处理结果")

# 同时检查中川机场地址的结果
target_address2 = "甘肃省兰州市中川机场233号甘肃东航航食"
result2 = df[df['目的地地址'].str.contains('中川机场', na=False)]

if not result2.empty:
    print("\n找到中川机场地址的处理结果:")
    print(f"目的地省份: {result2.iloc[0]['目的地省份']}")
    print(f"目的地城市: {result2.iloc[0]['目的地城市']}")
    print(f"目的地区（县）: {result2.iloc[0]['目的地区（县）']}")
    print(f"完整地址: {result2.iloc[0]['目的地地址']}")
else:
    print("\n未找到中川机场地址的处理结果")