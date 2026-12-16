from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.widget import Widget
from kivy.uix.spinner import Spinner
from kivy.uix.image import Image
from kivy.uix.popup import Popup
from kivy.graphics import Color, RoundedRectangle, Rectangle, Ellipse, Line
from kivy.clock import Clock
from threading import Thread
import json, math, os
from calendar import monthrange
from datetime import datetime
from budget_advisor import CATEGORIES, create_budget_advice
from money_model import (
    add_balance,
    convert_to_usd,
    empty_wallets,
    format_balances,
    normalize_wallets,
    total_in_usd,
)
from rate_service import (
    RateUnavailableError,
    fetch_latest_rates,
    load_rate_cache,
    save_rate_cache,
)
from sms_parser import suggest_sms_amount
FILE="money_data.json"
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
    def __init__(self,bg=(0,0.68,0.42,1),**k):
        super().__init__(**k);self.background_normal='';self.background_color=(0,0,0,0)
        with self.canvas.before: Color(*bg);self.rect=RoundedRectangle(pos=self.pos,size=self.size,radius=[25])
        self.bind(pos=self.up,size=self.up)
    def up(self,*a): self.rect.pos=self.pos;self.rect.size=self.size
class Card(BoxLayout):
    def __init__(self,**k):
        super().__init__(**k)
        with self.canvas.before: Color(1,1,1,0.96);self.rect=RoundedRectangle(pos=self.pos,size=self.size,radius=[20])
        self.bind(pos=self.up,size=self.up)
    def up(self,*a): self.rect.pos=self.pos;self.rect.size=self.size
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
        self.rate=27.6;self.all_rates={};self.local_code="ZWG";self.local_sym="ZiG"
        self.rate_state="DEFAULT";self.rate_source=None;self.rate_updated_at=None
        self.live_rate_codes=set()
        self.rate_request_active=False
        self.wallets=empty_wallets();self.expenses=[];self.transactions=[]
        self.monthly_income=0.0;self.category_budgets={};self.budget_currency=None
        self.legacy_history_count=0
        self.load()
        self.rate_cache_path=os.path.join(self.user_data_dir,"rates.json")
        self.load_cached_rates()
        self.cur="USD Cash";self.btns={}
        outer=FloatLayout()
        with outer.canvas.before: Color(0,0.45,1,1);self.bg=Rectangle(pos=outer.pos,size=outer.size)
        outer.bind(pos=lambda *a:setattr(self.bg,'pos',outer.pos),size=lambda *a:setattr(self.bg,'size',outer.size))
        outer.add_widget(Globe(size_hint=(1,1),pos_hint={'x':0,'y':0}))
        root=BoxLayout(orientation='vertical',padding=10,spacing=8,size_hint=(1,1),pos_hint={'x':0,'y':0});outer.add_widget(root)
        header=BoxLayout(orientation='horizontal',spacing=10,padding=(8,2),size_hint=(1,0.10))
        header.add_widget(Image(source=os.path.join(os.path.dirname(__file__),"assets","money_guard_icon.png"),size_hint=(None,1),width=68,allow_stretch=True,keep_ratio=True))
        brand=BoxLayout(orientation='vertical')
        brand.add_widget(Label(text="MONEY GUARD",font_size=40,bold=True,color=(1,1,1,1),size_hint=(1,0.65)))
        brand.add_widget(Label(text="GLOBAL BUDGET TRACKER",font_size=17,bold=True,color=(1,0.85,0,1),size_hint=(1,0.35)))
        header.add_widget(brand);root.add_widget(header)
        mr=BoxLayout(orientation='horizontal',padding=8,spacing=6,size_hint=(1,0.06))
        mr.add_widget(Label(text="Rate:",font_size=24,bold=True,color=(1,1,1,1),size_hint=(0.16,1)))
        self.rate_in=TextInput(hint_text="Enter rate",input_filter='float',multiline=False,font_size=22,background_color=(1,1,1,1),size_hint=(0.38,1));mr.add_widget(self.rate_in)
        rb2=RB(text="SET",font_size=23,bold=True,bg=(0,0.68,0.42,1),color=(1,1,1,1),size_hint=(0.20,1));rb2.bind(on_press=self.set_rate);mr.add_widget(rb2)
        self.rate_refresh_btn=RB(text="SYNC",font_size=23,bold=True,bg=(0.15,0.45,0.95,1),color=(1,1,1,1),size_hint=(0.26,1));self.rate_refresh_btn.bind(on_press=self.try_rate);mr.add_widget(self.rate_refresh_btn);root.add_widget(mr)
        cr=BoxLayout(orientation='horizontal',padding=8,spacing=6,size_hint=(1,0.07))
        cr.add_widget(Label(text="Country:",font_size=24,bold=True,color=(1,1,1,1),size_hint=(0.28,1)))
        self.spin=Spinner(text="ZWG - Zimbabwe",values=["ZWG - Zimbabwe","USD - USA","EUR - Eurozone","GBP - UK","ZAR - South Africa","KES - Kenya","UGX - Uganda","TZS - Tanzania","NGN - Nigeria","GHS - Ghana","XOF - West Africa","BWP - Botswana","ZMW - Zambia","MZN - Mozambique","RWF - Rwanda","JPY - Japan","INR - India","AUD - Australia","CAD - Canada"],font_size=22,background_color=(0,0.35,0.9,1),color=(1,1,1,1),size_hint=(0.72,1))
        self.spin.bind(text=self.change_curr);cr.add_widget(self.spin);root.add_widget(cr)
        tot=BoxLayout(orientation='horizontal',spacing=8,size_hint=(1,0.17))
        c1=Card(orientation='vertical',padding=10);c1.add_widget(Label(text="TOTAL USD",font_size=28,bold=True,color=(0.5,0.5,0.55,1)))
        self.usd_lbl=Label(text="$0",font_size=56,bold=True,color=(0,0.3,0.9,1));c1.add_widget(self.usd_lbl)
        c1.add_widget(Label(text="All wallets converted to USD",font_size=25,bold=True,color=(0.5,0.5,0.55,1)));tot.add_widget(c1)
        c2=Card(orientation='vertical',padding=10);self.local_title=Label(text="TOTAL ZWG",font_size=28,bold=True,color=(0.5,0.5,0.55,1));c2.add_widget(self.local_title)
        self.local_lbl=Label(text="0 ZWG",font_size=56,bold=True,color=(0.95,0.45,0,1));c2.add_widget(self.local_lbl)
        self.local_usd=Label(text="= $0.00",font_size=32,bold=True,color=(0.5,0.5,0.55,1));c2.add_widget(self.local_usd);tot.add_widget(c2);root.add_widget(tot)
        info=Card(orientation='vertical',padding=12,spacing=4,size_hint=(1,0.13))
        self.over_lbl=Label(text="Overall: $0.00",font_size=34,bold=True,color=(0,0,0,1));info.add_widget(self.over_lbl)
        self.rate_lbl=Label(text="",font_size=30,bold=True,color=(0,0.55,0.25,1));info.add_widget(self.rate_lbl)
        self.spent_lbl=Label(text="Spent: $0",font_size=34,bold=True,color=(0.85,0.1,0.1,1));info.add_widget(self.spent_lbl);root.add_widget(info)
        wr=BoxLayout(orientation='horizontal',spacing=8,size_hint=(1,0.12));self.w_lbls={};self.w_names=["USD Cash","Local Cash","Mobile Money"]
        for n in self.w_names:
            c=Card(orientation='vertical',padding=6);c.add_widget(Label(text=n,font_size=28,bold=True,color=(0.5,0.5,0.55,1)))
            l=Label(text="0",font_size=24,bold=True,color=(0.13,0.13,0.18,1));self.w_lbls[n]=l;c.add_widget(l);wr.add_widget(c)
        root.add_widget(wr)
        inc=Card(orientation='vertical',padding=10,spacing=8,size_hint=(1,0.22))
        self.amt=TextInput(hint_text="Amount",input_filter='float',multiline=False,font_size=46,background_color=(0.92,0.92,0.95,1));inc.add_widget(self.amt)
        self.note=TextInput(hint_text="What for?",multiline=False,font_size=30,background_color=(0.92,0.92,0.95,1));inc.add_widget(self.note)
        self.expense_category=Spinner(text="Other",values=list(CATEGORIES),font_size=22,background_color=(1,1,1,1),color=(0.1,0.1,0.1,1));inc.add_widget(self.expense_category)
        ws=BoxLayout(orientation='horizontal',spacing=6)
        for n in self.w_names:
            b=RB(text=n,font_size=30,bold=True,bg=(1,0.62,0,1),color=(0,0,0,1));b.bind(on_press=self.pick);self.btns[n]=b;ws.add_widget(b)
        inc.add_widget(ws);root.add_widget(inc)
        self.sel_lbl=Label(text="Selected: USD Cash",font_size=26,bold=True,color=(1,1,1,1),size_hint=(1,0.02));root.add_widget(self.sel_lbl)
        ar=BoxLayout(orientation='horizontal',spacing=6,size_hint=(1,0.12))
        a1=RB(text="+ ADD",font_size=30,bold=True,bg=(0,0.68,0.42,1),color=(1,1,1,1));a1.bind(on_press=self.add_m)
        a2=RB(text="- SPEND",font_size=30,bold=True,bg=(0.9,0.25,0.25,1),color=(1,1,1,1));a2.bind(on_press=self.spend_m)
        coach=RB(text="BUDGET COACH",font_size=20,bold=True,bg=(0.1,0.35,0.85,1),color=(1,1,1,1));coach.bind(on_press=self.open_budget_coach)
        ar.add_widget(a1);ar.add_widget(a2);ar.add_widget(coach);root.add_widget(ar)
        cr2=BoxLayout(orientation='horizontal',spacing=10,size_hint=(1,0.10))
        self.b1=RB(text="ZWG to USD",font_size=32,bold=True,bg=(0.15,0.45,0.95,1),color=(1,1,1,1));self.b1.bind(on_press=self.conv_z)
        self.b2=RB(text="USD to ZWG",font_size=32,bold=True,bg=(0.55,0.2,0.85,1),color=(1,1,1,1));self.b2.bind(on_press=self.conv_u);cr2.add_widget(self.b1);cr2.add_widget(self.b2);root.add_widget(cr2)
        sm=Card(orientation='vertical',padding=10,spacing=6,size_hint=(1,0.10))
        sm.add_widget(Label(text="MOBILE MONEY SMS",font_size=28,bold=True,color=(0.5,0.5,0.55,1)))
        self.sms=TextInput(hint_text="Paste SMS here...",multiline=False,font_size=24,background_color=(0.92,0.92,0.95,1));sm.add_widget(self.sms);root.add_widget(sm)
        p1=RB(text="ADD SMS",font_size=22,bold=True,bg=(0,0.6,0.6,1),color=(1,1,1,1),size_hint=(1,0.04));p1.bind(on_press=self.do_sms);root.add_widget(p1)
        self.res=Label(text="Tap Country to update rate",font_size=26,bold=True,color=(1,1,1,1),size_hint=(1,0.02));root.add_widget(self.res)
        hc=Card(orientation='vertical',padding=10,size_hint=(1,0.14))
        hc.add_widget(Label(text="RECENT HISTORY",font_size=30,bold=True,color=(0.5,0.5,0.55,1),size_hint=(1,0.2)))
        sv=ScrollView(size_hint=(1,0.8),do_scroll_x=False,do_scroll_y=True);self.hist=Label(text=self.get_hist(),font_size=28,bold=True,color=(0.13,0.13,0.18,1),size_hint_y=None,halign='left',valign='top');self.hist.bind(texture_size=self.up_h);sv.add_widget(self.hist);hc.add_widget(sv);root.add_widget(hc)
        rb=RB(text="RESET ALL",font_size=24,bold=True,bg=(0.9,0.25,0.25,1),color=(1,1,1,1),size_hint=(1,0.06));rb.bind(on_press=self.reset);root.add_widget(rb)
        self.refresh();self.update_rate_label()
        Clock.schedule_once(lambda dt:self.try_rate(),0.5)
        Clock.schedule_interval(self.scheduled_rate_refresh,24*60*60)
        return outer
    def set_rate(self,inst):
        try:
            v=float(self.rate_in.text or 0)
            if math.isfinite(v) and v>0:
                self.rate=v;self.rate_state="MANUAL";self.rate_source=None;self.rate_updated_at=None
                self.update_rate_label();self.res.text=f"Manual rate set: {self.rate}";self.rate_in.text="";self.refresh()
        except: self.res.text="Type a number for rate"
    def change_curr(self,inst,txt):
        code=txt.split(" - ")[0].strip();self.local_code=code;self.local_sym=SYM.get(code,code);self.local_title.text=f"TOTAL {code}";self.b1.text=f"{code} to USD";self.b2.text=f"USD to {code}";self.save()
        if code in self.all_rates:
            self.rate=float(self.all_rates[code])
            self.rate_state="ONLINE" if code in self.live_rate_codes else "CACHED"
            self.update_rate_label()
        else:
            self.rate_state="DEFAULT"
            self.update_rate_label()
        self.try_rate();self.refresh()
    def load_cached_rates(self):
        paths=(self.rate_cache_path,os.path.abspath("rates.json"))
        for path in paths:
            try:
                rates,source,updated_at=load_rate_cache(path)
                if rates:
                    self.all_rates=rates;self.rate_source=source;self.rate_updated_at=updated_at
                    if self.local_code in rates:
                        self.rate=float(rates[self.local_code]);self.rate_state="CACHED"
                    if path!=self.rate_cache_path:
                        save_rate_cache(self.rate_cache_path,rates,source,updated_at)
                    return
            except (OSError,ValueError,TypeError):
                continue
    def update_rate_label(self):
        if self.rate_state=="ONLINE":
            status=f"ONLINE - {self.rate_source}"
        elif self.rate_state=="CACHED":
            date=(self.rate_updated_at or "date unknown")[:10]
            status=f"CACHED - {date} (verify)"
        elif self.rate_state=="UNSUPPORTED":
            status="UNSUPPORTED - previous rate"
        elif self.rate_state=="MANUAL":
            status="MANUAL"
        else:
            status="DEFAULT - verify rate"
        self.rate_lbl.text=f"1 USD = {self.rate:.2f} {self.local_code} - {status}"
    def scheduled_rate_refresh(self,dt):
        self.try_rate()
    def try_rate(self,inst=None):
        if self.rate_request_active:
            return
        self.rate_request_active=True
        if hasattr(self,"rate_refresh_btn"):
            self.rate_refresh_btn.disabled=True
        self.res.text="Refreshing exchange rates..."
        Thread(target=self.fetch_rates_in_background,daemon=True).start()
    def fetch_rates_in_background(self):
        try:
            rates,source,updated_at=fetch_latest_rates()
        except RateUnavailableError as error:
            message=str(error)
            Clock.schedule_once(lambda dt:self.rate_fetch_failed(message),0)
            return
        Clock.schedule_once(lambda dt:self.rate_fetch_succeeded(rates,source,updated_at),0)
    def rate_fetch_succeeded(self,rates,source,updated_at):
        self.rate_request_active=False
        self.rate_refresh_btn.disabled=False
        self.all_rates.update(rates);self.live_rate_codes=set(rates)
        self.rate_source=source;self.rate_updated_at=updated_at
        try:
            save_rate_cache(self.rate_cache_path,self.all_rates,source,updated_at)
        except OSError as error:
            self.res.text=f"Rate updated but could not be cached: {error}"
        self.spin.values=sorted([f"{c} - {CTY.get(c,c)}" for c in rates.keys()])
        if self.local_code in rates:
            self.rate=float(rates[self.local_code]);self.rate_state="ONLINE"
            if not self.res.text.startswith("Rate updated but could not be cached:"):
                self.res.text=f"Updated {self.local_code} from {source} at {updated_at}"
        elif self.rate_state=="MANUAL":
            self.res.text=f"{self.local_code} is not available from {source}; manual rate retained"
        elif self.local_code in self.all_rates:
            self.rate=float(self.all_rates[self.local_code]);self.rate_state="UNSUPPORTED"
            self.res.text=f"{self.local_code} is not available from {source}; previous rate retained"
        else:
            if self.rate_state not in ("MANUAL","CACHED"):
                self.rate_state="DEFAULT"
            self.res.text=f"{self.local_code} is not available from {source}; check the displayed rate"
        self.update_rate_label();self.refresh()
    def rate_fetch_failed(self,message):
        self.rate_request_active=False
        self.rate_refresh_btn.disabled=False
        if self.rate_state!="MANUAL" and self.local_code in self.all_rates:
            self.rate=float(self.all_rates[self.local_code]);self.rate_state="CACHED"
        self.update_rate_label()
        if self.rate_state=="MANUAL":
            self.res.text=f"Refresh failed; keeping manual rate. {message[:100]}"
        elif self.rate_state=="CACHED":
            self.res.text=f"Refresh failed; using saved rate. {message[:100]}"
        else:
            self.res.text=f"Refresh failed; default rate needs checking. {message[:100]}"
        self.refresh()
    def on_resume(self):
        self.try_rate()
        return True
    def up_h(self,inst,size): inst.height=max(inst.texture_size[1],100);inst.text_size=(inst.width,None)
    def get_hist(self): return "No history yet" if not self.expenses else "\n".join([e for e in reversed(self.expenses)])
    def rate_map(self):
        rates=dict(self.all_rates);rates["USD"]=1.0
        if self.local_code!="USD" and self.rate_state in ("ONLINE","CACHED","MANUAL","UNSUPPORTED") and self.rate>0:
            rates[self.local_code]=self.rate
        return rates
    def wallet_currency(self,wallet_name):
        return "USD" if wallet_name=="USD Cash" else self.local_code
    def get_spent(self):
        spent=0.0;rates=self.rate_map()
        for e in self.expenses:
            if e.startswith("-"):
                try:
                    parts=e.split()
                    amount=float(parts[1])
                    if not math.isfinite(amount):
                        continue
                    if len(parts)>2 and len(parts[2])==3 and parts[2].isalpha():
                        currency=parts[2].upper()
                    elif "from USD Cash" in e:
                        currency="USD"
                    else:
                        currency=self.local_code
                    converted=total_in_usd({"spent":{currency:amount}},rates)
                    if converted is None:
                        return None
                    spent+=converted
                except: pass
        return spent
    def refresh(self):
        rates=self.rate_map();usd=total_in_usd(self.wallets,rates);local_rate=rates.get(self.local_code)
        if usd is None or not local_rate:
            self.usd_lbl.text="Rates needed";self.local_lbl.text="Rates needed";self.local_usd.text="= USD unavailable";self.over_lbl.text="Overall: rates needed"
        else:
            local=usd*local_rate
            self.usd_lbl.text=f"${usd:,.2f}";self.local_lbl.text=f"{local:,.2f} {self.local_code}";self.local_usd.text=f"= ${usd:,.2f}"
            self.over_lbl.text=f"Overall in USD: ${usd:,.2f}"
        spent=self.get_spent()
        self.spent_lbl.text=f"Total Spent: ${spent:,.2f}" if spent is not None else "Total Spent: rates needed"
        for k,l in self.w_lbls.items(): l.text=format_balances(self.wallets[k])
        for n,b in self.btns.items():
            b.canvas.before.clear()
            with b.canvas.before:
                Color(0,0.68,0.42,1) if n==self.cur else Color(1,0.62,0,1);b.rect=RoundedRectangle(pos=b.pos,size=b.size,radius=[25])
            b.color=(1,1,1,1) if n==self.cur else (0,0,0,1)
        self.hist.text=self.get_hist();self.sel_lbl.text=f"Selected: {self.cur} | {self.local_code}"
    def pick(self,inst): self.cur=inst.text;self.refresh()
    def add_m(self,inst):
        try:
            a=float(self.amt.text or 0)
            if not math.isfinite(a) or a<=0: self.res.text="Enter a valid positive amount!";return
            currency=self.wallet_currency(self.cur)
            add_balance(self.wallets,self.cur,currency,a);n=self.note.text or "Added";self.expenses.append(f"+ {a} {currency} to {self.cur} - {n}");self.save();self.refresh();self.res.text=f"Added {a} {currency}";self.amt.text="";self.note.text=""
        except: self.res.text="Type a number!"
    def spend_m(self,inst):
        try:
            a=float(self.amt.text or 0)
            if not math.isfinite(a) or a<=0: self.res.text="Enter a valid positive amount!";return
            currency=self.wallet_currency(self.cur)
            add_balance(self.wallets,self.cur,currency,-a);n=self.note.text or "Spent"
            self.expenses.append(f"- {a} {currency} from {self.cur} - {n}")
            self.transactions.append({"type":"expense","amount":a,"currency":currency,"wallet":self.cur,"category":self.expense_category.text,"note":n,"date":datetime.now().astimezone().isoformat(timespec="seconds")})
            self.save();self.refresh();self.res.text=f"Spent {a} {currency} on {n}";self.amt.text="";self.note.text=""
        except: self.res.text="Type a number!"
    def conv_z(self,inst):
        try: z=float(self.amt.text or 0);self.res.text=f"{z:,.0f} {self.local_code} = ${z/self.rate:.2f}"
        except: self.res.text=f"Type {self.local_code} amount!"
    def conv_u(self,inst):
        try: u=float(self.amt.text or 0);self.res.text=f"${u} = {u*self.rate:,.0f} {self.local_code}"
        except: self.res.text="Type USD amount!"
    def do_sms(self,inst):
        s=self.sms.text.strip()
        if not s: self.res.text="Paste SMS first!";return
        try:
            amount=suggest_sms_amount(s)
        except ValueError as error:
            self.res.text=str(error);return
        content=BoxLayout(orientation="vertical",padding=10,spacing=8)
        content.add_widget(Label(text="Review the SMS and correct the suggested amount if needed.",size_hint_y=None,height=44))
        content.add_widget(TextInput(text=s,readonly=True,multiline=True,size_hint_y=0.42))
        amount_input=TextInput(text=f"{amount:g}",hint_text="Amount in "+self.local_code,input_filter="float",multiline=False,size_hint_y=None,height=48)
        content.add_widget(amount_input)
        actions=BoxLayout(size_hint_y=None,height=52,spacing=6)
        popup=Popup(title="Confirm mobile money transaction",content=content,size_hint=(0.92,0.78),auto_dismiss=False)
        received=RB(text="RECEIVED",font_size=18,bold=True)
        sent=RB(text="SENT",font_size=18,bold=True,bg=(0.9,0.25,0.25,1))
        cancel=RB(text="CANCEL",font_size=18,bold=True,bg=(0.3,0.3,0.35,1))
        received.bind(on_press=lambda *_:self.confirm_sms_import(amount_input,popup,True))
        sent.bind(on_press=lambda *_:self.confirm_sms_import(amount_input,popup,False))
        cancel.bind(on_press=lambda *_:popup.dismiss())
        actions.add_widget(received);actions.add_widget(sent);actions.add_widget(cancel);content.add_widget(actions)
        popup.open()
    def confirm_sms_import(self,amount_input,popup,incoming):
        try:
            amount=float(amount_input.text or 0)
            if not math.isfinite(amount) or amount<=0:
                self.res.text="Enter a positive amount before confirming"
                return
        except ValueError:
            self.res.text="Enter a valid amount before confirming"
            return
        add_balance(self.wallets,"Mobile Money",self.local_code,amount if incoming else -amount)
        if incoming:
            self.expenses.append(f"+ {amount} {self.local_code} to Mobile Money - SMS import")
            self.transactions.append({"type":"income","amount":amount,"currency":self.local_code,"wallet":"Mobile Money","category":"Income","note":"SMS import","date":datetime.now().astimezone().isoformat(timespec="seconds")})
            self.res.text=f"Added {amount:g} {self.local_code} to Mobile Money"
        else:
            self.expenses.append(f"- {amount} {self.local_code} from Mobile Money - SMS import")
            self.transactions.append({"type":"expense","amount":amount,"currency":self.local_code,"wallet":"Mobile Money","category":self.expense_category.text,"note":"SMS import","date":datetime.now().astimezone().isoformat(timespec="seconds")})
            self.res.text=f"Recorded {amount:g} {self.local_code} sent from Mobile Money"
        self.save();self.refresh();self.sms.text="";popup.dismiss()
    def month_spending(self):
        now=datetime.now().astimezone();currency=self.budget_currency or self.local_code
        currency_rate=self.rate_map().get(currency)
        spending={}
        for transaction in self.transactions:
            if transaction.get("type")!="expense":
                continue
            try:
                date=datetime.fromisoformat(transaction["date"])
            except (KeyError,TypeError,ValueError):
                continue
            if (date.year,date.month)!=(now.year,now.month):
                continue
            try:
                amount=float(transaction["amount"])
                if not math.isfinite(amount) or amount<0:
                    return None
                converted=convert_to_usd(amount,transaction["currency"],self.rate_map())
            except (AttributeError,KeyError,TypeError,ValueError):
                return None
            if converted is None or currency_rate is None:
                return None
            category=transaction.get("category") or "Other"
            if category not in CATEGORIES:
                category="Other"
            spending[category]=spending.get(category,0.0)+converted*currency_rate
        return spending
    def budget_advice_text(self):
        spending=self.month_spending()
        if spending is None:
            return f"Rates are needed to convert spending into {self.budget_currency or self.local_code}."
        now=datetime.now().astimezone()
        advice=create_budget_advice(self.monthly_income,self.category_budgets,spending,now.day,monthrange(now.year,now.month)[1],self.budget_currency or self.local_code)
        if self.legacy_history_count:
            advice+="\nEarlier history has no dates or categories and is excluded from this month's totals."
        return advice
    def open_budget_coach(self,inst):
        currency=self.budget_currency or self.local_code
        content=BoxLayout(orientation="vertical",padding=8,spacing=6)
        content.add_widget(Label(text=f"On-device rule-based guide; amounts in {currency}. Not financial advice.",size_hint_y=None,height=42))
        scroll=ScrollView(size_hint=(1,0.52),do_scroll_x=False)
        form=BoxLayout(orientation="vertical",size_hint_y=None,spacing=4,padding=2)
        form.bind(minimum_height=form.setter("height"))
        income_row=BoxLayout(size_hint_y=None,height=48,spacing=6)
        income_row.add_widget(Label(text="Monthly income",size_hint_x=0.5))
        income_input=TextInput(text=f"{self.monthly_income:g}" if self.monthly_income else "",hint_text=currency,input_filter="float",multiline=False)
        income_row.add_widget(income_input);form.add_widget(income_row)
        budget_inputs={}
        for category in CATEGORIES:
            row=BoxLayout(size_hint_y=None,height=44,spacing=6)
            row.add_widget(Label(text=category,size_hint_x=0.5))
            entry=TextInput(text=f"{self.category_budgets.get(category,0):g}" if self.category_budgets.get(category) else "",hint_text=currency,input_filter="float",multiline=False)
            budget_inputs[category]=entry;row.add_widget(entry);form.add_widget(row)
        scroll.add_widget(form);content.add_widget(scroll)
        advice=TextInput(text=self.budget_advice_text(),readonly=True,multiline=True,size_hint_y=0.20)
        content.add_widget(advice)
        actions=BoxLayout(size_hint_y=None,height=50,spacing=8)
        popup=Popup(title="Offline Budget Coach",content=content,size_hint=(0.94,0.92),auto_dismiss=False)
        save_button=RB(text="SAVE PLAN",font_size=18,bold=True)
        close_button=RB(text="CLOSE",font_size=18,bold=True,bg=(0.3,0.3,0.35,1))
        save_button.bind(on_press=lambda *_:self.save_budget_plan(income_input,budget_inputs,advice))
        close_button.bind(on_press=lambda *_:popup.dismiss())
        actions.add_widget(save_button);actions.add_widget(close_button);content.add_widget(actions)
        popup.open()
    def save_budget_plan(self,income_input,budget_inputs,advice):
        try:
            income=float(income_input.text or 0)
            budgets={category:float(entry.text or 0) for category,entry in budget_inputs.items()}
            if not math.isfinite(income) or income<0 or any(not math.isfinite(value) or value<0 for value in budgets.values()):
                self.res.text="Use finite, non-negative amounts for the budget plan"
                return
        except ValueError:
            self.res.text="Check the income and category amounts"
            return
        self.monthly_income=income
        self.category_budgets={category:value for category,value in budgets.items() if value>0}
        if not self.budget_currency:
            self.budget_currency=self.local_code
        self.save();advice.text=self.budget_advice_text();self.refresh()
        self.res.text="Budget plan saved on this device"
    def reset(self,inst):
        self.wallets=empty_wallets();self.expenses=[];self.transactions=[]
        self.monthly_income=0.0;self.category_budgets={};self.budget_currency=None
        self.save();self.refresh();self.res.text="All cleared!"
    def load(self):
        if os.path.exists(FILE):
            try:
                with open(FILE) as f: d=json.load(f)
                wallets_migrated=False
                if "currency" in d: self.local_code=d["currency"];self.local_sym=SYM.get(self.local_code,self.local_code)
                if "expenses" in d: self.expenses=d["expenses"]
                if "wallets" in d:
                    old_wallets=d["wallets"];self.wallets=normalize_wallets(old_wallets,self.local_code)
                    wallets_migrated=old_wallets!=self.wallets
                if isinstance(d.get("transactions"),list):
                    self.transactions=[entry for entry in d["transactions"] if isinstance(entry,dict)]
                try:
                    self.legacy_history_count=max(0,int(d.get("legacy_history_count",len(self.expenses) if "transactions" not in d else 0) or 0))
                except (TypeError,ValueError):
                    self.legacy_history_count=0
                try:
                    income=float(d.get("monthly_income",0) or 0)
                    self.monthly_income=income if math.isfinite(income) and income>=0 else 0.0
                except (TypeError,ValueError):
                    self.monthly_income=0.0
                raw_budgets=d.get("category_budgets",{})
                if isinstance(raw_budgets,dict):
                    for category,value in raw_budgets.items():
                        if category not in CATEGORIES:
                            continue
                        try:
                            amount=float(value)
                            if math.isfinite(amount) and amount>0:
                                self.category_budgets[category]=amount
                        except (TypeError,ValueError):
                            continue
                self.budget_currency=d.get("budget_currency") if isinstance(d.get("budget_currency"),str) else None
                if wallets_migrated: self.save()
            except: pass
    def save(self):
        with open(FILE,"w") as f: json.dump({"wallets":self.wallets,"expenses":self.expenses,"currency":self.local_code,"transactions":self.transactions,"monthly_income":self.monthly_income,"category_budgets":self.category_budgets,"budget_currency":self.budget_currency,"legacy_history_count":self.legacy_history_count},f)
if __name__=='__main__': MoneyApp().run()
