from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.widget import Widget
from kivy.uix.spinner import Spinner
from kivy.graphics import Color, RoundedRectangle, Rectangle, Ellipse, Line
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.uix.popup import Popup
from kivy.uix.image import Image
from kivy.animation import Animation
from datetime import datetime, timezone
import threading
import json, math, os, re
FILE="money_data.json"
RATES_FILE="rates.json"
SYM={"USD":"$","EUR":"€","GBP":"£","ZWG":"ZiG","ZAR":"R","BWP":"P","ZMW":"K","KES":"KSh","NGN":"₦","GHS":"₵","JPY":"¥","INR":"₹","AUD":"A$","CAD":"C$"}
CTY={}
CTY["USD"]="USA";CTY["ZWG"]="Zimbabwe";CTY["EUR"]="Eurozone";CTY["GBP"]="UK"
CTY["ZAR"]="South Africa";CTY["KES"]="Kenya";CTY["NGN"]="Nigeria";CTY["BWP"]="Botswana"
CTY["ZMW"]="Zambia";CTY["JPY"]="Japan";CTY["INR"]="India";CTY["AUD"]="Australia"
CTY["CAD"]="Canada";CTY["GHS"]="Ghana";CTY["MZN"]="Mozambique";CTY["UGX"]="Uganda"
CTY["TZS"]="Tanzania";CTY["ETB"]="Ethiopia";CTY["EGP"]="Egypt";CTY["MWK"]="Malawi"
CTY["NAD"]="Namibia";CTY["CHF"]="Switzerland";CTY["AED"]="UAE";CTY["AFN"]="Afghanistan"
CTY["ALL"]="Albania";CTY["AMD"]="Armenia";CTY["ANG"]="Netherlands Antilles";CTY["AOA"]="Angola"
CTY["ARS"]="Argentina";CTY["AWG"]="Aruba";CTY["AZN"]="Azerbaijan";CTY["BAM"]="Bosnia"
CTY["BBD"]="Barbados";CTY["BDT"]="Bangladesh";CTY["BGN"]="Bulgaria";CTY["BHD"]="Bahrain"
CTY["BIF"]="Burundi";CTY["BMD"]="Bermuda";CTY["BND"]="Brunei";CTY["BOB"]="Bolivia"
CTY["BRL"]="Brazil";CTY["BSD"]="Bahamas";CTY["BTN"]="Bhutan";CTY["BYN"]="Belarus"
CTY["BZD"]="Belize";CTY["CDF"]="Congo";CTY["CLP"]="Chile";CTY["CNY"]="China"
CTY["COP"]="Colombia";CTY["CRC"]="Costa Rica";CTY["CUP"]="Cuba";CTY["CVE"]="Cape Verde"
CTY["CZK"]="Czech Republic";CTY["DJF"]="Djibouti";CTY["DKK"]="Denmark";CTY["DOP"]="Dominican Republic"
CTY["DZD"]="Algeria";CTY["ERN"]="Eritrea";CTY["FJD"]="Fiji";CTY["FKP"]="Falkland Islands"
CTY["GEL"]="Georgia";CTY["GIP"]="Gibraltar";CTY["GMD"]="Gambia";CTY["GNF"]="Guinea"
CTY["GTQ"]="Guatemala";CTY["GYD"]="Guyana";CTY["HKD"]="Hong Kong";CTY["HNL"]="Honduras"
CTY["HRK"]="Croatia";CTY["HTG"]="Haiti";CTY["HUF"]="Hungary";CTY["IDR"]="Indonesia"
CTY["ILS"]="Israel";CTY["IQD"]="Iraq";CTY["IRR"]="Iran";CTY["ISK"]="Iceland"
CTY["JMD"]="Jamaica";CTY["JOD"]="Jordan";CTY["KGS"]="Kyrgyzstan";CTY["KHR"]="Cambodia"
CTY["KMF"]="Comoros";CTY["KPW"]="North Korea";CTY["KRW"]="South Korea";CTY["KWD"]="Kuwait"
CTY["KYD"]="Cayman Islands";CTY["KZT"]="Kazakhstan";CTY["LAK"]="Laos";CTY["LBP"]="Lebanon"
CTY["LKR"]="Sri Lanka";CTY["LRD"]="Liberia";CTY["LSL"]="Lesotho";CTY["LYD"]="Libya"
CTY["MAD"]="Morocco";CTY["MDL"]="Moldova";CTY["MGA"]="Madagascar";CTY["MKD"]="North Macedonia"
CTY["MMK"]="Myanmar";CTY["MNT"]="Mongolia";CTY["MOP"]="Macau";CTY["MRU"]="Mauritania"
CTY["MUR"]="Mauritius";CTY["MVR"]="Maldives";CTY["MXN"]="Mexico";CTY["MYR"]="Malaysia"
CTY["NIO"]="Nicaragua";CTY["NOK"]="Norway";CTY["NPR"]="Nepal";CTY["NZD"]="New Zealand"
CTY["OMR"]="Oman";CTY["PAB"]="Panama";CTY["PEN"]="Peru";CTY["PGK"]="Papua New Guinea"
CTY["PHP"]="Philippines";CTY["PKR"]="Pakistan";CTY["PLN"]="Poland";CTY["PYG"]="Paraguay"
CTY["QAR"]="Qatar";CTY["RON"]="Romania";CTY["RSD"]="Serbia";CTY["RUB"]="Russia"
CTY["RWF"]="Rwanda";CTY["SAR"]="Saudi Arabia";CTY["SBD"]="Solomon Islands";CTY["SCR"]="Seychelles"
CTY["SDG"]="Sudan";CTY["SEK"]="Sweden";CTY["SGD"]="Singapore";CTY["SHP"]="Saint Helena"
CTY["SLL"]="Sierra Leone";CTY["SOS"]="Somalia";CTY["SRD"]="Suriname";CTY["SSP"]="South Sudan"
CTY["STN"]="Sao Tome";CTY["SYP"]="Syria";CTY["SZL"]="Eswatini";CTY["THB"]="Thailand"
CTY["TJS"]="Tajikistan";CTY["TMT"]="Turkmenistan";CTY["TND"]="Tunisia";CTY["TOP"]="Tonga"
CTY["TRY"]="Turkey";CTY["TTD"]="Trinidad and Tobago";CTY["TWD"]="Taiwan";CTY["UAH"]="Ukraine"
CTY["UYU"]="Uruguay";CTY["UZS"]="Uzbekistan";CTY["VES"]="Venezuela";CTY["VND"]="Vietnam"
CTY["VUV"]="Vanuatu";CTY["WST"]="Samoa";CTY["XAF"]="Central Africa";CTY["XCD"]="East Caribbean"
CTY["XOF"]="West Africa";CTY["XPF"]="French Pacific";CTY["YER"]="Yemen";CTY["ZWL"]="Zimbabwe"
class RB(Button):
    def __init__(self,bg=(0.08,0.55,0.39,1),**k):
        super().__init__(**k);self.background_normal='';self.background_color=(0,0,0,0)
        with self.canvas.before: Color(*bg);self.rect=RoundedRectangle(pos=self.pos,size=self.size,radius=[dp(14)])
        self.bind(pos=self.up,size=self.up)
    def up(self,*a): self.rect.pos=self.pos;self.rect.size=self.size
