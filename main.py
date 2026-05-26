import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import InlineKeyboardBuilder

# !!! SHU YERLARINI O‘ZINGIZNIKI BILAN ALMASHTIRING !!!
BOT_TOKEN = 8824653298:"AAHNzuVQ2iKKb0TbGJg7Phz7SI6230uKhbo"
KANAL_ID = "-1001234567890"  # Kanalingiz ID si (IDni olish uchun kanalga @userinfobot ni qo'shing)
KANAL_LINK = "https://t.me/kanalingiz_yuzername"

# Kinolar bazasi (Kod: Kino_ID yoki Kino_Link)
KINOLAR = {
    "101": "https://t.me/kanalingiz_yuzername/12",  # 101 kod kiritilganda shu link boradi
    "102": "https://t.me/kanalingiz_yuzername/15",
    "103": "https://t.me/kanalingiz_yuzername/20"
}

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Kanaldagi a'zolikni tekshirish funksiyasi
async def check_sub(user_id: int) -> bool:
    try:
        member = await bot.get_chat_member(chat_id=KANAL_ID, user_id=user_id)
        if member.status in ["creator", "administrator", "member"]:
            return True
        return False
    except Exception:
        return False

# /start buyrug'i kelganda
@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    is_sub = await check_sub(message.from_user.id)
    
    if is_sub:
        await message.answer("Salom! Kino kodini yuboring, men sizga kinoni topib beraman. 🍿")
    else:
        kb = InlineKeyboardBuilder()
        kb.row(types.InlineKeyboardButton(text="Obuna bo'lish ➕", url=KANAL_LINK))
        kb.row(types.InlineKeyboardButton(text="Tekshirish 🔄", callback_data="check_subscription"))
        
        await message.answer("Kino ko'rish uchun quyidagi kanalga obuna bo'lishingiz shart! 👇", reply_markup=kb.as_markup())

# Tekshirish tugmasi bosilganda
@dp.callback_query(F.data == "check_subscription")
async def check_callback(callback: types.CallbackQuery):
    is_sub = await check_sub(callback.from_user.id)
    
    if is_sub:
        await callback.message.edit_text("Rahmat! Obuna tasdiqlandi. Endi kino kodini yuborishingiz mumkin. 🍿")
    else:
        await callback.answer("Siz hali kanalga a'zo bo'lmadingiz! ❌", show_alert=True)

# Kod kiritilganda kinoni berish
@dp.message()
async def get_kino(message: types.Message):
    is_sub = await check_sub(message.from_user.id)
    
    if not is_sub:
        kb = InlineKeyboardBuilder()
        kb.row(types.InlineKeyboardButton(text="Obuna bo'lish ➕", url=KANAL_LINK))
        kb.row(types.InlineKeyboardButton(text="Tekshirish 🔄", callback_data="check_subscription"))
        await message.answer("Avval kanalga a'zo bo'ling! 👇", reply_markup=kb.as_markup())
        return

    kod = message.text.strip()
    
    if kod in KINOLAR:
        await message.answer(f"🎬 Siz qidirgan kino topildi:\n👉 {KINOLAR[kod]}")
    else:
        await message.answer("Afsuski, bu kod bilan kino topilmadi. Qaytadan tekshirib ko'ring. 🔍")

if __name__ == "__main__":
    import asyncio
    asyncio.run(dp.start_polling(bot))
