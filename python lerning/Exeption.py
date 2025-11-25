# x = 5
# try:
#     print("hi")
#     y = int(input('enter an number:'))
#     result = (x / y)
# except ZeroDivisionError:
#     print("you can't divide too zero!")
# except ValueError:
#     print("please inter a valid number.")
# finally:
#     print('done')
#
def divide(x, y):
    try:
        result = x / y
    except ZeroDivisionError:
        print("division by zero!")
    else:
        print("result is", result)
    finally:
        print("executing finally clause")

divide(2, 1)


divide(2, 0)


divide("2", "1")