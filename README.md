# Java: шаг за шагом

**120 уроков на русском · Java 21 · от первой строки к самостоятельным проектам**

Курс для тех, кто никогда не программировал. Не нужно знать английские термины заранее: они объясняются там, где появляются.

## Как учиться

1. Начни с [первого урока](lessons/01-beginner/01.md).
2. Прочитай объяснение, набери пример руками и запусти.
3. Выполни задание до открытия решения. Если застрял, начни с подсказки.
4. Переходи дальше, когда можешь объяснить свой код и изменить его.

Ориентир — 30–60 минут в день. Сложные уроки и проекты можно разбивать на несколько занятий.

## Перед началом

Установи JDK 21 (не только среду запуска), проверь команды `java -version` и `javac -version`. Подробности — в первом уроке.
Сохраняй каждый самостоятельный пример в отдельной папке как `Main.java` и запускай из терминала:

```bash
javac --release 21 -encoding UTF-8 Main.java
java Main
```

Java и JavaScript — разные языки. Этот курс именно о Java, включая основы серверной разработки, а не о дизайне веб-страниц.

## Оглавление

### Уровень 1. Старт с нуля (8 страниц)

Первые программы, ввод, условия, циклы, методы и калькулятор.

- [01. Первая программа на Java](lessons/01-beginner/01.md)
- [02. Переменные и типы данных](lessons/01-beginner/02.md)
- [03. Арифметика и выражения](lessons/01-beginner/03.md)
- [04. Ввод данных с клавиатуры](lessons/01-beginner/04.md)
- [05. Условия if и else](lessons/01-beginner/05.md)
- [06. Циклы for и while](lessons/01-beginner/06.md)
- [07. Простые методы](lessons/01-beginner/07.md)
- [08. Итоговый проект: консольный калькулятор](lessons/01-beginner/08.md)

### Уровень 2. Основы Java (16 страниц)

Массивы, строки, классы, ООП, исключения и коллекции.

- [Урок 1. Массивы](lessons/02-core/01.md)
- [Урок 2. Двумерные массивы](lessons/02-core/02.md)
- [Урок 3. Строки: String](lessons/02-core/03.md)
- [Урок 4. Методы и передача параметров](lessons/02-core/04.md)
- [Урок 5. Отладка программы](lessons/02-core/05.md)
- [Урок 6. Классы и объекты](lessons/02-core/06.md)
- [Урок 7. Конструкторы и this](lessons/02-core/07.md)
- [Урок 8. Инкапсуляция](lessons/02-core/08.md)
- [Урок 9. static и final](lessons/02-core/09.md)
- [Урок 10. Перечисления: enum](lessons/02-core/10.md)
- [Урок 11. Наследование](lessons/02-core/11.md)
- [Урок 12. Интерфейсы](lessons/02-core/12.md)
- [Урок 13. Полиморфизм](lessons/02-core/13.md)
- [Урок 14. Исключения: try, catch, throw](lessons/02-core/14.md)
- [Урок 15. Списки: ArrayList](lessons/02-core/15.md)
- [Урок 16. Мини-проект: список учебных задач](lessons/02-core/16.md)

### Уровень 3. Уверенная Java (32 страницы)

Generics, коллекции, Stream API, файлы, время и тестирование.

