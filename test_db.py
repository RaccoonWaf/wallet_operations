from sqlalchemy import create_engine, text

# Принудительно IPv4 + trust
engine = create_engine(
    "postgresql+psycopg2://postgres@127.0.0.1:5432/wallets",
    echo=True
)

try:
    with engine.connect() as conn:
        print("✅ Подключение успешно!")
        print("База данных:", conn.execute(text("SELECT current_database();")).scalar())
        print("Версия PostgreSQL:", conn.execute(text("SELECT version();")).scalar())
except Exception as e:
    print("❌ Ошибка:", e)
    if hasattr(e, 'orig'):
        print("Детали от PostgreSQL:", e.orig)