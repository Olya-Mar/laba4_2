#ifdef _WIN32
    #define EXPORT extern "C" __declspec(dllexport)
#else
    #define EXPORT extern "C" __attribute__((visibility("default")))
#endif

#include <cstddef>

struct Node {
    int data;
    Node* next;
};

struct Queue {
    Node* first;
    Node* last;
    int count;
};

static Queue q = {nullptr, nullptr, 0};

EXPORT bool pust() {
    return (q.first == nullptr);
}

EXPORT void clear() {
    Node* temp;
    
    if (pust()) return;
    
    if (q.last != nullptr)
        q.last->next = nullptr;
    
    while (q.first != nullptr) {
        temp = q.first;
        q.first = q.first->next;
        delete temp;
    }
    
    q.first = nullptr;
    q.last = nullptr;
    q.count = 0;
}

EXPORT void new_element(int value) {
    Node* newNode = new Node;
    newNode->data = value;
    
    if (pust()) {
        q.first = newNode;
        q.last = newNode;
        newNode->next = newNode;
    } else {
        newNode->next = q.first;
        q.last->next = newNode;
        q.last = newNode;
    }
    q.count++;
}

EXPORT bool remove_element(int* value) {
    Node* temp;
    
    if (pust()) {
        return false;
    }
    
    *value = q.first->data;
    
    if (q.first == q.last) {
        delete q.first;
        q.first = nullptr;
        q.last = nullptr;
    } else {
        temp = q.first;
        q.first = q.first->next;
        q.last->next = q.first;
        delete temp;
    }
    
    q.count--;
    return true;
}

EXPORT int get_count() {
    return q.count;
}

EXPORT int* get_all_elements(int* out_count) {
    *out_count = q.count;
    
    if (q.count == 0) return nullptr;
    
    int* arr = new int[q.count];
    Node* cur = q.first;
    
    for (int i = 0; i < q.count; i++) {
        arr[i] = cur->data;
        cur = cur->next;
    }
    
    return arr;
}

EXPORT void free_array(int* arr) {
    delete[] arr;
}

EXPORT void reverse_queue() {
    if (q.count <= 1) return;
    
    int n = q.count;
    int* arr = new int[n];
    
    // Сохраняем элементы
    Node* cur = q.first;
    for (int i = 0; i < n; i++) {
        arr[i] = cur->data;
        cur = cur->next;
    }
    
    // Очищаем очередь
    clear();
    
    // Добавляем в обратном порядке
    for (int i = n - 1; i >= 0; i--) {
        new_element(arr[i]);
    }
    
    delete[] arr;
}