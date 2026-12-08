def convert(value: float, from_unit: str, to_unit: str) -> float:
    """
    单位转换主函数
    :param value: 待转换数值
    :param from_unit: 源单位
    :param to_unit: 目标单位
    :return: 转换后的结果
    """
    # 基准统一转成基础单位
    factors = {
        # 长度，基准：米
        "m": 1,
        "km": 1000,
        "cm": 0.01,
        "mm": 0.001,
        "inch": 0.0254,
        "ft": 0.3048,
        # 质量，基准：千克
        "kg": 1,
        "g": 0.001,
        "lb": 0.45359237,
        "oz": 0.0283495231
    }

    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit not in factors:
        raise ValueError(f"不支持单位：{from_unit}")
    if to_unit not in factors:
        raise ValueError(f"不支持单位：{to_unit}")

    base_val = value * factors[from_unit]
    result = base_val / factors[to_unit]
    return result


def show_all_units():
    print("支持单位列表：")
    print("长度：m, km, cm, mm, inch, ft")
    print("质量：kg, g, lb, oz")


def main():
    history = []
    print("===== 单位转换器 =====")
    print("指令：list 查看单位 | history 查看记录 | quit 退出")

    while True:
        try:
            cmd = input("\n请输入：").strip()
            if cmd.lower() == "quit":
                print("再见")
                break
            if cmd.lower() == "list":
                show_all_units()
                continue
            if cmd.lower() == "history":
                for i, item in enumerate(history, start=1):
                    print(f"{i}. {item}")
                continue

            # 格式：数值 原单位 目标单位 [小数位数]
            parts = cmd.split()
            if len(parts) < 3:
                print("格式示例： 100 cm m 2")
                continue

            val = float(parts[0])
            fu = parts[1]
            tu = parts[2]
            precision = int(parts[3]) if len(parts) >= 4 else 4

            res = convert(val, fu, tu)
            out = f"{val} {fu} = {res:.{precision}f} {tu}"
            print(out)
            history.append(out)

        except ValueError as e:
            print(f"出错：{e}")
        except Exception as e:
            print(f"未知错误：{e}")


# 简单测试
if __name__ == "__main__":
    assert abs(convert(100, "cm", "m") - 1.0) < 1e-6
    assert abs(convert(1, "kg", "g") - 1000.0) < 1e-6
    main()


