import subprocess
import os

def build_dll():
    if not os.path.exists("build"):
        os.mkdir("build")
    
    print("Компиляция ручного модуля...")
    subprocess.run([
        "g++", "-static", "-shared",
        "-o", "build/libqueue_dynamic.dll",
        "cyclic_queue.cpp",
        "-std=c++11", "-O2", "-Wall"
    ])
    
    print("Компиляция STL модуля...")
    subprocess.run([
        "g++", "-static", "-shared",
        "-o", "build/libqueue_stl.dll",
        "cyclic_queue_stl.cpp",
        "-std=c++11", "-O2", "-Wall"
    ])
    
    print("Готово!")

if __name__ == "__main__":
    build_dll()