import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from config import TELEGRAM_TOKEN
from utils import kirim_payload_ke_server

# --- IMPORT FILE DENGAN NAMA BARU ---
import tombol_1_scenario_login    # Mengarah ke tombol_1_scenario_login.py
import tombol_2_scenario_jadwal   # Mengarah ke tombol_2_scenario_jadwal.py

# Inisialisasi Bot
bot = telebot.TeleBot(TELEGRAM_TOKEN)

def main_menu_keyboard():
    markup = InlineKeyboardMarkup()
    markup.row_width = 1
    
    # Tombol Menu
    markup.add(
        InlineKeyboardButton("🔑 1. Login User 101", callback_data="btn_login"),
        InlineKeyboardButton("📅 2. Cek Jadwal (1 -> 4)", callback_data="btn_cek_jadwal")
    )
    
    return markup

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, 
                 "🤖 **REMOTE CONTROL MODULAR**\n"
                 "File terurut rapi: tombol_1, tombol_2, dst.",
                 reply_markup=main_menu_keyboard())

@bot.callback_query_handler(func=lambda call: True)
def callback_router(call):
    action = call.data
    chat_id = call.message.chat.id
    
    if action == "btn_login":
        bot.answer_callback_query(call.id, "Running Login...")
        # Panggil fungsi dari file baru
        tombol_1_scenario_login.jalankan(bot, chat_id)
        
    elif action == "btn_cek_jadwal":
        bot.answer_callback_query(call.id, "Running Jadwal...")
        # Panggil fungsi dari file baru
        tombol_2_scenario_jadwal.jalankan(bot, chat_id)

if __name__ == "__main__":
    print("📡 Remote Control Berjalan...")
    print("👉 Jalankan: python main.py")
    bot.infinity_polling()