class BotTexts:
    # Errors
    API_ERROR = "⚠️ Ошибка API: {status_code}"
    SERVICE_UNAVAILABLE = "🔌 Сервис временно недоступен. Попробуй позже."
    INVALID_HOURLY_RATE = "⚠️ Пожалуйста, введите ставку числом."
    INVALID_STAFF_NAME = "⚠️ Пожалуйста, напишите имя."
    REGISTRATION_ERROR = "⚠️ Ошибка регистрации: {status_code}"
    INVALID_NEW_STAFF_NAME = "⚠️ Пожалуйста, введите новое имя."
    INVALID_HOURLY_RATE = "⚠️ Введите часовую ставку целым положительным числом."
    HOURLY_RATE_MUST_BE_POSITIVE = "⚠️ Ставка должна быть больше нуля."
    SAVE_CHANGES_ERROR = "⚠️ Не удалось сохранить изменения. Попробуйте позже."
    USER_NOT_FOUND = "⚠️ Пользователь не найден."

    STAFF_NAME_UPDATED_SUCCESS = "Имя в графике успешно изменено!"
    STAFF_NAME_RESULT = "Новое имя: {staff_name}"
    HOURLY_RATE_UPDATED_SUCCESS = "Часовая ставка успешно изменена!"
    HOURLY_RATE_RESULT = "Новая ставка: {hourly_rate} ₽/час"

    PROFILE_UPDATE_RESULT = (
        "✅ {success_text}\n\n"
        "{result_text}\n\n"
        "📋 Выберите нужный раздел:"
    )

    SHIFT_MODE_AI = (
        "🤖 **Вы выбрали добавление смен с помощью ИИ**\n\n"
        "📸 Отправьте фотографию или файл с вашим рабочим графиком, "
        "а я распознаю смены автоматически.\n\n"
        "📅 Если хотите указать месяц, за который отправляете график, "
        "нажмите «Выбрать месяц».\n\n"
        "▶️ Если нажмёте «Продолжить», будет выбран текущий месяц."
    )

    AI_SELECT_MONTH = (
        "📅 **Выберите месяц графика**\n\n"
        "Укажите месяц, за который хотите добавить рабочие смены.\n\n"
    )

    AI_CONTINUE_CURRENT_MONTH = (
        "📅 **Выбран текущий месяц**\n\n"
        "Теперь отправьте фотографию или файл с вашим рабочим графиком.\n\n"
        "🤖 Я распознаю смены автоматически и покажу результат "
        "для подтверждения перед добавлением."
    )

    # Registration
    @staticmethod
    def welcome(first_name: str) -> str:
        return (
            f"👋 Привет, {first_name}!\n\n"
            "Для регистрации необходимо\n"
            "ввести свою часовую оплату."
        )

    @staticmethod
    def hourly_rate_saved(hourly_rate: int) -> str:
        return (
            f"✅ Отлично, записали ставку — {hourly_rate} руб./ч.\n"
            "Остался последний вопрос:\n"
            "Под каким именем вы указаны в рабочем графике?"
        )

    REGISTRATION_SUCCESS = (
        "✅ Регистрация успешно завершена!\n"
        "🎉 Добро пожаловать в Shiftly."
    )

    # Main menu
    @staticmethod
    def welcome_back(first_name: str) -> str:
        return (
            f"👋 С возвращением, {first_name}!\n"
            "📋 Выбери действие:"
        )

    @staticmethod
    def profile_info(staff_name: str, hourly_rate: int) -> str:
        return (
            "👤 Информация профиля:\n\n"
            f"📝 Имя в графике: {staff_name}\n"
            f"💰 Часовая ставка: {hourly_rate} ₽/час"
        )

    @staticmethod
    def edit_staff_name(current_name: str) -> str:
        return (
            "✏️ Изменение имени в графике\n\n"
            f"Текущее имя: {current_name}\n\n"
            "📝 Введите новое имя, под которым Вы указаны "
            "в рабочем графике."
        )

    @staticmethod
    def edit_hourly_rate(hourly_rate: int) -> str:
        return (
            "💰 Изменение часовой ставки\n\n"
            f"Текущая ставка: {hourly_rate} ₽/час\n\n"
            "📝 Введите новую часовую ставку числом."
        )

    @staticmethod
    def profile_update_result(
        success_text: str,
        result_text: str,
    ) -> str:
        return (
            f"✅ {success_text}\n\n"
            f"{result_text}\n\n"
            "📋 Выберите нужный раздел:"
        )