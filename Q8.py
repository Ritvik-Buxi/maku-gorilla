for x in range(-2,3):
    print(x,sep=" ")
    try:
        print(1/x,end=" ")
    except ZeroDivisionError as e:
        print(str(e))
    except:
        print("Exception occurred")