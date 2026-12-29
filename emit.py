# platfrom check , test cases
#test case yet to be done
import sys

class Platform:
    @staticmethod
    def check()-> bool:
        if sys.maxsize > 2**32:
            print("Using framework for 64 bit architecture")
            return True
        elif sys.maxsize < 2**32:
            print("using framework for 32 bit architecture")
            return False
        else:
            raise ValueError("unsupported architecture")

def arch_64():
    ...

def arch_32():
    ...

def main():
    current_arch=Platform.check()
    if current_arch:
        arch_64()
    else:
        arch_32()

if __name__=='__main__':
    main()


