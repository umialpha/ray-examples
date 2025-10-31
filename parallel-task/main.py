import time
import ray

database = [
    "Learning", "Ray",
    "Flexible", "Distributed", "Python", "for", "Machine", "Learning"
]

@ray.remote
def retrieve(item):
    time.sleep(item / 10.)
    return item, database[item]


def print_runtime(input_data, start_time):
    print(f'Runtime: {time.time() - start_time:.2f} seconds, data:')
    print(*input_data, sep="\n")


start = time.time()
object_references = [
    retrieve.remote(item) for item in range(8)
]
data = ray.get(object_references)
print_runtime(data, start)

time.sleep(999999999)