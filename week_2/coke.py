def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if len(s) > 6 or len(s) < 2:
        return False
    elif s[0:2].isalpha() != True:
        return False

    elif s.isalpha():
            return True


    elif s.isalnum():
        for d in s:
            if d.isdecimal():
                if d == '0':
                    return False
                    break
                elif s.lower().endswith(('a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z')):
                    return False
                    break

                else:
                    return True
                    break

# just don't passed in the test 'input of C50P2 yields output Invalid' who outputs Valid :(





main()
