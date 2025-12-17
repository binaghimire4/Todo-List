class ToDoList:
    def __init__(self):
        self.task = []
        
    def add_task(self, task):
        self.task.append(task)
        
    def remove_task(self, task):
        for t in self.task:
            if t.lower() == task.lower():
                self.task.remove(t)
                break

    def show_tasks(self):
        for i in self.task:
            print(i)
            
    def size(self):
        return len(self.task) 
       
my_list = ToDoList()
my_list.add_task('Study Python')
my_list.add_task("goto shopping")
print("\nNumber of tasks:", my_list.size())
my_list.show_tasks()
my_list.remove_task('study python')
print("\nTask after removeing 'study python:")
my_list.show_tasks()
print("\nNumber of tasks:", my_list.size())