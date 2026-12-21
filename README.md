# ДЗ 4. Мониторинг модели credit-g

**[Открыть интерактивный отчёт Evidently](https://seatwoi-hash.github.io/hw4-ml-monitoring/drift_report.html)**

Откройте выполненный monitoring.ipynb в VS Code или Jupyter. Подробный отчёт Evidently находится в drift_report.html. Сеть для чтения данных не нужна. Файл credit-g.arff взят из [OpenML 31](https://www.openml.org/d/31), оригинал — Hans Hofmann, UCI German Credit.

## Повторный запуск на macOS с Docker Desktop

В терминале перейдите в каталог с этим README. Для новой копии проекта выполните

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Выберите .venv как ядро и выполните ячейки сверху вниз. Также можно сразу использовать готовый metrics.json. В первом терминале запустите

```bash
.venv/bin/python exporter.py
```

Экспортёр отдаёт только model_f1_score на порту 18004. Для доступа из Docker он слушает все интерфейсы. Во втором терминале в том же каталоге выполните

```bash
docker compose up -d
```

Проверьте [цель](http://localhost:19090/targets), затем в [Prometheus](http://localhost:19090/query) выполните запрос model_f1_score. Опрос идёт каждые 5 секунд. Посмотреть [алерты](http://localhost:19090/alerts) можно без настройки внешних уведомлений.

## Демонстрация

Выполняйте команды по одной. Дождитесь следующего опроса после каждого изменения.

- `echo reference > mode.txt` показывает исходное значение.
- `echo current > mode.txt` показывает результат после сдвига.
- `echo test > mode.txt` принудительно подставляет 0.50 для проверки алерта. Через 35–45 секунд проверьте состояние Firing.
- `echo current > mode.txt` возвращает измеренное значение. Если оно ниже порога, алерт сохранится.

Остановите экспортёр через Ctrl+C и выполните `docker compose down` в папке проекта. Эти команды относятся только к учебному проекту.

## Проверенный результат

В evidence/baseline.json и evidence/f1.json зафиксированы измерения 0,8442 и 0,7399. В evidence/alerts.json зафиксировано состояние firing. Подстановка тестового значения не потребовалась.

![Алерт в Prometheus](evidence/alert.png)
