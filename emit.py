# platfrom check , test cases
#test case yet to be done
import platform
sys_arch, _ = platform.architecture()
class Platform:
    @staticmethod
    def check(arch: str)-> bool:
        if arch=="64bit":
            print("Using framework for 64 bit architecture")
            return True
        elif arch=="32bit":
            print("using framework for 32 bit architecture")
            return False
        else:
            raise ValueError("unsupported architecture")

def arch_64():
    ...

def arch_32():
    ...

def main():
    current_arch=Platform.check(sys_arch)
    if current_arch:
        arch_64()
    else:
        arch_32()

if __name__=='__main__':
    main()


