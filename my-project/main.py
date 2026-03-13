def calculate_age(birth_year):
    """计算年龄的函数"""
    current_year = 2026
    return current_year - birth_year

if __name__ == "__main__":
    # 主程序
    name = "张三"
    birth_year = 2000
    
    age = calculate_age(birth_year)
    
    # 在终端打印结果
    print(f"👋 名片信息：")
    print(f"姓名：{name}")
    print(f"年龄：{age} 岁")
    print(f"状态：在线")
