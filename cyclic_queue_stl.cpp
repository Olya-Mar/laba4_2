#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <queue>
#include <vector>

namespace py = pybind11;

// Класс очереди
class CyclicQueue {
private:
    std::queue<int> q;

public:
    CyclicQueue() = default;
    
    // Проверить пуста ли очередь
    bool pust() {
        return q.empty();
    }
    
    // Очистить очередь
    void clear() {
        while (!q.empty()) q.pop();
    }
    
    // Добавить элемент
    void new_element(int value) {
        q.push(value);
    }
    
    // Удалить элемент
    int remove_element() {
        if (q.empty()) return -1;
        int value = q.front();
        q.pop();
        return value;
    }
    
    // Количество элементов
    int get_count() {
        return q.size();
    }
    
    // Получить все элементы
    std::vector<int> get_all_elements() {
        std::vector<int> result;
        std::queue<int> temp = q;
        while (!temp.empty()) {
            result.push_back(temp.front());
            temp.pop();
        }
        return result;
    }
    
    // Развернуть очередь
    void reverse_queue() {
        if (q.size() <= 1) return;
        
        std::vector<int> temp;
        while (!q.empty()) {
            temp.push_back(q.front());
            q.pop();
        }
        for (int i = temp.size() - 1; i >= 0; i--) {
            q.push(temp[i]);
        }
    }
    
    void push(int value) { new_element(value); }
    int pop() { return remove_element(); }
    int size() { return get_count(); }
    std::vector<int> get_all() { return get_all_elements(); }
    void reverse() { reverse_queue(); }
    bool empty() { return pust(); }
};

// Регистрируем модуль для Python
PYBIND11_MODULE(cyclic_queue_stl, m) {
    m.doc() = "Циклическая очередь на C++ (STL) с pybind11";
    
    py::class_<CyclicQueue>(m, "CyclicQueue")
        .def(py::init<>())
        .def("pust", &CyclicQueue::pust)
        .def("clear", &CyclicQueue::clear)
        .def("new_element", &CyclicQueue::new_element)
        .def("remove_element", &CyclicQueue::remove_element)
        .def("get_count", &CyclicQueue::get_count)
        .def("get_all_elements", &CyclicQueue::get_all_elements)
        .def("reverse_queue", &CyclicQueue::reverse_queue)
        // Алиасы
        .def("push", &CyclicQueue::push)
        .def("pop", &CyclicQueue::pop)
        .def("size", &CyclicQueue::size)
        .def("get_all", &CyclicQueue::get_all)
        .def("reverse", &CyclicQueue::reverse)
        .def("empty", &CyclicQueue::empty);
}