from aiogram import types, Router, F
from aiogram.filters import Command

from keyboard.default_keyboard import main_keyboard

router = Router()
evos_logo = "https://ik.imagekit.io/b7mufga3n/photo_2025-10-07_16-16-01.jpg?updatedAt=1759835675499"


@router.message(F.text == "🏢 Kompaniya haqida")
async def start_message(message: types.Message):
    await message.answer_photo(photo=evos_logo, caption=f"""EVOS ® tez xizmat ko'rsatish restoranlari tarmog'i bir joyda turmaydi, siz uchun va siz bilan doimo o'sib boradi va rivojlanadi! Biz geografiyamizni kengaytiramiz va deyarli har oyda yangi filiallarni ochamiz.
Endi bizning tarmog'imizning O'zbekiston bo'ylab 50 dan ortiq filiali mavjud. Biz doimo jamoamizning bir qismi bo'lishni xohlaydigan va EVOS ® da o'z faoliyatini boshlashga tayyor bo'lgan dinamik va faol odamlarni qidiramiz.
EVOS ® –  bu ishonchli brenddir. EVOS ® da ishlash – barqaror daromad va martaba istiqbollari kafolati.
EVOS ® da o'z karyerangizni boshlang!""",
                               reply_markup=main_keyboard())

