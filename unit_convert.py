def convert(value, from_unit, to_unit):
	rules = {
		"m":1,
		"cm":0.01,
		"inch":0.0254
	}
	if from_unit not in rules or to_unit not in rules:
		return None
	base = value * rules[from_unit]
	return base / rules[to_unit]


while True:
	user_in = input("输入：值 原单位 目标单位，quit退出：")
	if user_in.strip().lower() =="quit":
		break
	parts = user_in.split()
	if len(parts) != 3:
		print("格式错！示例：100 cm m")
		continue
	try:
	val=float(parts[0])
	fu=parts[1]
	tu=parts[2]
	res = convert(val, fu, tu)
	if res is None:
		print("不支持该单位")
	else:
		print(f"结果：{res：.4f} {tu}")
	except ValueError:
		print("数值不对")


