let todos = [];

function addTodo() {
    const input = document.getElementById("todo-input");
    const todoText = input.value.trim();
    
    if (todoText) {
        todos.push(todoText);
        input.value = "";
        renderTodos();
    } 
}

function renderTodos() {
    const todoList = document.getElementById("todo-list");
    todoList.innerHTML = "";
    todos.forEach((todo, index) => {
    const li = document.createElement("li");
    li.textContent = todo;

    const deleteButton = document.createElement("button");
    deleteButton.textContent = "Delete";
    deleteButton.onclick = (() => todoList.pop(todo));
    li.appendChild(deleteButton);
    todoList.appendChild(li);
    });
}       
 
 function deleteTodo(index) { todos.splice(index, 1); renderTodos(); }
