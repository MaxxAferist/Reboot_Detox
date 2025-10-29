from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from telegram.ext import CallbackQueryHandler, CallbackContext
from telegram.ext import MessageHandler
from telegram.ext import filters
import os
from dotenv import load_dotenv
import config
from postgres_manager import PostgresManager


load_dotenv()
TG_BOT_TOKEN = config.TG_BOT_TOKEN
print(TG_BOT_TOKEN)


class Bot:
    def __init__(self):
        self.app = ApplicationBuilder().token(TG_BOT_TOKEN).build()

        self.PROCCESS_ADDING_HABIT = 1
        self.STEP_WRITING_NAME_HABIT = 1

        self.HARMFUL_HABIT_TYPE = 0
        self.HEALTHFUL_HABIT_TYPE = 1


        # self.db_manager = PostgresManager(
        #     config.DB_HOST,
        #     config.DB_PORT,
        #     config.DB_NAME,
        #     config.DB_USER,
        #     config.DB_PASSWORD
        # )

    def main(self):
        self.app.add_handler(CommandHandler("start", self.start))
        self.app.add_handler(CallbackQueryHandler(self.processInlineButtons))
        self.app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.textHandler))
        self.app.add_error_handler(self.errorHandler)

        # self.db_manager.createTables()
        # print("Tables were created")

        self.app.run_polling()


    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await self.deleteMessages(context)
        # print(update.message.chat_id) # get chat id
        
        text = "Привет. Ты хочешь добавить привычку или избавиться он неё?"
        keyboard = [[InlineKeyboardButton("Добавить", callback_data="add_habit_healthful"),
                     InlineKeyboardButton("Избавиться", callback_data="add_habit_harmful")]]
        inline_markup = InlineKeyboardMarkup(keyboard)

        start_msg = await update.message.reply_text(
            text=text,
            reply_markup=inline_markup
        )

        # if "noFirstMessage" not in context.user_data:
        #     context.user_data["noFirstMessage"] = True
        # else:
        #     context.user_data["needDeleteMessage"].append(start_msg)

    async def textHandler(self, update: Update, context: CallbackContext):
        if context.user_data["current_proccess"] == self.PROCCESS_ADDING_HABIT and context.user_data["current_step"] == self.STEP_WRITING_NAME_HABIT:
            habit_name = update.message.text
            context.user_data["adding_habit"][]


    async def processInlineButtons(self, update: Update, context: CallbackContext):
        query = update.callback_query
        await query.answer()
        data = query.data
        if data.startswith("add_habit"):
            await self.addingHabitType(query, context)
        # await query.message.delete()

    async def addingHabitType(self, query, context: CallbackContext):
        await query.message.delete()
        data = query.data
        context.user_data["current_proccess"] = self.PROCCESS_ADDING_HABIT
        context.user_data["adding_habit"] = {}
        type_habit = data.strip("add_habit")
        if type_habit == "healthful":
            context.user_data["adding_habit"]["type_habit"] = self.HEALTHFUL_HABIT_TYPE
        elif type_habit == "harmful":
            context.user_data["adding_habit"]["type_habit"] = self.HARMFUL_HABIT_TYPE
        
        text = "Напиши название привычки"
        await context.bot.send_message(
            chat_id=query.message.chat_id,
            text=text
        )
        context.user_data["current_step"] = self.STEP_WRITING_NAME_HABIT
            

    async def deleteMessages(self, context: ContextTypes.DEFAULT_TYPE):
        if "needDeleteMessage" in context.user_data:
            messages = context.user_data["needDeleteMessage"]
            for msg in messages:
                try:
                    await msg.delete()
                except Exception as e:
                    print("msg dont exist")
        context.user_data["needDeleteMessage"] = []

    async def errorHandler(self, update: Update, context: CallbackContext):
        try:
            raise context.error
        except Exception as e:
            print(f"Ошибка при обработке обновления: {e}")
            try:
                message = None
                if update.message:
                    message = update.message
                if update.callback_query.message:
                    message = update.callback_query.message
                if message:
                    print(f"Пользователь: {message.from_user.username}")
                    msg = await context.bot.send_message(
                        chat_id=message.chat_id,
                        text="Возникла ошибка... Нажми /start для исправления.\nЕсли не получилось - напиши @Aresen12"
                    )
                    context.user_data["needDeleteMessage"].append(msg)
            except Exception as e2:
                print(f"Ошибка при обработке ошибки при обработке обновления: {e2}")
        finally:
            pass

    def __del__(self):
        self.connection.close()



if __name__ == "__main__":
    bot = Bot()
    bot.main()