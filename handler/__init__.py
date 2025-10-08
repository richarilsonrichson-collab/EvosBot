from aiogram import Router
from handler.users import help, start, menu,about_company,filiallar


def setup_message_router():
    router = Router()
    router.include_router(start.router)
    router.include_router(help.router)
    router.include_router(menu.router)
    router.include_router(about_company.router)
    router.include_router(filiallar.router)

    return router