from selenium.webdriver.common.by import By


class ConstructorLocators:
    # Кнопки навигации
    CONSTRUCTOR_BTN = (By.XPATH, "//a[contains(@href, '/') and contains(@class, 'AppHeader_header__link')]")
    ORDER_FEED_BTN = (By.XPATH, "//a[contains(@href, 'feed')]")

    # Вкладки категорий ингредиентов
    BUN_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab')]//span[text()='Булки']")
    SAUCE_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab')]//span[text()='Соусы']")
    FILLING_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab')]//span[text()='Начинки']")

    # Конкретные ингредиенты
    FLUORESCENT_BUN = (By.XPATH, "//img[@alt='Флюоресцентная булка R2-D3']/parent::a")
    KRATOR_BUN = (By.XPATH, "//img[@alt='Краторная булка N-200i']/parent::a")
    SPICY_SAUCE = (By.XPATH, "//img[@alt='Соус Spicy-X']/parent::a")

    # Любой ингредиент
    ANY_INGREDIENT = (By.XPATH, "//div[contains(@class, 'BurgerIngredient_ingredient')]")

    # Зоны конструктора
    BUN_DROP_ZONE = (By.XPATH, "//div[contains(@class, 'constructor-element_pos_top')]")
    INGREDIENT_DROP_ZONE = (By.XPATH, "//section[contains(@class, 'BurgerConstructor')]//div[contains(@class, 'basket')]")

    # Счётчик
    COUNTER_NUMBER = (By.XPATH, "//p[contains(@class, 'counter_counter__num')]")

    # Кнопка оформления заказа
    PLACE_ORDER_BTN = (By.XPATH, "//button[text()='Оформить заказ']")

    # Модальное окно заказа
    ORDER_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal_opened')]")
    ORDER_NUMBER = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title')]")

class IngredientModalLocators:
    MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal__container')]")
    CLOSE_BTN = (By.XPATH, "//h2[contains(text(), 'Детали ингредиента')]/ancestor::div[contains(@class, 'Modal_modal__')]//button")
    INGREDIENT_NAME = (By.XPATH, "//div[contains(@class, 'Modal_modal__')]//p[contains(@class, 'text_type_main-medium')]")


class OrderFeedLocators:
    # Счётчик "Выполнено за всё время"
    ALL_TIME_COUNTER = (By.XPATH, "//p[contains(text(), 'Выполнено за все время')]/following-sibling::p[contains(@class, 'OrderFeed_number')]")

    # Счётчик "Выполнено за сегодня"
    TODAY_COUNTER = (By.XPATH, "//p[contains(text(), 'Выполнено за сегодня')]/following-sibling::p[contains(@class, 'OrderFeed_number')]")

    # Список заказов в работе
    ORDERS_IN_WORK_LIST = (By.XPATH, "//p[contains(text(), 'В работе:')]")

    # Отдельные номера заказов в работе
    ORDERS_IN_WORK = (By.XPATH, "//p[contains(text(), 'В работе:')]/following-sibling::ul//li")


class LoginLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@type='email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")
    LOGIN_BTN = (By.XPATH, "//button[text()='Войти']")

class OrderModalLocators:
    MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal__container')]")
    ORDER_NUMBER = (By.XPATH, "//div[contains(@class, 'Modal_modal__container')]//h2[contains(@class, 'Modal_modal__title')]")
    CLOSE_BTN = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")

class AuthPageLocators:
    """Локаторы для страниц авторизации и регистрации"""
    
    # Страница регистрации
    REGISTER_NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    REGISTER_EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    REGISTER_PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    REGISTER_BTN = (By.XPATH, "//button[text()='Зарегистрироваться']")
    
    # Страница логина
    LOGIN_EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    LOGIN_PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    LOGIN_BTN = (By.XPATH, "//button[text()='Войти']")
    
    # Страница аккаунта
    ACCOUNT_LOGOUT_BTN = (By.XPATH, "//button[text()='Выход']")