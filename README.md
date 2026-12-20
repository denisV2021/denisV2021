# Денис Вячкилев — AI-разработчик

**RAG-ассистенты · LLM-интеграции · Telegram-боты**  
Python · GigaChat / OpenAI · ChromaDB · Weaviate · Pinecone · n8n · Docker

## О себе

Разрабатываю AI-ассистентов, которые отвечают по вашим документам, а не выдумывают.
Собираю систему целиком: загрузка и чанкинг документов, эмбеддинги, векторное хранилище,
поиск релевантных фрагментов и генерация ответа с опорой на источник.

Оцениваю результат измеримо: RAGAS-метрики, время ответа, качество поиска при разном `top_k`.
Делаю Telegram-ботов с памятью и RAG-поиском, автоматизирую индексацию через n8n и Docker.
Вторая специализация — встраиваемые системы: микроконтроллеры STM32 и AT32, FreeRTOS, C/C++.

## Навыки

### AI и LLM

- **RAG** — чанкинг, эмбеддинги, поиск по векторной базе, фильтры метаданных, цитирование источников
- **LLM** — GigaChat API, OpenAI API, LangChain, промпт-инжиниринг
- **Векторные хранилища** — ChromaDB, Weaviate, Pinecone
- **Эмбеддинги** — fastembed, sentence-transformers (локально, CPU)
- **Оценка качества** — RAGAS: faithfulness, answer relevancy, context precision
- **Оптимизация** — кеш ответов (SQLite, SHA-256), `top_k`, стоимость токенов
- **Автоматизация** — n8n, Docker, FastAPI, Selenium
- **Боты** — Telegram Bot API (aiogram, pyTelegramBotAPI), память диалога
- **Язык** — Python

### Embedded

- C/C++ (без STL), STM32F0 / AT32F407 (Cortex-M0 / Cortex-M4)
- FreeRTOS: задачи, очереди, семафоры, прерывания
- Периферия: ADC, USART, EXINT, GPIO, таймеры
- STM32F0 SPL, Artery AT32 SPL, CMSIS
- IAR Embedded Workbench

## Избранные проекты

| Проект | Что это | Стек |
|---|---|---|
| [**rag-assistant-gigachat**](https://github.com/denisV2021/rag-assistant-gigachat) | RAG-ассистент на GigaChat: 16 чанков в ChromaDB, локальные эмбеддинги 384 мерности, SQLite-кеш, вывод использованных источников | Python, GigaChat, fastembed |
| [**project_CompetitionMonitor**](https://github.com/denisV2021/project_CompetitionMonitor) | AI-анализатор конкурентов: скриншот сайта, текст или ссылка → разбор, оценки `design_score` и `animation_potential` | GigaChat vision, FastAPI, Selenium, PyQt6 |
| [**Voltmeter**](https://github.com/denisV2021/Voltmeter) | Вольтметр на STM32F051 + FreeRTOS: ADC1, USART1, разбор команд, светодиод | C++, STM32F0 SPL, IAR |
| [**counter**](https://github.com/denisV2021/counter) | Счётчик импульсов на AT32F407VGT7 + FreeRTOS: EXINT1, семафоры, очередь, передача по USART1 | C++, Artery SPL, IAR |

## Контакты

- **Email:** [bim4@yandex.ru](mailto:bim4@yandex.ru)
- **GitHub:** [@denisV2021](https://github.com/denisV2021)
- **FL.ru:** профиль — по запросу

## Статистика GitHub

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=denisV2021&show_icons=true&theme=tokyonight&hide_border=true&locale=ru" height="170" alt="Статистика GitHub" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=denisV2021&layout=compact&theme=tokyonight&hide_border=true&locale=ru" height="170" alt="Языки программирования" />
</p>

<p align="center">
  <img src="https://streak-stats.demolab.com?user=denisV2021&theme=tokyonight&hide_border=true&locale=ru" height="170" alt="Серия коммитов" />
</p>

<p align="center">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=denisV2021&theme=tokyo-night&hide_border=true" alt="График активности" />
</p>