class Card(BoxLayout):
    def __init__(self,**k):
        super().__init__(**k)
        with self.canvas.before: Color(0.98,0.99,1,1);self.rect=RoundedRectangle(pos=self.pos,size=self.size,radius=[dp(18)])
        self.bind(pos=self.up,size=self.up)
    def up(self,*a): self.rect.pos=self.pos;self.rect.size=self.size
class CoachButton(RB):
    def __init__(self,**kwargs):
        super().__init__(text="",**kwargs)
        self.bind(pos=self.draw_icon,size=self.draw_icon)

    def draw_icon(self,*args):
        self.canvas.after.clear()
        x,y=self.pos
        width,height=self.size
        cx,cy=x+width/2,y+height/2
        with self.canvas.after:
            Color(0.10,0.16,0.20,1)
            Line(circle=(cx,cy+dp(2),dp(8)),width=dp(1.7))
            Line(points=(cx-dp(5),cy-dp(4),cx-dp(3),cy-dp(9),
                         cx+dp(3),cy-dp(9),cx+dp(5),cy-dp(4)),
                 width=dp(1.7),cap="round",joint="round")
            Line(points=(cx-dp(3),cy-dp(10),cx+dp(3),cy-dp(10)),width=dp(1.7))
            Line(points=(cx-dp(2),cy-dp(12),cx+dp(2),cy-dp(12)),width=dp(1.7))
            Line(points=(cx,cy+dp(13),cx,cy+dp(17)),width=dp(1.5))
            Line(points=(cx-dp(12),cy+dp(9),cx-dp(9),cy+dp(7)),width=dp(1.5))
            Line(points=(cx+dp(12),cy+dp(9),cx+dp(9),cy+dp(7)),width=dp(1.5))
class Globe(Widget):
    def __init__(self,**k):
        super().__init__(**k);self.bind(pos=self.draw,size=self.draw)
    def draw(self,*a):
        self.canvas.clear();x,y=self.pos;w,h=self.size
        if w<10: return
        cx=x+w/2;cy=y+h*0.55;r=min(w,h)*0.45
        with self.canvas:
            Color(0.15,0.55,1,0.35);Ellipse(pos=(cx-r,cy-r),size=(r*2,r*2))
            Color(1,1,1,0.25);Line(circle=(cx,cy,r),width=1.2)
            for i in range(-2,3): Line(circle=(cx,cy+i*r*0.32,r*0.9),width=0.8)
