from dataclasses import dataclass
from typing import Callable, Set


@dataclass(frozen=True)
class View:
    key: str
    label: str
    icon: str
    roles: Set[str]
    loader: Callable[[], None]


def sales_view():
    from views.sales import render
    render()


def clients_view():
    from views.clients import render
    render()


def production_view():
    from views.production import render
    render()


def ml_view():
    from views.ml import render
    render()


VIEWS = [
    View(
        key="sales",
        label="Ventas",
        icon="🧾",
        roles={"admin", "sales"},
        loader=sales_view,
    ),
    View(
        key="clients",
        label="Clientes",
        icon="👥",
        roles={"admin", "clients"},
        loader=clients_view,
    ),
    View(
        key="production",
        label="Producción",
        icon="🏭",
        roles={"admin", "production"},
        loader=production_view,
    ),
    View(
        key="ml",
        label="ML",
        icon="🤖",
        roles={"admin", "ML"},
        loader=ml_view,
    ),
]