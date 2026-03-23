from aiogram import Router, types, F

from keyboards.navigation import generate_navigation_kb

router = Router()


@router.callback_query(F.data.startswith("p:"))
async def works(callback: types.CallbackQuery):
    pos = callback.data.split(":")
    position = int(pos[-1])
    
    if position == 4:
        position = 0

    media = [
        types.InputMediaPhoto(media=types.FSInputFile("var1.jpg")),
        types.InputMediaPhoto(media=types.FSInputFile("var2.jpg")),
        types.InputMediaPhoto(media=types.FSInputFile("var3.jpg")),
        types.InputMediaPhoto(media=types.FSInputFile("var4.jpg"))
    ]
    
    if pos[1] == "right":
        position += 1
    elif pos[1] == "left":
        position -= 1
    
    await callback.message.edit_media(media[position], reply_markup=generate_navigation_kb(position, 4))

    
        
    