- [Урок 01. Обобщённый класс Box](lessons/03-advanced/01.md)
- [Урок 02. Обобщённый метод](lessons/03-advanced/02.md)
- [Урок 03. Ограничение типа: extends](lessons/03-advanced/03.md)
- [Урок 04. Wildcard: ? extends и ? super](lessons/03-advanced/04.md)
- [Урок 05. List: упорядоченная коллекция](lessons/03-advanced/05.md)
- [Урок 06. Set: уникальные элементы](lessons/03-advanced/06.md)
- [Урок 07. Map: ключ и значение](lessons/03-advanced/07.md)
- [Урок 08. Queue: очередь FIFO](lessons/03-advanced/08.md)
- [Урок 09. Deque: два конца и стек](lessons/03-advanced/09.md)
- [Урок 10. Сравнение и сортировка](lessons/03-advanced/10.md)
- [Урок 11. Iterator: безопасное удаление](lessons/03-advanced/11.md)
- [Урок 12. Лямбда и функциональный интерфейс](lessons/03-advanced/12.md)
- [Урок 13. Ссылки на методы](lessons/03-advanced/13.md)
- [Урок 14. Predicate, Function и Consumer](lessons/03-advanced/14.md)
- [Урок 15. Stream: filter и map](lessons/03-advanced/15.md)
- [Урок 16. Stream: count, sum и reduce](lessons/03-advanced/16.md)
- [Урок 17. Stream: distinct, sorted и limit](lessons/03-advanced/17.md)
- [Урок 18. Collectors: группировка](lessons/03-advanced/18.md)
- [Урок 19. Optional: результат может отсутствовать](lessons/03-advanced/19.md)
- [Урок 20. Record: компактная модель данных](lessons/03-advanced/20.md)
- [Урок 21. Path и Files: безопасный первый файл](lessons/03-advanced/21.md)
- [Урок 22. Текстовые файлы и UTF-8](lessons/03-advanced/22.md)
- [Урок 23. Чтение строк и try-with-resources](lessons/03-advanced/23.md)
- [Урок 24. Чтение чисел из файла: ошибки данных](lessons/03-advanced/24.md)
- [Урок 25. java.time: LocalDate и LocalDateTime](lessons/03-advanced/25.md)
- [Урок 26. Часовые пояса и Duration](lessons/03-advanced/26.md)
- [Урок 27. Assertions: проверяем предположения](lessons/03-advanced/27.md)
- [Урок 28. Модульные тесты без зависимостей](lessons/03-advanced/28.md)
- [Урок 29. Рефакторинг: разделение обязанностей](lessons/03-advanced/29.md)
- [Урок 30. Мини-проект 1/3: модель списка дел](lessons/03-advanced/30.md)
- [Урок 31. Мини-проект 2/3: сохранение задач](lessons/03-advanced/31.md)
- [Урок 32. Мини-проект 3/3: проверка и итог](lessons/03-advanced/32.md)

### Уровень 4. Продвинутая Java (64 страницы)

Проектирование, многопоточность, HTTP, архитектура и завершение проекта.

