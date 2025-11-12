from sqlalchemy.orm import Session
from .models import Category, Product

def seed_initial_data(session: Session) -> None:
    """Задача 1: добавить категории и продукты из условия.
    Повторный запуск безопасен: запись создаётся только если её ещё нет.
    """
    categories_spec = [
        {"name": "Электроника", "description": "Гаджеты и устройства."},
        {"name": "Книги", "description": "Печатные книги и электронные книги."},
        {"name": "Одежда", "description": "Одежда для мужчин и женщин."},
    ]

    name_to_obj: dict[str, Category] = {}
    for data in categories_spec:
        name = data["name"]
        obj = session.query(Category).filter_by(name=name).one_or_none()
        if obj is None:
            obj = Category(**data)
            session.add(obj)
        name_to_obj[name] = obj
    session.flush()  # чтобы появились id

    products_spec = [
        {"name": "Смартфон", "price": 299.99, "in_stock": True, "category_name": "Электроника"},
        {"name": "Ноутбук", "price": 499.99, "in_stock": True, "category_name": "Электроника"},
        {"name": "Научно-фантастический роман", "price": 15.99, "in_stock": True, "category_name": "Книги"},
        {"name": "Джинсы", "price": 40.50, "in_stock": True, "category_name": "Одежда"},
        {"name": "Футболка", "price": 20.00, "in_stock": True, "category_name": "Одежда"},
    ]

    for data in products_spec:
        cat = name_to_obj[data["category_name"]]
        exists = session.query(Product).filter_by(name=data["name"], category_id=cat.id).one_or_none()
        if exists is None:
            session.add(Product(name=data["name"], price=data["price"], in_stock=data["in_stock"], category=cat))

    session.commit()
