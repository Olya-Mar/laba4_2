import ctypes
import os

class QueueAPI:
    """Python обёртка для C++ очереди"""
    
    def __init__(self, use_stl=False):
        build_path = os.path.join(os.path.dirname(__file__), "build")
        dll_name = "libqueue_stl.dll" if use_stl else "libqueue_dynamic.dll"
        dll_path = os.path.join(build_path, dll_name)
        
        if hasattr(os, "add_dll_directory"):
            os.add_dll_directory(build_path)
        
        self.dll = ctypes.CDLL(dll_path)
        
        # Настройка функций
        self.dll.pust.restype = ctypes.c_bool
        self.dll.clear.argtypes = []
        self.dll.new_element.argtypes = [ctypes.c_int]
        self.dll.remove_element.argtypes = [ctypes.POINTER(ctypes.c_int)]
        self.dll.remove_element.restype = ctypes.c_bool
        self.dll.get_count.restype = ctypes.c_int
        self.dll.get_all_elements.argtypes = [ctypes.POINTER(ctypes.c_int)]
        self.dll.get_all_elements.restype = ctypes.POINTER(ctypes.c_int)
        self.dll.free_array.argtypes = [ctypes.POINTER(ctypes.c_int)]
        self.dll.reverse_queue.argtypes = []
        
        self.use_stl = use_stl
    
    def push(self, value):
        """Добавить элемент"""
        self.dll.new_element(value)
    
    def pop(self):
        """Удалить и вернуть первый элемент"""
        value = ctypes.c_int()
        if self.dll.remove_element(ctypes.byref(value)):
            return value.value
        return None
    
    def get_all(self):
        """Получить все элементы в виде списка"""
        size = ctypes.c_int()
        arr = self.dll.get_all_elements(ctypes.byref(size))
        if size.value == 0 or not arr:
            return []
        result = [arr[i] for i in range(size.value)]
        self.dll.free_array(arr)
        return result
    
    def size(self):
        """Количество элементов"""
        return self.dll.get_count()
    
    def is_empty(self):
        """Проверка на пустоту"""
        return self.dll.pust()
    
    def clear(self):
        """Очистить очередь"""
        self.dll.clear()
    
    def reverse(self):
        """Развернуть очередь"""
        self.dll.reverse_queue()