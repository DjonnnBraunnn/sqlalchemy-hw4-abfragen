from sqlalchemy import func
from sqlalchemy.orm import Session
from .models import Category, Product

def print_categories_with_products(session: Session) -> None:
    print("\nЗадача 2: Список категорий с продуктами")
    categories = session.query(Category).order_by(Category.name).all()
    for cat in categories:
        print(f"- {cat.name} — {cat.description or ''}".rstrip())
        if not cat.products:
            print("    (нет продуктов)")
        else:
            for p in sorted(cat.products, key=lambda x: (x.name, float(x.price))):
                print(f"    • {p.name}: {float(p.price):.2f}")


def update_smartphone_price(session: Session, new_price: float = 349.99) -> None:
    print("\nЗадача 3: Обновляем цену 'Смартфон' → 349.99")
    smartphone = (
        session.query(Product)
        .filter(Product.name == "Смартфон")
        .order_by(Product.id.asc())
        .first()
    )
    if smartphone is None:
        print("   Продукт 'Смартфон' не найден.")
        return
    before = float(smartphone.price)
    smartphone.price = new_price
    session.commit()
    print(f"   OK: цена изменена {before:.2f} → {float(smartphone.price):.2f}")


def count_products_by_category(session: Session) -> None:
    print("\nЗадача 4: Количество продуктов в каждой категории")
    rows = (
        session.query(Category.name, func.count(Product.id))
        .join(Product, Product.category_id == Category.id)
        .group_by(Category.name)
        .order_by(Category.name)
        .all()
    )
    for name, cnt in rows:
        print(f"   {name}: {cnt}")


def categories_with_more_than_one_product(session: Session) -> None:
    print("\nЗадача 5: Категории с количеством продуктов > 1")
    rows = (
        session.query(Category.name, func.count(Product.id).label("total"))
        .join(Product, Product.category_id == Category.id)
        .group_by(Category.name)
        .having(func.count(Product.id) > 1)
        .order_by(Category.name)
        .all()
    )
    if not rows:
        print("   Нет категорий с более чем одним продуктом.")
    for name, total in rows:
        print(f"   {name}: {total}")
