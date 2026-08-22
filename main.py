import os
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDButton, MDButtonText
from kivymd.uix.label import MDLabel
from kivymd.uix.dialog import (
    MDDialog,
    MDDialogHeadlineText,
    MDDialogSupportingText,
    MDDialogButtonContainer,
)
from kivy.core.text import LabelBase

class ConfessionApp(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "Pink"
        self.theme_cls.theme_style = "Light"

        screen = MDScreen()

        # စာသားများ (စုစုပေါင်း ၅ ဆင့် ခွဲထားပါသည်)
        self.messages = [
            # အပိုင်း ၁
            "အမှန်တိုင်းပြောရမယ်ဆိုရင်လေ မင်းငါ့ကိုစနေတဲ့ မြန်မာ ကို ငါ မကြိုက်တော့တာ ကြာ ပြီသိလား , "
            "မင်းကတော့ ပြောမှာပေါ့ကွာ ငါကိုစတော့ ပျော်နေတယ်ဘာညာ ပေါ့ တကယ်တမ်း ငါရင်ထဲမှာ ရှိနေတဲ့ သူက "
            "ဘယ်သူလို့ထင်လည်း အဲ့တာ မင်းပဲ ငါစနေတာမဟုတ်ဘူးနော် မင်းကပြောချင်တာရှိတယ်မလား raya ကိုငါမင်းကိုစနေတာ "
            "အဲ့တာက တကယ်စချင်လို့စတာ တကယ်မဟုတ်ပါဘူးကွာ...",

            # အပိုင်း ၂
            "ငါမင်းကိုဖွင့်မပြောဖြစ်နေတာက မင်းလက်မခံနိုင်ဘူးဆိုတာသိလို့ ပြီးတော့ မင်းသူငယ်ချင်းကိုကြိုက်ခဲ့တာဆိုပြီ "
            "ငါကိုတစ်မျိုးထင်မှာဆိုးလို့လည်းပါတယ် ငါအခုမင်းကိုဖွင့်ပြောတယ်ဆိုတာကလည် သတိရှိလို့တော့မဟုတ်ဘူး "
            "ငါ့ရင်ထဲက တောင်းဆိုနေလို့ပါဗျာ ငါမင်းကိုဘယ်လောက်စွဲလမ်းနေလည်းဆိုရင် အိမ်မက်တွေထဲမှာပါ ပါလာတဲ့ အထိဘဲ...",

            # အပိုင်း ၃
            "ဟာသတစ်ခုလည်းရှိတယ် အဲ့နေ့ညပေါ့ ငါမနက်ဖြန်ကျရင် မင်းကိုဖွင့်ပြောမယ်ဆိုပြီး တွေးပြီး အိပ်လိုက်တာ "
            "အိမ်မက်ထဲမှာမင်းကငါ့ကိုငြင်းသွားကော အပြင်မှာတကယ်ဖြစ်မယ့်ဟာလားဆိုပြီးငါကငိုရမှာလားရီရမှာလားတွေဖြစ်ကုန်းတယ် "
            "အခုတော့ ငါ ဖွင့်ပြောမယ်ဟာ ငါမင်းကိုဘယ်တော့မှ ကြိုက်တယ် လို့ပြောဘူး ကြိုက်တယ်ဆိုတာတန်းဖိုးနည်းသလိုခံစားရတယ်ကွာ "
            "ငါ့အတွက် မင်းကတော့ တစ်ယောက်ထဲရှိနေမယ့် နတ်သမီးလေးတစ်ယောက်လို ငါ့ရင်ထဲမှာ တောက်ပပြီး တောင်းဆိုနေတဲ့ "
            "တစ်ယောက်ထဲသောသူဖြစ်နေပြီဟ",

            # အပိုင်း ၄ မလာခင် - မင်းကို ဘယ်လောက်ထိ ချစ်လဲဆိုတဲ့ စာသားအရှည်
            "မင်းအပြုံးတွေက ပျားရည်ထက်ချိုနေတာတော့ အမှန်ပဲဗျ မင်းပြုံးရင် မျက်နှာလည်းနီလာတဲ့ အမူရာလေးတွေ "
            "မင်းမျက်ဝန်းတွေက ငါ့ကို စွဲလမ်းမိတဲ့အကြောင်းတွေပဲ မင်းကိုချစ်တဲ့စိတ်ကလွှမ်းမိုးလာတဲ့အခါမှာ မင်းကိုပဲမြင်နေမိတယ် "
            "မင်းအကြောင်းတွေးပြီးပြုံးနေမိတယ်ကွာ တစ်ခါတစ်လေအရူးကြီးတစ်ယောက်ကျနေတာပဲ ကိုယ်ဘာကိုတွေပြုံးနေမိတာ "
            "အခုပြောပြတာတောင် အသေးအမွှားလေးပဲရှိသေးတယ်ကွ",

            # အပိုင်း ၄ - နောက်ဆုံး ရင်ဖွင့်စကား
            "မင်းသဘောပါသံစဉ် မင်းမလက်ခံရင်လည်းရပါတယ် ငါက ငါ့ရင်ထဲကစကားကို ရင်ဖွင့်ချင်ရုံသက်သက်ပါ "
            "မင်းလက်ခံရင်တော့လည်း မင်းငါ့ကို ယုံကြည်လို့ရပါတယ် ငါကသူများတွေလို ချောတဲ့ထဲလည်းမပါဘူး အရပ်ကလည်းပုပါသေးတယ် "
            "ဒါပေမယ့် ငါ့မှာ မင်းကိုသူများတွေထက်သာမယ့် အချစ်စစ်ဆိုတဲ့အရာလေးရှိပါတယ် ငါမင်းကို PLAY မယ် လို့လည်းမထင်ပါနဲ့ "
            "ဘာဖြစ်လို့လည်းဆိုတော့ မင်းPLAY မှ ငါ က ခံရမယ့်ကောင်ဖြစ်နေလို့ပါ"
        ]

        self.current_step = 0

        # စခရင်ပေါ်မှ စာသား
        self.title_label = MDLabel(
            text="သံစဉ် ငါအတည်ပြောတာနော် မင်းယုံပေးကွာ",
            halign="center",
            pos_hint={"center_x": 0.5, "center_y": 0.7}
        )

        # နှိပ်ရမည့် ခလုတ်
        self.btn = MDButton(
            MDButtonText(text="ဒီမှာ နှိပ်ပြီး ဖတ်ကြည့်ပါ"),
            pos_hint={"center_x": 0.5, "center_y": 0.4},
            on_release=self.start_dialog
        )

        screen.add_widget(self.title_label)
        screen.add_widget(self.btn)
        return screen

    def start_dialog(self, instance):
        self.current_step = 0
        self.show_dialog_step()

    def show_dialog_step(self):
        # Step 1 မှ Step 4 အထိ "ရှေ့သို့" ခလုတ် ပေါ်မည်
        if self.current_step < len(self.messages) - 1:
            buttons = [
                MDButton(
                    MDButtonText(text="ရှေ့သို့ နှိပ်ပါ ➡️"),
                    on_release=self.next_step
                )
            ]
        # Step 5 (နောက်ဆုံး) ရောက်မှ "ဖတ်ပြီးပြီ ❤️" ခလုတ် ပေါ်မည်
        else:
            buttons = [
                MDButton(
                    MDButtonText(text="ဖတ်ပြီးပြီ ❤️"),
                    on_release=self.finish_dialog
                )
            ]

        # Headline ကို အမြဲတမ်း "ဘယ်သူ့မှမသိသေးတဲ့ အကြောင်းတစ်ခု" ဟုထားရှိခြင်း
        headline_text = f"ဘယ်သူ့မှမသိသေးတဲ့ အကြောင်းတစ်ခု ({self.current_step + 1}/5)"

        self.dialog = MDDialog(
            MDDialogHeadlineText(text=headline_text),
            MDDialogSupportingText(text=self.messages[self.current_step]),
            MDDialogButtonContainer(*buttons, spacing="8dp")
        )
        self.dialog.open()

        # တံခါးပိတ်ချိန်မှ မတော်တဆ ပျက်မသွားစေရန်
        self.dialog.auto_dismiss = False

    def next_step(self, instance):
        self.dialog.dismiss()
        self.current_step += 1
        self.show_dialog_step()

    def finish_dialog(self, instance):
        self.dialog.dismiss()
        self.title_label.text = "ဖတ်ပေးလို့ ကျေးဇူးပါ သံစဉ် ❤️\nမင်းသဘောကိုလည်း ငါ့ကိုပြောပြပါဦးကွာ"

if __name__ == "__main__":
    ConfessionApp().run()
