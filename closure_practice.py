def make_counter():
    num = 0

    def make_counter_inner():
        nonlocal num
        num += 1
        return num

    return make_counter_inner


counter = make_counter()
print(counter())
print(counter())
print(counter())


def make_greeter(name):
    def inner_make_greeter():
        print(f"Hello, {name}!")

    return inner_make_greeter


greet_kiera = make_greeter("Kiera")
greet_kiera()  # prints: Hello, Kiera!

greet_mom = make_greeter("Mom")
greet_mom()  # prints: Hello, Mom!

greet_kiera()  # prints: Hello, Kiera!  (still remembers)


def make_prefixer(prefix):
    def inner_make_prefixer(message):
        print(f"{prefix}: {message}")

    return inner_make_prefixer


warning = make_prefixer("WARNING")
warning("low battery")  # prints: WARNING: low battery
warning("disk full")  # prints: WARNING: disk full

info = make_prefixer("INFO")
info("startup complete")  # prints: INFO: startup complete

chz = [1, 2]
nchzlist = [c4hz for c4hz in chz]
print(nchzlist)  # [1, 3, 1, 2]


def make_averager():
    avg_list = []

    def inner_make_averager(average):
        avg_list.append(average)
        return sum(avg_list) / len(avg_list)

    return inner_make_averager


avg = make_averager()
print(avg(10))  # 10.0  (average of [10])
print(avg(20))  # 15.0  (average of [10, 20])
print(avg(12))  # 14.0  (average of [10, 20, 12])

print("bank")


def make_bank_account(total):
    def inner_make_bank_account(action="deposit", amount="0"):
        nonlocal total
        if action == "deposit":
            total += amount
            return total
        elif action == "withdraw":
            if amount > total:
                return "Insufficient funds"
            total -= amount
            return total
        else:
            return total

    return inner_make_bank_account


my_account = make_bank_account(100)
print(my_account("deposit", 50))  # 150
print(my_account("withdraw", 30))  # 120
print(my_account("balance"))  # 120
print(my_account("withdraw", 200))  # "Insufficient funds"
print(my_account("balance"))  # 120


def make_login_gate(password, max_attempts):
    logged_in = False
    def inner_make_login_gate(attempt):
        nonlocal max_attempts
        nonlocal password
        nonlocal logged_in
        if not logged_in:
            if (max_attempts > 0) and (attempt == password):
                logged_in = True
                return "Access granted."
            elif (max_attempts > 1) and (attempt != password):
                max_attempts -= 1
                return f"Wrong password. {max_attempts} attempts remaining."
            elif (max_attempts == 1) and (attempt != password):
                max_attempts -= 1
                return "Locked out."
            elif max_attempts == 0:
                return "Locked out."
            else:
                return "Locked out."
        elif logged_in:
            return "Access granted."
        else:
            return None

    return inner_make_login_gate


gate = make_login_gate("hunter2", max_attempts=3)
print(gate("wrong"))  # "Wrong password. 2 attempts remaining."
print(gate("wrong"))  # "Wrong password. 1 attempts remaining."
print(gate("hunter2"))  # "Access granted."
print(gate("wrong"))  # "Access granted."  (already logged in, stays granted)
gate2 = make_login_gate("secret", max_attempts=2)
print(gate2("wrong"))  # "Wrong password. 1 attempts remaining."
print(gate2("wrong"))  # "Locked out."
print(gate2("secret"))  # "Locked out."  (locked, no recovery)


gate3 = make_login_gate("password", max_attempts=3)
print(gate3("password"))  # Should be: "Access granted."










print("~~~~~~~~~~~~~~~~~Rate Limiter~~~~~~~~~~~~~~~~~")



def make_rate_limiter(max_calls):
    counter = 0
    def inner_make_rate_limiter(send):
        nonlocal counter
        if counter < max_calls:
            counter += 1
            return f"Sent: {send} ({counter}/{max_calls})"
        else:
            return "Rate limit exceeded"
    return inner_make_rate_limiter




send = make_rate_limiter(max_calls=3)
print(send("hello"))    # "Sent: hello (1/3)"
print(send("world"))    # "Sent: world (2/3)"
print(send("foo"))      # "Sent: foo (3/3)"
print(send("bar"))      # "Rate limit exceeded"
print(send("baz"))      # "Rate limit exceeded"














