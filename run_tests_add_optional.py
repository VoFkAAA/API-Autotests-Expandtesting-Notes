# Время выполнения

import time

start_time = time.time()

# ... запуск тестов ...
# print ТОЛЬКО ПОСЛЕ тестов

print(f"\n⏱️ Время выполнения: {time.time() - start_time:.2f} сек")


# Сохранение результатов в файл

with open("test_results.txt", "w") as f:
    f.write(f"TOTAL PASSED: {passed}\n")
    f.write(f"TOTAL FAILED: {failed}\n")
    if failed_tests:
        f.write(f"FAILED: {', '.join(failed_tests)}\n")
