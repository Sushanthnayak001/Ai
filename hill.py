def f(x):
	return -x**2 + 6*x + 5

x = 0
step = 0.1

while True:
	current = f(x)
	left = f(x - step)
	right = f(x + step)

	if left > current:
		x = x - step
	elif right > current:
		x = x + step
	else:
		break

print("The maximum value of x is",round(x,2))
print("The maximum value of f(x) is",round(f(x),2))