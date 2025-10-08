from aiogram import types, Router, F


from keyboard.default_keyboard import filial_keyboard

router = Router()
evos_logo = "https://ik.imagekit.io/b7mufga3n/photo_2025-10-07_16-30-51.jpg?updatedAt=1759836315568"


@router.message(F.text == "📍 Fililallar")
async def start_message(message: types.Message):
    await message.answer_photo(photo=evos_logo, caption=f"""EVOS - O'zbekistondagi eng yirik fastfud kompaniyasi. Ayni paytda 49 ta chakana savdo shoxobchasi va zamonaviy diversifikatsiyalangan ishlab chiqarish ochiq.

Kompaniya xodimlari birgalikda rivojlanib, kundan -kunga o'sib borayotgan katta oila. EVOS har kuni kengayib bormoqda, bugungi kunda bizda bir yarim mingdan ortiq odam bor. Bizning jamoamizga a'zo bo'ling, EVOS oilasiga xush kelibsiz!""",
                               reply_markup=filial_keyboard())

