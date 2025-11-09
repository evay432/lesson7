#class Counter:
    # def self.i+=15+self.i
       #return self.i
#a = Counter()

#b = 0

#while b<1000:
    #b = next(a)
   # print(b)

def generator(number, max_degree):
    i=0
    for _ in range(max_degree):
        yield number*i
        i+=1
res = generator(2, 500)
print(res)
for a in res:
    print(a)


def checker(function):
    def checker(expression):
        try:
            result = function(expression)
        except Exception as exc:
            print(f"We have problems {exc}")
        else:
            print(f"No problems. Result – {result}")

    return checker


@checker
def calculate(expression):
    return eval(expression)


calculate("2+2")


class Test:
    def __init__(self):
        self.a = 1
    def __call__(self, *args, **kwargs):
        self.a*=10
        return self.a
test = Test()


print(test())
print(test())
print(test())
print(test())
print(test())
