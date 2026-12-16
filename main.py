from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.widget import Widget
from kivy.uix.spinner import Spinner
from kivy.uix.popup import Popup
from kivy.graphics import Color, RoundedRectangle, Rectangle, Ellipse, Line
from kivy.clock import Clock
import json, os, re, threading
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from urllib.error import URLError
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
        self.wallets={"USD Cash":0,"Local Cash":0,"Mobile Money":0};self.expenses=[];self.load()
        self.cur="USD Cash";self.btns={}
        outer=FloatLayout()
        with outer.canvas.before: Color(0,0.45,1,1);self.bg=Rectangle(pos=outer.pos,size=outer.size)
        outer.bind(pos=lambda *a:setattr(self.bg,'pos',outer.pos),size=lambda *a:setattr(self.bg,'size',outer.size))
        outer.add_widget(Globe(size_hint=(1,1),pos_hint={'x':0,'y':0}))
        root=BoxLayout(orientation='vertical',padding=10,spacing=8,size_hint=(1,1),pos_hint={'x':0,'y':0});outer.add_widget(root)
        root.add_widget(Label(text="MONEY GUARD",font_size=46,bold=True,color=(1,1,1,1),size_hint=(1,0.07)))
        subtitle=BoxLayout(orientation='horizontal',size_hint=(1,0.04))
        subtitle.add_widget(Label(text="GLOBAL BUDGET TRACKER",font_size=22,bold=True,color=(1,0.85,0,1),size_hint=(0.72,1)))
        ai_btn=RB(text="AI ADVICE",font_size=16,bold=True,bg=(0.55,0.2,0.85,1),color=(1,1,1,1),size_hint=(0.28,1));ai_btn.bind(on_press=self.open_ai);subtitle.add_widget(ai_btn);root.add_widget(subtitle)
        mr=BoxLayout(orientation='horizontal',padding=8,spacing=6,size_hint=(1,0.06))
        mr.add_widget(Label(text="Rate:",font_size=24,bold=True,color=(1,1,1,1),size_hint=(0.18,1)))
        self.rate_in=TextInput(hint_text="Type rate e.g 0.92",input_filter='float',multiline=False,font_size=24,background_color=(1,1,1,1),size_hint=(0.39,1));mr.add_widget(self.rate_in)
        rb2=RB(text="SET",font_size=24,bold=True,bg=(0,0.68,0.42,1),color=(1,1,1,1),size_hint=(0.20,1));rb2.bind(on_press=self.set_rate);mr.add_widget(rb2)
        rate_btn=RB(text="UPDATE",font_size=18,bold=True,bg=(0.15,0.45,0.95,1),color=(1,1,1,1),size_hint=(0.23,1));rate_btn.bind(on_press=self.try_rate);mr.add_widget(rate_btn);root.add_widget(mr)
        cr=BoxLayout(orientation='horizontal',padding=8,spacing=6,size_hint=(1,0.07))
        cr.add_widget(Label(text="Country:",font_size=24,bold=True,color=(1,1,1,1),size_hint=(0.28,1)))
        self.spin=Spinner(text="ZWG - Zimbabwe",values=["ZWG - Zimbabwe","USD - USA","EUR - Eurozone","GBP - UK","ZAR - South Africa","KES - Kenya","NGN - Nigeria","BWP - Botswana","ZMW - Zambia","JPY - Japan","INR - India","AUD - Australia","CAD - Canada"],font_size=22,background_color=(0,0.35,0.9,1),color=(1,1,1,1),size_hint=(0.72,1))
        self.spin.bind(text=self.change_curr);cr.add_widget(self.spin);root.add_widget(cr)
        tot=BoxLayout(orientation='horizontal',spacing=8,size_hint=(1,0.17))
        c1=Card(orientation='vertical',padding=10);c1.add_widget(Label(text="TOTAL USD",font_size=28,bold=True,color=(0.5,0.5,0.55,1)))
        self.usd_lbl=Label(text="$0",font_size=56,bold=True,color=(0,0.3,0.9,1));c1.add_widget(self.usd_lbl)
        c1.add_widget(Label(text="Cash + Mobile",font_size=30,bold=True,color=(0.5,0.5,0.55,1)));tot.add_widget(c1)
        c2=Card(orientation='vertical',padding=10);self.local_title=Label(text="TOTAL ZWG",font_size=28,bold=True,color=(0.5,0.5,0.55,1));c2.add_widget(self.local_title)
        self.local_lbl=Label(text="0 ZWG",font_size=56,bold=True,color=(0.95,0.45,0,1));c2.add_widget(self.local_lbl)
        self.local_usd=Label(text="= $0.00",font_size=32,bold=True,color=(0.5,0.5,0.55,1));c2.add_widget(self.local_usd);tot.add_widget(c2);root.add_widget(tot)
        info=Card(orientation='vertical',padding=12,spacing=4,size_hint=(1,0.13))
        self.over_lbl=Label(text="Overall: $0.00",font_size=34,bold=True,color=(0,0,0,1));info.add_widget(self.over_lbl)
        self.rate_lbl=Label(text="1 USD = 27.6 ZWG",font_size=30,bold=True,color=(0,0.55,0.25,1));info.add_widget(self.rate_lbl)
        self.spent_lbl=Label(text="Spent: $0",font_size=34,bold=True,color=(0.85,0.1,0.1,1));info.add_widget(self.spent_lbl);root.add_widget(info)
        wr=BoxLayout(orientation='horizontal',spacing=8,size_hint=(1,0.12));self.w_lbls={};self.w_names=["USD Cash","Local Cash","Mobile Money"]
        for n in self.w_names:
            c=Card(orientation='vertical',padding=6);c.add_widget(Label(text=n,font_size=28,bold=True,color=(0.5,0.5,0.55,1)))
            l=Label(text="0",font_size=48,bold=True,color=(0.13,0.13,0.18,1));self.w_lbls[n]=l;c.add_widget(l);wr.add_widget(c)
        root.add_widget(wr)
        inc=Card(orientation='vertical',padding=10,spacing=8,size_hint=(1,0.22))
        self.amt=TextInput(hint_text="Amount",input_filter='float',multiline=False,font_size=46,background_color=(0.92,0.92,0.95,1));inc.add_widget(self.amt)
        self.note=TextInput(hint_text="What for?",multiline=False,font_size=30,background_color=(0.92,0.92,0.95,1));inc.add_widget(self.note)
        ws=BoxLayout(orientation='horizontal',spacing=6)
        for n in self.w_names:
            b=RB(text=n,font_size=30,bold=True,bg=(1,0.62,0,1),color=(0,0,0,1));b.bind(on_press=self.pick);self.btns[n]=b;ws.add_widget(b)
        inc.add_widget(ws);root.add_widget(inc)
        self.sel_lbl=Label(text="Selected: USD Cash",font_size=26,bold=True,color=(1,1,1,1),size_hint=(1,0.02));root.add_widget(self.sel_lbl)
        ar=BoxLayout(orientation='horizontal',spacing=10,size_hint=(1,0.12))
        a1=RB(text="+ ADD",font_size=44,bold=True,bg=(0,0.68,0.42,1),color=(1,1,1,1));a1.bind(on_press=self.add_m)
        a2=RB(text="- SPEND",font_size=44,bold=True,bg=(0.9,0.25,0.25,1),color=(1,1,1,1));a2.bind(on_press=self.spend_m);ar.add_widget(a1);ar.add_widget(a2);root.add_widget(ar)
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
        rb=RB(text="RESET ALL",font_size=30,bold=True,bg=(0.9,0.25,0.25,1),color=(1,1,1,1),size_hint=(1,0.06));rb.bind(on_press=self.reset);root.add_widget(rb)
        self.refresh();Clock.schedule_once(lambda dt:self.try_rate(),0.5);return outer
    def open_ai(self,inst):
        layout=BoxLayout(orientation='vertical',padding=12,spacing=8)
        layout.add_widget(Label(text="Your question, wallet balances, currency, rate, and recent transactions will be sent to your backend.",size_hint_y=None,height=64))
        endpoint_input=TextInput(text=getattr(self,'ai_endpoint_url',''),hint_text="HTTPS backend URL",multiline=False,size_hint_y=None,height=52)
        self.ai_endpoint_input=endpoint_input
        layout.add_widget(endpoint_input)
        self.ai_prompt=TextInput(hint_text="Ask about your budget or spending",multiline=True,size_hint_y=None,height=100)
        layout.add_widget(self.ai_prompt)
        self.ai_answer=TextInput(text="AI responses are informational, not financial advice.",readonly=True,multiline=True)
        layout.add_widget(self.ai_answer)
        self.ai_request_btn=RB(text="ASK GEMINI",font_size=20,bold=True,size_hint_y=None,height=52)
        self.ai_request_btn.bind(on_press=self.ask_ai);layout.add_widget(self.ai_request_btn)
        self.ai_popup=Popup(title="Money Guard AI",content=layout,size_hint=(0.94,0.88))
        self.ai_popup.open()
    def ask_ai(self,inst):
        endpoint=self.ai_endpoint_input.text.strip()
        parsed=urlparse(endpoint)
        prompt=self.ai_prompt.text.strip()
        if parsed.scheme!="https" or not parsed.netloc or parsed.username or parsed.password:
            self.ai_answer.text="Enter a valid HTTPS backend URL."
            return
        if not prompt:
            self.ai_answer.text="Enter a question first."
            return
        if len(prompt)>2000:
            self.ai_answer.text="Please keep your question under 2,000 characters."
            return
        self.ai_endpoint_url=endpoint
        self.ai_request_btn.disabled=True
        self.ai_answer.text="Asking your AI assistant..."
        context={
            "currency":self.local_code,
            "exchange_rate_usd":self.rate,
            "wallets":self.wallets.copy(),
            "recent_transactions":self.expenses[-20:],
        }
        threading.Thread(
            target=self._request_ai,
            args=(endpoint,{"prompt":prompt,"context":context}),
            daemon=True,
        ).start()
    def _request_ai(self,endpoint,payload):
        answer=None
        try:
            body=json.dumps(payload).encode("utf-8")
            req=Request(endpoint,data=body,headers={"Content-Type":"application/json","Accept":"application/json"},method="POST")
            with urlopen(req,timeout=30) as response:
                raw=response.read(65537)
            if len(raw)>65536:
                raise ValueError("The AI backend response is too large.")
            result=json.loads(raw.decode("utf-8"))
            answer=result.get("answer")
            if not isinstance(answer,str) or not answer.strip():
                raise ValueError("The AI backend response must contain a non-empty 'answer' string.")
        except (URLError,TimeoutError) as exc:
            answer=f"Could not reach the AI backend: {exc}"
        except (UnicodeDecodeError,json.JSONDecodeError,ValueError) as exc:
            answer=f"AI backend response error: {exc}"
        except Exception as exc:
            answer=f"AI request failed: {exc}"
        Clock.schedule_once(lambda dt:self._finish_ai(answer),0)
    def _finish_ai(self,answer):
        self.ai_answer.text=answer
        self.ai_request_btn.disabled=False
    def set_rate(self,inst):
        try:
            v=float(self.rate_in.text or 0)
            if v>0: self.rate=v;self.rate_lbl.text=f"1 USD = {self.rate:.2f} {self.local_code} - MANUAL";self.res.text=f"Manual rate set: {self.rate}";self.rate_in.text="";self.refresh()
        except: self.res.text="Type a number for rate"
    def change_curr(self,inst,txt):
        code=txt.split(" - ")[0].strip();self.local_code=code;self.local_sym=SYM.get(code,code);self.local_title.text=f"TOTAL {code}";self.b1.text=f"{code} to USD";self.b2.text=f"USD to {code}";self.save();self.try_rate();self.refresh()
    def try_rate(self):
        self._rate_request_id=getattr(self,'_rate_request_id',0)+1
        request_id=self._rate_request_id
        code=self.local_code
        self.rate_lbl.text=f"Checking live {code} rate..."
        self.res.text=f"Fetching {code} rate..."
        threading.Thread(target=self._fetch_rates,args=(code,request_id),daemon=True).start()
    def _fetch_rates(self,code,request_id):
        headers={"User-Agent":"Mozilla/5.0 (Android) MONEY-GUARD"}
        urls=[
            "https://open.er-api.com/v6/latest/USD",
            "https://api.exchangerate-api.com/v4/latest/USD",
            "https://api.exchangerate.host/latest?base=USD",
        ]
        network_errors=[]
        for url in urls:
            try:
                req=Request(url,headers=headers)
                with urlopen(req,timeout=6) as response:
                    data=json.loads(response.read().decode("utf-8"))
                rates=data.get("rates",data.get("conversion_rates",{}))
                rate=float(rates[code])
                if rate<=0:
                    raise ValueError("the rate must be greater than zero")
                try:
                    cache_path=os.path.join(self.user_data_dir,"rates.json")
                    os.makedirs(os.path.dirname(cache_path),exist_ok=True)
                    with open(cache_path,"w") as cache_file:
                        json.dump(rates,cache_file)
                except OSError as exc:
                    cache_warning=f"Live rate loaded, but it could not be cached: {exc}"
                else:
                    cache_warning=""
                Clock.schedule_once(
                    lambda dt:self._apply_rate_result(code,request_id,rates,rate,True,cache_warning),
                    0,
                )
                return
            except Exception as exc:
                network_errors.append(f"{urlparse(url).hostname}: {exc}")
        rates=None
        for cache_path in (os.path.join(self.user_data_dir,"rates.json"),"rates.json"):
            try:
                with open(cache_path) as cache_file:
                    rates=json.load(cache_file)
                rate=float(rates[code])
                if rate>0:
                    Clock.schedule_once(
                        lambda dt:self._apply_rate_result(code,request_id,rates,rate,False,""),
                        0,
                    )
                    return
            except (OSError,ValueError,KeyError,TypeError):
                pass
        error="No live rate response and no cached rate is available."
        if network_errors:
            error=f"{error} {network_errors[0]}"
        Clock.schedule_once(
            lambda dt:self._apply_rate_result(code,request_id,None,None,False,error),
            0,
        )
    def _apply_rate_result(self,code,request_id,rates,rate,live,error):
        if request_id!=self._rate_request_id or code!=self.local_code:
            return
        if rates is None:
            self.rate_lbl.text=f"Rate unavailable for {code}"
            self.res.text=f"Rate update failed: {error}. Check connection and retry."
            return
        self.all_rates=rates
        self.rate=rate
        self.spin.values=sorted([f"{currency} - {CTY.get(currency,currency)}" for currency in rates])
        source="LIVE" if live else "CACHED"
        self.rate_lbl.text=f"1 USD = {self.rate:.2f} {code} - {source}"
        self.res.text=f"Rate: 1 USD = {self.rate:.2f} {code} ({source})"
        if error:
            self.res.text=f"{self.res.text}. {error}"
        self.refresh()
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
        usd=self.wallets["USD Cash"]+self.wallets["Mobile Money"];local=self.wallets["Local Cash"];lu=local/self.rate if self.rate else 0
        self.usd_lbl.text=f"${usd:,.0f}";self.local_lbl.text=f"{local:,.0f} {self.local_code}";self.local_usd.text=f"= ${lu:.2f}"
        self.over_lbl.text=f"Overall in USD: ${usd+lu:,.2f}";self.spent_lbl.text=f"Total Spent: ${self.get_spent():,.0f}"
        for k,l in self.w_lbls.items(): l.text=f"{self.wallets[k]:,.0f}"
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
        try: z=float(self.amt.text or 0);self.res.text=f"{z:,.0f} {self.local_code} = ${z/self.rate:.2f}"
        except: self.res.text=f"Type {self.local_code} amount!"
    def conv_u(self,inst):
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
            except: pass
    def save(self):
        with open(FILE,"w") as f: json.dump({"wallets":self.wallets,"expenses":self.expenses,"currency":self.local_code},f)
if __name__=='__main__': MoneyApp().run()
