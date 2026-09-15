try:
    print("Try block is executing...")
    # print(userName)
    print("10" + 6)
except NameError:
    print("Some variables are not defined")
except ValueError:
    print("value error")
except TypeError:
    print("Invalid ")
else:
    print("else block is executing...")
finally:
    print("finally block is executing...")