- [01. Инварианты класса: защищаем состояние](lessons/04-pro/01.md)
- [02. Композиция вместо лишнего наследования](lessons/04-pro/02.md)
- [03. Неизменяемые объекты и защитные копии](lessons/04-pro/03.md)
- [04. equals и hashCode: логическое равенство](lessons/04-pro/04.md)
- [05. Comparable и Comparator: контракт сортировки](lessons/04-pro/05.md)
- [06. Sealed-типы и исчерпывающий switch Java 21](lessons/04-pro/06.md)
- [07. Продвинутые generics: PECS и wildcard](lessons/04-pro/07.md)
- [08. Ограничения типов: generic-алгоритмы](lessons/04-pro/08.md)
- [09. Проектирование исключений](lessons/04-pro/09.md)
- [10. Try-with-resources и подавленные исключения](lessons/04-pro/10.md)
- [11. BigDecimal: точные деньги и округление](lessons/04-pro/11.md)
- [12. Регулярные выражения, Pattern и Matcher](lessons/04-pro/12.md)
- [13. Unicode и нормализация строк](lessons/04-pro/13.md)
- [14. Локаль: отображаем данные, не меняя их смысл](lessons/04-pro/14.md)
- [15. Date/time: зона, момент времени и DST](lessons/04-pro/15.md)
- [16. Файловый ввод/вывод: потоковая обработка](lessons/04-pro/16.md)
- [17. Properties: конфигурация с проверками](lessons/04-pro/17.md)
- [18. Сохранение данных: явные форматы вместо сериализации объектов](lessons/04-pro/18.md)
- [19. Паттерн Strategy: сменяемые алгоритмы](lessons/04-pro/19.md)
- [20. Factory: отделяем создание объектов от использования](lessons/04-pro/20.md)
- [21. Adapter: соединяем несовместимые интерфейсы](lessons/04-pro/21.md)
- [22. Тестируемость: внедрение зависимостей и детерминированные тесты](lessons/04-pro/22.md)
- [Урок 23. Потоки: Thread, start и join](lessons/04-pro/23.md)
- [Урок 24. Runnable: задача отдельно от потока](lessons/04-pro/24.md)
- [Урок 25. Прерывание: корректная остановка задачи](lessons/04-pro/25.md)
- [Урок 26. Race condition и synchronized](lessons/04-pro/26.md)
- [Урок 27. volatile: видимость и границы атомарности](lessons/04-pro/27.md)
- [Урок 28. AtomicInteger и compareAndSet](lessons/04-pro/28.md)
- [Урок 29. ReentrantLock: явное управление захватом](lessons/04-pro/29.md)
- [Урок 30. ExecutorService: управляемый пул](lessons/04-pro/30.md)
- [Урок 31. Future, Callable и timeout](lessons/04-pro/31.md)
- [Урок 32. CompletableFuture: композиция шагов](lessons/04-pro/32.md)
- [Урок 33. Виртуальные потоки Java 21](lessons/04-pro/33.md)
- [Урок 34. ConcurrentHashMap и CopyOnWriteArrayList](lessons/04-pro/34.md)
- [Урок 35. Producer–Consumer: BlockingQueue и backpressure](lessons/04-pro/35.md)
- [Урок 36. Неизменяемость: безопасная передача состояния](lessons/04-pro/36.md)
- [Урок 37. Parallel Stream: когда параллельность полезна](lessons/04-pro/37.md)
- [Урок 38. Микробенчмаркинг: измерения без самообмана](lessons/04-pro/38.md)
- [Урок 39. URI и HTTP: адрес, запрос, ответ](lessons/04-pro/39.md)
- [Урок 40. HttpClient: синхронные запросы и таймауты](lessons/04-pro/40.md)
- [Урок 41. JSON: структура, кодирование и границы мини-парсера](lessons/04-pro/41.md)
- [Урок 42. Тестирование конкурентного кода](lessons/04-pro/42.md)
- [Урок 43. Deadlock: распознать и избежать без подвисания](lessons/04-pro/43.md)
- [Урок 44. Мини-проект: параллельная проверка пакета заданий](lessons/04-pro/44.md)
- [Урок 45. Архитектура приложения: от входа к предметной области](lessons/04-pro/45.md)
- [Урок 46. DTO, service и repository: явные контракты](lessons/04-pro/46.md)
- [Урок 47. Валидация: собрать понятные ошибки](lessons/04-pro/47.md)
- [Урок 48. Конфигурация: параметры вне исходного кода](lessons/04-pro/48.md)
- [Урок 49. Логирование: события и уровни](lessons/04-pro/49.md)
- [Урок 50. Maven и Gradle: из исходников в артефакт](lessons/04-pro/50.md)
- [Урок 51. Unit-тест: один контракт и независимая проверка](lessons/04-pro/51.md)
- [Урок 52. Integration-тест: проверяем связку компонентов](lessons/04-pro/52.md)
- [Урок 53. SQL: схемы, ограничения и выборки](lessons/04-pro/53.md)
- [Урок 54. JDBC: подготовленные запросы и транзакции](lessons/04-pro/54.md)
- [Урок 55. Локальный HTTP-сервер на JDK 21](lessons/04-pro/55.md)
- [Урок 56. REST: ресурсы, методы и статусы](lessons/04-pro/56.md)
- [Урок 57. Обработка ошибок: домен, сервис, граница](lessons/04-pro/57.md)
- [Урок 58. Безопасность: ввод, секреты и парольные данные](lessons/04-pro/58.md)
- [Урок 59. Git и CI: проверка каждого изменения](lessons/04-pro/59.md)
- [Урок 60. Производительность: сначала измерение, потом оптимизация](lessons/04-pro/60.md)
- [Урок 61. Профилирование: Java Flight Recorder](lessons/04-pro/61.md)
- [Урок 62. Heap и GC: жизненный цикл объектов](lessons/04-pro/62.md)
- [Урок 63. Чистый код: изменять без потери поведения](lessons/04-pro/63.md)
- [Урок 64. Итоговый проект: локальный сервис задач](lessons/04-pro/64.md)

## Источники и документация

- [Dev.java — обучение Java](https://dev.java/learn/)
- [Документация JDK 21](https://docs.oracle.com/en/java/javase/21/)
- [Справочник API Java 21](https://docs.oracle.com/en/java/javase/21/docs/api/index.html)
- [Спецификация языка Java 21](https://docs.oracle.com/javase/specs/jls/se21/html/)

## Проверка примеров

Автоматическая проверка компилирует самостоятельные блоки Java в изолированных папках. Для запуска локально: `python3 scripts/check_examples.py`.

Если обнаружишь неточность, открой Issue с номером урока, ожидаемым и фактическим результатом.