class MoneyApp(App):
    def build(self):
        self.rate=0;self.all_rates={};self.rate_timestamp=None;self.rate_source="unavailable"
        self.manual_rates={};self.rate_fetching=False;self.pending_rate_request=None
        self.rate_cache_error=None;self.local_code="ZWG";self.local_sym="ZiG"
        self.wallets={"USD Cash":0,"Local Cash":0,"Mobile Money":0};self.expenses=[];self.load()
        self.load_rate_cache()
        self.cur="USD Cash";self.btns={}
        outer=FloatLayout()
        with outer.canvas.before: Color(0.055,0.10,0.17,1);self.bg=Rectangle(pos=outer.pos,size=outer.size)
        outer.bind(pos=lambda *a:setattr(self.bg,'pos',outer.pos),size=lambda *a:setattr(self.bg,'size',outer.size))
        root=BoxLayout(orientation='vertical',padding=(dp(16),dp(8)),spacing=dp(10),size_hint=(1,1));outer.add_widget(root)

        header=BoxLayout(orientation='horizontal',size_hint_y=None,height=dp(64),spacing=dp(10))
        brand=BoxLayout(orientation='vertical',spacing=dp(1))
        brand_title=Label(text="Money Guard",font_size=dp(23),bold=True,color=(1,1,1,1),halign='left',valign='middle')
        brand_subtitle=Label(text="Your money, in view.",font_size=dp(13),color=(0.69,0.77,0.84,1),halign='left',valign='middle')
        for item in (brand_title,brand_subtitle):
            item.bind(size=lambda widget,_:setattr(widget,'text_size',widget.size))
            brand.add_widget(item)
        header.add_widget(brand)
        coach=CoachButton(bg=(0.96,0.72,0.24,1),size_hint=(None,None),size=(dp(50),dp(50)))
        coach.bind(on_press=self.show_coach);header.add_widget(coach)
        root.add_widget(header)

        scroll=ScrollView(do_scroll_x=False,do_scroll_y=True,bar_width=dp(3),scroll_type=['bars','content'])
        content=BoxLayout(orientation='vertical',spacing=dp(12),padding=(0,0,0,dp(12)),size_hint_y=None)
        content.bind(minimum_height=content.setter('height'));scroll.add_widget(content);root.add_widget(scroll)

        def label(text,size=14,color=(0.16,0.21,0.27,1),bold=False,height=dp(28),align='left'):
            item=Label(text=text,font_size=dp(size),color=color,bold=bold,size_hint_y=None,height=height,halign=align,valign='middle')
            item.bind(size=lambda widget,_:setattr(widget,'text_size',widget.size))
            return item

        def section(title,height):
            card=Card(orientation='vertical',padding=dp(14),spacing=dp(7),size_hint_y=None,height=dp(height))
            card.add_widget(label(title,12,(0.36,0.43,0.50,1),True,dp(20)))
            content.add_widget(card)
            return card

        def field(hint,filter_type=None):
            return TextInput(hint_text=hint,input_filter=filter_type,multiline=False,font_size=dp(16),
                foreground_color=(0.12,0.17,0.22,1),hint_text_color=(0.46,0.52,0.58,1),
                background_normal='',background_active='',background_color=(0.93,0.95,0.97,1),
                padding=(dp(12),dp(12)),size_hint_y=None,height=dp(46))

        setup=section("CURRENCY & EXCHANGE RATE",150)
        self.spin=Spinner(text="ZWG - Zimbabwe",values=["ZWG - Zimbabwe","USD - USA","EUR - Eurozone","GBP - UK","ZAR - South Africa","KES - Kenya","NGN - Nigeria","BWP - Botswana","ZMW - Zambia","JPY - Japan","INR - India","AUD - Australia","CAD - Canada"],font_size=dp(15),background_normal='',background_color=(0.91,0.94,0.97,1),color=(0.12,0.17,0.22,1),size_hint_y=None,height=dp(46))
        self.spin.bind(text=self.change_curr);setup.add_widget(self.spin)
        rate_row=BoxLayout(orientation='horizontal',spacing=dp(8),size_hint_y=None,height=dp(42))
        self.rate_in=field("Manual rate (e.g. 27.60)",'float');rate_row.add_widget(self.rate_in)
        set_rate=RB(text="SET",font_size=dp(12),bold=True,bg=(0.08,0.55,0.39,1),color=(1,1,1,1),size_hint=(None,1),width=dp(58));set_rate.bind(on_press=self.set_rate);rate_row.add_widget(set_rate)
        use_live=RB(text="AUTO",font_size=dp(12),bold=True,bg=(0.14,0.39,0.70,1),color=(1,1,1,1),size_hint=(None,1),width=dp(64));use_live.bind(on_press=self.use_live_rate);rate_row.add_widget(use_live)
        setup.add_widget(rate_row)

        totals=BoxLayout(orientation='horizontal',spacing=dp(10),size_hint_y=None,height=dp(132))
        usd_card=Card(orientation='vertical',padding=dp(12),spacing=dp(2))
        usd_card.add_widget(label("TOTAL USD",11,(0.39,0.46,0.52,1),True,dp(20)))
        self.usd_lbl=label("$0",25,(0.08,0.35,0.77,1),True,dp(44))
        usd_card.add_widget(self.usd_lbl);usd_card.add_widget(label("Cash + mobile",11,(0.44,0.50,0.56,1),False,dp(20)))
        totals.add_widget(usd_card)
        local_card=Card(orientation='vertical',padding=dp(12),spacing=dp(2))
        self.local_title=label("TOTAL ZWG",11,(0.39,0.46,0.52,1),True,dp(20));local_card.add_widget(self.local_title)
        self.local_lbl=label("0 ZWG",22,(0.83,0.40,0.10,1),True,dp(44));local_card.add_widget(self.local_lbl)
        self.local_usd=label("= $0.00",12,(0.44,0.50,0.56,1),False,dp(20));local_card.add_widget(self.local_usd);totals.add_widget(local_card)
        content.add_widget(totals)

        overview=section("OVERVIEW",150)
        self.over_lbl=label("Overall in USD: $0.00",17,(0.12,0.17,0.22,1),True,dp(30));overview.add_widget(self.over_lbl)
        self.rate_lbl=label("Waiting for exchange rate…",13,(0.08,0.48,0.33,1),True,dp(24));overview.add_widget(self.rate_lbl)
        self.spent_lbl=label("Total spent: $0",13,(0.76,0.27,0.25,1),True,dp(24));overview.add_widget(self.spent_lbl)

        self.w_names=["USD Cash","Local Cash","Mobile Money"];self.w_lbls={}
        wallet_card=section("WALLETS",110)
        wallets=BoxLayout(orientation='horizontal',spacing=dp(8),size_hint_y=None,height=dp(54))
        for name in self.w_names:
            wallet=BoxLayout(orientation='vertical',spacing=dp(1))
            wallet.add_widget(label(name,10,(0.42,0.49,0.55,1),True,dp(22),'center'))
            amount=label("0",17,(0.12,0.17,0.22,1),True,dp(28),'center');self.w_lbls[name]=amount;wallet.add_widget(amount)
            wallets.add_widget(wallet)
        wallet_card.add_widget(wallets)

        entry=section("RECORD A TRANSACTION",256)
        self.amt=field("Amount",'float');entry.add_widget(self.amt)
        self.note=field("Note (optional)");entry.add_widget(self.note)
        wallet_row=BoxLayout(orientation='horizontal',spacing=dp(6),size_hint_y=None,height=dp(40))
        self.btns={}
        for name in self.w_names:
            button=RB(text=name,font_size=dp(11),bold=True,bg=(0.91,0.94,0.97,1),color=(0.18,0.25,0.31,1))
            button.bind(on_press=self.pick);self.btns[name]=button;wallet_row.add_widget(button)
        entry.add_widget(wallet_row)
        actions=BoxLayout(orientation='horizontal',spacing=dp(8),size_hint_y=None,height=dp(48))
        add_button=RB(text="+  ADD",font_size=dp(15),bold=True,bg=(0.08,0.55,0.39,1),color=(1,1,1,1));add_button.bind(on_press=self.add_m)
        spend_button=RB(text="−  SPEND",font_size=dp(15),bold=True,bg=(0.78,0.29,0.27,1),color=(1,1,1,1));spend_button.bind(on_press=self.spend_m)
        actions.add_widget(add_button);actions.add_widget(spend_button);entry.add_widget(actions)

        convert=section("CURRENCY CONVERTER",104)
        convert_row=BoxLayout(orientation='horizontal',spacing=dp(8),size_hint_y=None,height=dp(48))
        self.b1=RB(text="ZWG to USD",font_size=dp(13),bold=True,bg=(0.14,0.39,0.70,1),color=(1,1,1,1));self.b1.bind(on_press=self.conv_z)
        self.b2=RB(text="USD to ZWG",font_size=dp(13),bold=True,bg=(0.38,0.31,0.66,1),color=(1,1,1,1));self.b2.bind(on_press=self.conv_u)
        convert_row.add_widget(self.b1);convert_row.add_widget(self.b2);convert.add_widget(convert_row)

        sms_card=section("MOBILE MONEY SMS",150)
        self.sms=field("Paste a transaction SMS");sms_card.add_widget(self.sms)
        sms_button=RB(text="ADD SMS TRANSACTION",font_size=dp(13),bold=True,bg=(0.14,0.48,0.52,1),color=(1,1,1,1),size_hint_y=None,height=dp(42))
        sms_button.bind(on_press=self.do_sms);sms_card.add_widget(sms_button)

        status=Card(orientation='horizontal',padding=(dp(10),dp(4)),spacing=dp(6),size_hint_y=None,height=dp(42))
        self.res=label("Rates update automatically",11,(0.31,0.40,0.47,1),False,dp(30))
        status.add_widget(self.res)
        refresh_rates=RB(text="REFRESH",font_size=dp(10),bold=True,bg=(0.14,0.39,0.70,1),color=(1,1,1,1),size_hint=(None,None),size=(dp(70),dp(30)))
        refresh_rates.bind(on_press=self.refresh_rates);status.add_widget(refresh_rates);content.add_widget(status)

        history=section("RECENT ACTIVITY",190)
        history_scroll=ScrollView(do_scroll_x=False,do_scroll_y=True)
        self.hist=Label(text=self.get_hist(),font_size=dp(13),color=(0.18,0.23,0.28,1),size_hint_y=None,halign='left',valign='top')
        self.hist.bind(width=lambda widget,width:setattr(widget,'text_size',(width,None)))
        self.hist.bind(texture_size=self.up_h);history_scroll.add_widget(self.hist);history.add_widget(history_scroll)
        reset=RB(text="RESET ALL DATA",font_size=dp(13),bold=True,bg=(0.48,0.22,0.23,1),color=(1,1,1,1),size_hint_y=None,height=dp(46))
        reset.bind(on_press=self.reset);content.add_widget(reset)
        self.refresh();self.try_rate()
        Clock.schedule_once(lambda dt:self.show_splash(outer),0)
        return outer

    def show_splash(self,outer):
        splash=FloatLayout()
        with splash.canvas.before:
            self.splash_color=Color(0.055,0.10,0.17,1)
            self.splash_background=Rectangle(pos=splash.pos,size=splash.size)
        splash.bind(pos=lambda widget,_:setattr(self.splash_background,'pos',widget.pos),
                    size=lambda widget,_:setattr(self.splash_background,'size',widget.size))
        outer.add_widget(splash)
        logo=Image(source=os.path.join(os.path.dirname(__file__),"assets","money_guard_icon.png"),
                   size_hint=(None,None),size=(dp(76),dp(76)),
                   pos_hint={"center_x":0.5,"center_y":0.69},opacity=0)
        self.splash_logo=logo
        splash.add_widget(logo)
        self.splash_words=[]
        for word,slot,start_x in (("MONEY",0,-1),("GUARD",1,1)):
            glow=Label(text=word,font_size=dp(45),bold=True,color=(0.10,1,0.48,0.28),
                       size_hint=(0.5,None),height=dp(68),pos_hint={"center_y":0.55},halign="center",valign="middle",
                       x=start_x*outer.width)
            glow.bind(size=lambda widget,_:setattr(widget,'text_size',widget.size))
            splash.add_widget(glow)
            title=Label(text=word,font_size=dp(39),bold=True,color=(0.30,1,0.62,1),
                        size_hint=(0.5,None),height=dp(64),pos_hint={"center_y":0.55},halign="center",valign="middle",
                        x=start_x*outer.width,outline_width=dp(2),
                        outline_color=(0.02,0.58,0.24,1))
            title.bind(size=lambda widget,_:setattr(widget,'text_size',widget.size))
            splash.add_widget(title)
            self.splash_words.append((glow,title,slot))

        tagline=Label(text="",font_size=dp(13),bold=True,color=(0.88,0.94,0.91,1),
                      size_hint=(0.9,None),height=dp(30),pos_hint={"center_x":0.5,"center_y":0.37},
                      halign="center",valign="middle",opacity=0)
        tagline.bind(size=lambda widget,_:setattr(widget,'text_size',widget.size))
        splash.add_widget(tagline)
        self.splash_tagline=tagline
        Animation(opacity=1,duration=0.35,t="out_quad").start(logo)
        for glow,title,slot in self.splash_words:
            target_x=outer.width*(0.5*slot)
            animation=Animation(x=target_x,duration=0.9,t="out_cubic")
            animation.start(glow)
            Animation(x=target_x,duration=0.9,t="out_cubic",opacity=1).start(title)
        Clock.schedule_once(self.reveal_splash_tagline,0.8)
        Clock.schedule_once(lambda dt:self.close_splash(splash),3.2)

    def reveal_splash_tagline(self,dt,index=0):
        phrase="the only friend who values your budget"
        self.splash_tagline.text=phrase[:index]
        self.splash_tagline.opacity=1
        if index<len(phrase):
            Clock.schedule_once(lambda next_dt:self.reveal_splash_tagline(next_dt,index+1),0.045)

    def close_splash(self,splash):
        fade=Animation(a=0,duration=0.45,t="out_quad")
        for glow,title,_ in self.splash_words:
            Animation(opacity=0,duration=0.3,t="out_quad").start(glow)
            Animation(opacity=0,duration=0.3,t="out_quad").start(title)
        Animation(opacity=0,duration=0.3,t="out_quad").start(self.splash_logo)
        Animation(opacity=0,duration=0.3,t="out_quad").start(self.splash_tagline)
        fade.bind(on_complete=lambda *_:splash.parent.remove_widget(splash)
                  if splash.parent else None)
        fade.start(self.splash_color)

    def show_coach(self,inst):
        body=BoxLayout(orientation='vertical',padding=dp(20),spacing=dp(12))
        intro=Label(text="A few simple habits can make your budget easier to manage.",font_size=dp(16),color=(0.15,0.21,0.26,1),halign='left',valign='middle',size_hint_y=None,height=dp(50))
        intro.bind(size=lambda widget,_:setattr(widget,'text_size',widget.size));body.add_widget(intro)
        tips=Label(text="• Record spending as it happens.\n• Add a short note so you remember what each transaction was for.\n• Check your wallet balances and recent activity regularly.",font_size=dp(14),color=(0.28,0.34,0.39,1),halign='left',valign='middle')
        tips.bind(size=lambda widget,_:setattr(widget,'text_size',widget.size));body.add_widget(tips)
        close=RB(text="GOT IT",font_size=dp(14),bold=True,bg=(0.08,0.55,0.39,1),color=(1,1,1,1),size_hint_y=None,height=dp(46))
        popup=Popup(title="Budget coach",content=body,size_hint=(0.88,0.48),
                    background="",background_color=(0.98,0.99,1,1),
                    separator_color=(0.08,0.55,0.39,1),
                    title_color=(0.12,0.20,0.27,1),title_size=dp(18))
        close.bind(on_press=popup.dismiss);body.add_widget(close);popup.open()
    def set_rate(self,inst):
        try:
            value=float(self.rate_in.text)
        except ValueError:
            self.res.text="Enter a valid rate greater than zero."
            return
        if not math.isfinite(value) or value<=0:
            self.res.text="Enter a valid rate greater than zero."
            return
        self.manual_rates[self.local_code]=value
        self.rate=value
        self.set_rate_state("manual")
        self.rate_in.text=""
        self.save()
        self.refresh()

    def change_curr(self,inst,txt):
        code=txt.split(" - ")[0].strip()
        self.local_code=code
        self.local_sym=SYM.get(code,code)
        self.local_title.text=f"TOTAL {code}"
        self.b1.text=f"{code} to USD"
        self.b2.text=f"USD to {code}"
        self.save()
        self.refresh()
        self.try_rate()

    def set_rate_state(self,source,error=None):
        previous_source=self.rate_source
        self.rate_source=source
        if self.rate>0:
            self.rate_lbl.text=f"1 USD = {self.rate:,.4f} {self.local_code}"
        else:
            self.rate_lbl.text=f"No exchange rate for {self.local_code}"
        if source=="manual":
            self.res.text=f"MANUAL · 1 USD = {self.rate:,.4f} {self.local_code}"
        elif source=="live":
            self.res.text="LIVE · fetched just now"
        elif source in ("cached","stale"):
            age=self.rate_age(self.rate_timestamp)
            freshness="STALE" if source=="stale" else "CACHED"
            self.res.text=f"{freshness} · fetched {age}"
        elif source=="refreshing":
            if self.rate>0 and previous_source in ("cached","stale"):
                freshness="STALE" if previous_source=="stale" else "CACHED"
                self.res.text=f"{freshness} · refresh in progress"
            else:
                self.res.text="REFRESHING RATES…"
        elif source=="manual_refreshing":
            self.res.text="MANUAL · refreshing live rates"
        else:
            if self.rate_cache_error:
                self.res.text="CACHE ERROR · add a manual rate"
            elif error and error.startswith("No provider returned"):
                self.res.text=f"NO RATE · {self.local_code} unavailable"
            else:
                self.res.text="OFFLINE · set a manual rate or retry"

    def rate_age(self,timestamp):
        if not isinstance(timestamp,str) or not timestamp:
            return "age unknown"
        try:
            updated=datetime.fromisoformat(timestamp.replace("Z","+00:00"))
            if updated.tzinfo is None:
                updated=updated.replace(tzinfo=timezone.utc)
        except (OverflowError,TypeError,ValueError):
            return "age unknown"
        seconds=max(0,int((datetime.now(timezone.utc)-updated).total_seconds()))
        if seconds<60:
            return "just now"
        if seconds<3600:
            return f"{seconds//60}m ago"
        if seconds<86400:
            return f"{seconds//3600}h ago"
        return f"{seconds//86400}d ago"

    def load_rate_cache(self):
        if not os.path.exists(RATES_FILE):
            return
        try:
            with open(RATES_FILE) as cache_file:
                cached=json.load(cache_file)
            if not isinstance(cached,dict):
                raise ValueError("Rate cache must be an object.")
            if isinstance(cached.get("rates"),dict):
                rates=cached["rates"]
                self.rate_timestamp=cached.get("fetched_at") if isinstance(cached.get("fetched_at"),str) else None
            else:
                rates=cached
            self.all_rates={}
            for code,value in rates.items():
                if not isinstance(code,str) or not isinstance(value,(int,float)):
                    continue
                try:
                    numeric=float(value)
                except OverflowError:
                    continue
                if math.isfinite(numeric) and numeric>0:
                    self.all_rates[code]=numeric
        except (OSError,ValueError,TypeError) as error:
            self.rate_cache_error=str(error)
            self.all_rates={}

    def save_rate_cache(self):
        temporary=RATES_FILE+".tmp"
        try:
            with open(temporary,"w") as cache_file:
                json.dump({"base":"USD","fetched_at":self.rate_timestamp,"rates":self.all_rates},cache_file)
            os.replace(temporary,RATES_FILE)
        except OSError as error:
            self.rate_cache_error=str(error)
            return False
        self.rate_cache_error=None
        return True

    def try_rate(self,force=False):
        code=self.local_code
        manual=self.manual_rates.get(code)
        if manual is not None and not force:
            self.rate=manual
            self.set_rate_state("manual")
        elif manual is None and code in self.all_rates:
            self.rate=float(self.all_rates[code])
            age=self.rate_age(self.rate_timestamp)
            stale=age.endswith("d ago") and int(age.split("d")[0])>=1
            self.set_rate_state("stale" if stale else "cached")
        elif manual is None:
            self.rate=0
            self.set_rate_state("unavailable")

        if self.rate_fetching:
            self.pending_rate_request=(code,force)
            if manual is not None:
                self.set_rate_state("manual_refreshing")
            else:
                self.set_rate_state("refreshing")
            return
        if manual is not None and not force:
            return

        self.rate_fetching=True
        self.set_rate_state("manual_refreshing" if manual is not None else "refreshing")
        threading.Thread(target=self.fetch_rates,args=(code,),daemon=True).start()

    def fetch_rates(self,code):
        import urllib.request
        urls=("https://open.er-api.com/v6/latest/USD",
              "https://api.exchangerate-api.com/v4/latest/USD")
        currency_missing=False
        for url in urls:
            try:
                request=urllib.request.Request(url,headers={"User-Agent":"Money-Guard"})
                with urllib.request.urlopen(request,timeout=5) as response:
                    data=json.loads(response.read().decode("utf-8"))
                if not isinstance(data,dict):
                    errors.append("Invalid rate data.")
                    continue
                rates=data.get("rates",data.get("conversion_rates",{}))
                if not isinstance(rates,dict):
                    errors.append("Invalid rate data.")
                    continue
                normalized={}
                for currency,value in rates.items():
                    try:
                        numeric=float(value)
                    except (OverflowError,TypeError,ValueError):
                        continue
                    if isinstance(currency,str) and math.isfinite(numeric) and numeric>0:
                        normalized[currency]=numeric
                if code in normalized:
                    fetched_at=datetime.now(timezone.utc).isoformat()
                    Clock.schedule_once(lambda dt:self.finish_rate_fetch(code,normalized,fetched_at,None),0)
                    return
                currency_missing=True
            except (OSError,ValueError,TypeError):
                continue
        message=f"No provider returned a rate for {code}." if currency_missing else "Could not reach a rates provider."
        Clock.schedule_once(lambda dt:self.finish_rate_fetch(code,None,None,message),0)

    def finish_rate_fetch(self,code,rates,fetched_at,error):
        self.rate_fetching=False
        if rates:
            self.all_rates=rates
            self.rate_timestamp=fetched_at
            cache_saved=self.save_rate_cache()
            self.spin.values=sorted(f"{currency} - {CTY.get(currency,currency)}" for currency in rates)
            if code==self.local_code:
                if code in self.manual_rates:
                    self.rate=self.manual_rates[code]
                    self.set_rate_state("manual")
                    if not cache_saved:
                        self.res.text="Manual rate active · live rate received, but cache could not be saved."
                else:
                    self.rate=rates[code]
                    self.set_rate_state("live")
                    if not cache_saved:
                        self.res.text="LIVE · cache could not be saved."
                self.refresh()
        elif code==self.local_code:
            if code in self.manual_rates:
                self.rate=self.manual_rates[code]
                self.set_rate_state("manual")
            elif code in self.all_rates:
                self.rate=float(self.all_rates[code])
                age=self.rate_age(self.rate_timestamp)
                stale=age.endswith("d ago") and int(age.split("d")[0])>=1
                self.set_rate_state("stale" if stale else "cached")
            else:
                self.rate=0
                self.set_rate_state("unavailable",error)
            self.refresh()
        pending=self.pending_rate_request
        self.pending_rate_request=None
        if pending and pending[0]==self.local_code:
            self.try_rate(force=pending[1])

    def refresh_rates(self,inst):
        self.try_rate(force=True)

    def use_live_rate(self,inst):
        self.manual_rates.pop(self.local_code,None)
        self.save()
        self.try_rate(force=True)
    def up_h(self,inst,size): inst.height=max(inst.texture_size[1],100);inst.text_size=(inst.width,None)
    def get_hist(self): return "No history yet" if not self.expenses else "\n".join([e for e in reversed(self.expenses)])
    def get_spent(self):
        s=0
        for e in self.expenses:
            if e.startswith("-"):
                try: s+=float(e.split(" ")[1])
                except: pass
        return s
    def refresh(self):
        usd=self.wallets["USD Cash"]+self.wallets["Mobile Money"]
        local=self.wallets["Local Cash"]
        has_rate=self.rate>0
        lu=local/self.rate if has_rate else 0
        self.usd_lbl.text=f"${usd:,.0f}";self.local_lbl.text=f"{local:,.0f} {self.local_code}"
        self.local_usd.text=f"= ${lu:.2f}" if has_rate else "USD conversion unavailable"
        self.over_lbl.text=f"Overall in USD: ${usd+lu:,.2f}" if has_rate else "Overall in USD: unavailable"
        self.spent_lbl.text=f"Total spent: ${self.get_spent():,.0f}"
        for k,l in self.w_lbls.items(): l.text=f"{self.wallets[k]:,.0f}"
        for n,b in self.btns.items():
            b.canvas.before.clear()
            with b.canvas.before:
                Color(0.08,0.55,0.39,1) if n==self.cur else Color(0.91,0.94,0.97,1)
                b.rect=RoundedRectangle(pos=b.pos,size=b.size,radius=[dp(12)])
            b.color=(1,1,1,1) if n==self.cur else (0.18,0.25,0.31,1)
        self.hist.text=self.get_hist()
    def pick(self,inst): self.cur=inst.text;self.refresh()
    def add_m(self,inst):
        try:
            a=float(self.amt.text or 0)
            if a<=0: self.res.text="Enter amount!";return
            self.wallets[self.cur]+=a;n=self.note.text or "Added";self.expenses.append(f"+ {a} to {self.cur} - {n}");self.save();self.refresh();self.res.text=f"Added {a}";self.amt.text="";self.note.text=""
        except: self.res.text="Type a number!"
    def spend_m(self,inst):
        try:
            a=float(self.amt.text or 0)
            if a<=0: self.res.text="Enter amount!";return
            self.wallets[self.cur]-=a;n=self.note.text or "Spent";self.expenses.append(f"- {a} from {self.cur} - {n}");self.save();self.refresh();self.res.text=f"Spent {a} on {n}";self.amt.text="";self.note.text=""
        except: self.res.text="Type a number!"
    def conv_z(self,inst):
        if self.rate<=0:
            self.res.text="Conversion unavailable · set a manual rate or refresh."
            return
        try: z=float(self.amt.text or 0);self.res.text=f"{z:,.0f} {self.local_code} = ${z/self.rate:.2f}"
        except: self.res.text=f"Type {self.local_code} amount!"
    def conv_u(self,inst):
        if self.rate<=0:
            self.res.text="Conversion unavailable · set a manual rate or refresh."
            return
        try: u=float(self.amt.text or 0);self.res.text=f"${u} = {u*self.rate:,.0f} {self.local_code}"
        except: self.res.text="Type USD amount!"
    def do_sms(self,inst):
        s=self.sms.text.strip()
        if not s: self.res.text="Paste SMS first!";return
        m=re.search(r'([\d,]+\.?\d*)',s)
        if not m: self.res.text="No amount found";return
        a=float(m.group(1).replace(",",""));low=s.lower()
        if "received" in low or "credited" in low: self.wallets["Mobile Money"]+=a;self.expenses.append(f"+ {a} to Mobile Money - SMS")
        else: self.wallets["Mobile Money"]-=a;self.expenses.append(f"- {a} from Mobile Money - SMS")
        self.save();self.refresh();self.res.text=f"SMS done {a} {self.local_code}";self.sms.text=""
    def reset(self,inst): self.wallets={"USD Cash":0,"Local Cash":0,"Mobile Money":0};self.expenses=[];self.save();self.refresh();self.res.text="All cleared!"
    def load(self):
        if os.path.exists(FILE):
            try:
                with open(FILE) as f: d=json.load(f)
                if "wallets" in d:
                    w=d["wallets"]
                    if "ZiG Cash" in w: w["Local Cash"]=w.pop("ZiG Cash")
                    if "EcoCash" in w: w["Mobile Money"]=w.pop("EcoCash")
                    self.wallets=w
                if "expenses" in d: self.expenses=d["expenses"]
                if "currency" in d: self.local_code=d["currency"];self.local_sym=SYM.get(self.local_code,self.local_code)
                if isinstance(d.get("manual_rates"),dict):
                    for code,value in d["manual_rates"].items():
                        try:
                            numeric=float(value)
                        except (OverflowError,TypeError,ValueError):
                            continue
                        if math.isfinite(numeric) and numeric>0:
                            self.manual_rates[code]=numeric
            except: pass
    def save(self):
        with open(FILE,"w") as f: json.dump({"wallets":self.wallets,"expenses":self.expenses,"currency":self.local_code,"manual_rates":self.manual_rates},f)
if __name__=='__main__': MoneyApp().run()
