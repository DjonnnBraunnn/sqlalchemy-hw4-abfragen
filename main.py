from app.db import engine, Base, SessionLocal
from app.seed import seed_initial_data
from app.queries import (
    print_categories_with_products,
    update_smartphone_price,
    count_products_by_category,
    categories_with_more_than_one_product,
)

def main():
    Base.metadata.create_all(engine)
    session = SessionLocal()

    # 1) seed
    seed_initial_data(session)

    # 2) read
    print_categories_with_products(session)

    # 3) update
    update_smartphone_price(session, new_price=349.99)

    # Проверка изменения в "Электроника"
    print("\nПроверка обновления цены (категория 'Электроника'):")
    from app.models import Category
    electronics = session.query(Category).filter_by(name="Электроника").one()
    for p in sorted(electronics.products, key=lambda x: x.name):
        print(f"    • {p.name}: {float(p.price):.2f}")

    # 4) GROUP BY
    count_products_by_category(session)

    # 5) HAVING
    categories_with_more_than_one_product(session)


if __name__ == "__main__":
    main()
