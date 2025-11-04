from queue import Queue


def matchmake(queue, user):
    name = user[0]
    action = user[1]

    if action == "leave":
        queue.search_and_remove(name)
    elif action == "join":
        queue.push(name)

    if queue.size() >= 4:
        first = queue.pop()
        second = queue.pop()
        return f"{first} matched {second}!"
    return "No match found"
