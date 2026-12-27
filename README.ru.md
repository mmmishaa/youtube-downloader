# YouTube Downloader

[English](README.md) | **Русский**

## Описание
Программа скачивает аудио и видео дорожки с YouTube в любом выбранном качестве, используя модуль `yt_dlp`. Скрипт позволяет вручную выбирать ID форматов и объединяет их в один `.mkv` файл с помощью `ffmpeg`.

## Требования
- **Рекомендуется**: [uv](https://docs.astral.sh/uv/) — сам установит Python нужной версии и зависимости.
- **Альтернатива**: **Python 3.10+** с `pip`.

## Использование

### Скачать репозиторий
Клонируйте только последнюю версию (без всей истории коммитов) и перейдите в папку проекта:
```bash
git clone --depth 1 -b main https://github.com/mmmishaa/youtube-downloader.git
cd youtube-downloader
```
> Если Git не установлен, нажмите на GitHub **Code -> Download ZIP**, распакуйте архив и откройте терминал в этой папке.

### Вариант 1 — через `uv` (рекомендуется, Windows / macOS / Linux)
1. Установить `uv` (если ещё не стоит)

   Windows (PowerShell):
   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

   Linux / macOS:
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

   После установки перезапустить терминал.

2. Запустите скрипт одной командой:
```bash
uv run yt_downloader.py
```

### Вариант 2 — через `pip`
1. Создайте и активируйте виртуальное окружение:
```bash
python -m venv .venv
```
   - **Windows (PowerShell)**: `.venv\Scripts\Activate.ps1`
   - **macOS / Linux**: `source .venv/bin/activate`

2. Установите зависимости:
```bash
python -m pip install -r requirements.txt
```

3. Запустите скрипт:
```bash
python yt_downloader.py
```

### Дальнейшие шаги
1. При запуске скрипт автоматически обновит `yt-dlp` и при необходимости скачает `ffmpeg` и `deno`.
2. Следуйте инструкциям программы:
   **Enter video URL**: Вставьте ссылку на видео.  
   **Enter Video ID / Audio ID**: Введите выбранные номера из списков.  
3. Готовый файл появится в папке `Downloads/` в корне проекта.

## Cookies (если YouTube просит войти в аккаунт)
Если появляется ошибка `Sign in to confirm you're not a bot`, YouTube требует авторизацию для вашего текущего IP (часто бывает с VPN или IP дата-центров).

1. Откройте окно инкогнито / приватный режим в браузере (желательно использовать отдельный, не основной аккаунт Google).
2. Войдите в аккаунт на `https://www.youtube.com`.
3. Экспортируйте cookies в формате **Netscape** в файл `cookies.txt` с помощью расширения для браузера:
   - **Chrome / Edge / Brave**: *Get cookies.txt LOCALLY*
   - **Firefox**: *cookies.txt*
4. Закройте окно инкогнито, **не нажимая «Выйти»** (так сессия проживёт гораздо дольше).
5. Положите `cookies.txt` в корень проекта (рядом с `yt_downloader.py`). Скрипт автоматически подхватит его при запуске.

> **Безопасность:** файл `cookies.txt` даёт доступ к вашему аккаунту. Он уже добавлен в `.gitignore` — никому его не передавайте и не коммитьте в Git.
