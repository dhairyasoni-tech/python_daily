## Day 8 — Web APIs with `requests` (GitHub Profile Checker)

### 0. Poora Din Ek Nazar Mein (Ye Kab Kiya aur Aisa Hi Kyun?)
- **Setup (`pip install`):** Python ke paas internet se data laane ka tool built-in nahi hota, isliye bahar ki library `requests` install ki. Windows pe `python` likhne se fake Microsoft Store shortcut khul raha tha, isliye asli `python.exe` ka poora path use kiya.
- **Block 1 (`scratch_api.py` — Pehla Live API Call):** Sabse pehle hardcoded URL (`dhairyasoni-tech`) pe `requests.get(url)` chalaya, browser mein raw JSON dekha (33 pairs), aur dekha ki `response` ek parcel hai aur `response.json()` uske text se ek **nayi dictionary (`data`)** banata hai. Phir fake username (`zzz-not-real-12345`) daal ke jaan-boojh ke toda → `404` aur `KeyError` aaya.
- **Block 2 (`scratch_api2.py` — Guard + `.get()`):** Crash rokne ke liye `if response.status_code == 200:` lagaya, user se input lekar `+` se URL banaya, aur missing fields se bachne ke liye `.get()` + fallback (`"N/A"` / `"MISSING"`) seekha. Yahin pe `.get()` ka `None` trap pakda (`null` value vs missing key).
- **Block 3 (`day08_github.py` — Full Menu App):** Block 1–2 ko Week 1 (`while True`, `def`, `list`) ke saath jodkar ek repeatable **GitHub Profile Checker** banaya. 3 pieces mein build kiya: (1) basic `check_user()`, (2) `None` → `"Not set"` cleanup + `404` vs other errors (`elif`/`else`), (3) `show_history()` + menu loop.
- **Block 4 (`day08_rebuild.py` — Rebuild + 2 Variations):** Bina dekhe poora app dubara banaya + 2 twists jode: `location` field add kiya (with `None` cleanup) aur `not in` se `history` mein duplicate usernames roke.

---

### 1. Hinglish Hinted Pseudocode (Padhte Hi Poora Program Yaad Aa Jaye)
1. **Top setup:**
   - `requests` toolbox mangwao (`import requests`).
   - Ek khali list banao (`history = []`) — yeh **RAM** mein poora session zinda rahegi aur sirf valid usernames yaad rakhegi.
2. **Function 1: `check_user()`** *(API se ek user ka live data laana)*
   - User se GitHub username maango aur `"[https://api.github.com/users/](https://api.github.com/users/)" + username` jodkar URL banao.
   - `response = requests.get(url)` se GitHub server (kitchen) se parcel mangwao.
   - **Pehle label check karo (`if response.status_code == 200:`):** *(Why not direct `data["login"]`? Kyunki galat username pe `KeyError` aayega. Why not `try/except`? Kyunki `404` crash nahi hai, bas parcel ka label hai.)*
     - **Sabse pehli line:** `data = response.json()` *(parcel kholo aur RAM mein ek nayi dictionary banao — iske upar `data` use kiya toh `UnboundLocalError` aayega).*
     - `name`, `bio`, `location` ko `.get()` se alag variables (sticky notes) mein nikaalo.
     - Agar koi variable `== None` ho *(bina quotes, capital `N`)*, toh usse `"Not set"` bana do *(Why not `.get("bio", "Not set")`? Kyunki key exist karti hai aur value `null` hai, toh fallback nahi chalta).*
     - Saari details print karo — **`name`, `bio`, `location` variables print karo**, `data.get(...)` nahi!
     - Duplicate rokne ke liye `if username not in history:` check karke `history.append(username)` karo *(sirf `200` ke andar, taaki fake usernames save na hon)*.
   - **`elif response.status_code == 404:`** → `"User not found."` print karo.
   - **`else:`** → `"Something went wrong. Status code:"` aur code print karo *(taaki `403` rate limit jaise errors galat message na dikhayein)*.
3. **Function 2: `show_history()`** *(Session mein check kiye gaye valid users dikhana)*
   - Agar `len(history) == 0` hai → `"No users checked yet."` print karo *(warna blank screen dikhegi)*.
   - Warna `for user in history:` se har ek username alag line pe print karo.
4. **Menu Loop (`while True:`):**
   - Options dikhao (`1. Check profile`, `2. Show history`, `3. Quit`) aur string `choice` lo.
   - `"1"` → `check_user()`, `"2"` → `show_history()`, `"3"` → bye + `break`, `else:` → `"Invalid choice"`.

---

### 2. Complete Cheat Sheet (Saare New Ideas, Keywords aur Why Nots)

**(1) `pip install` (External Libraries Laana)**
- **Kya karta hai:** Python ke built-in toolbox ke bahar ki library (jaise `requests`) internet se download karke install karta hai.
- **Kab use karein:** Har nayi external library ke liye sirf **ek baar** terminal mein. Uske baad har `.py` file mein sirf `import requests` likhna hota hai.
- **Aisa hi kyun / Why not just `import requests`?** `json` Python ke saath built-in aata hai, `requests` nahi aata. Bina `pip install` ke `import requests` fail ho jaata hai.
- **Dhyan rakhein:** Windows pe sirf `python` likhne se Microsoft Store ka fake shortcut khul sakta hai — poora `python.exe` path use karo. Install ke waqt aane wale yellow `WARNING (not on PATH)` (`idna.exe`, `normalizer.exe`) aur pip update notice ignore kar sakte ho; library phir bhi poori chalti hai.
- **Syntax:** `& "C:\Users\HP\AppData\Local\Python\pythoncore-3.14-64\python.exe" -m pip install requests`
- **Verify:** `& "C:\Users\HP\AppData\Local\Python\pythoncore-3.14-64\python.exe" -c "import requests; print(requests.__version__)"`

**(2) API aur `requests.get(url)`**
- **Kya karta hai:** API ek web address hai jahan se program doosre server se seedha data maangta hai. `requests.get(url)` us address pe jaake poora reply (`response`) wapas laata hai.
- **Analogy:** Program = hum, URL = menu item, `requests` = delivery app/waiter, GitHub server = kitchen, `response` = parcel.
- **Kab use karein:** Jab data kisi external jagah pe ho (GitHub, weather, currency rates, AI/LLM models) aur laptop ki local file mein na ho.
- **Aisa hi kyun / Why not file (`open`)?** `open()` sirf hard drive ki local files padhta hai; live internet data ke liye `requests.get()` chahiye.
- **Dhyan rakhein:** Internet chahiye. GitHub bina login ke **~60 requests/hour** allow karta hai — zyada karoge toh status code `403` aayega.
- **Syntax:** `response = requests.get(url)`
- **Example:** `response = requests.get("[https://api.github.com/users/dhairyasoni-tech](https://api.github.com/users/dhairyasoni-tech)")`

**(3) `response` (Poora Parcel), `.status_code`, `.text`, aur `.json()`**
- **Kya karta hai:** `response` poora parcel hai — iske andar label bhi hai aur data bhi:
  - `response.status_code` → parcel ka **label** (`200` = OK, `404` = Not Found, `403` = Rate limit / Forbidden).
  - `response.text` → raw data as plain text (`str`).
  - `response.json()` → us JSON text ko padhkar **ek bilkul nayi Python dictionary (`dict`)** banata hai (bilkul `json.load(f)` jaisa, bas source internet hai).
- **Kab use karein:** Har API call ke baad pehle `status_code` dekho, phir `200` hone par `data = response.json()` chalao.
- **Aisa hi kyun / Why not `response["login"]` or `response.get("login")`?** Kyunki `response` khud dictionary nahi hai, band parcel hai. Dictionary tab banti hai jab `.json()` chalate ho aur usse kisi variable (`data = ...`) mein save karte ho.
- **Dhyan rakhein:** `data =` likhna zaroori hai, warna dictionary banke gayab ho jaati hai. JSON ka `null` Python mein `None` banta hai, aur `false` → `False`.
- **Syntax & Example:**
```python
if response.status_code == 200:
    data = response.json()
    print(data["login"])
```

**(4) Dynamic URL banana (`+` se string jodna)**
- **Kya karta hai:** Fixed base URL ke aage user ka input jodkar naya address banata hai.
- **Kab use karein:** Jab har baar alag user/item ka data mangwana ho.
- **Dhyan rakhein:** `+` ke dono taraf string (`str`) hona chahiye; string + number pe `TypeError` aayega.
- **Example:** `url = "[https://api.github.com/users/](https://api.github.com/users/)" + username`

**(5) Multiple Status Codes Guard (`if / elif / else`)**
- **Kya karta hai:** `200` pe data padhta hai, `404` pe `"User not found"` bolta hai, aur baaki sab (`403`, `500`, etc.) pe actual status code dikhata hai.
- **Kab use karein:** Har API call ke turant baad, data ko chhune se pehle.
- **Aisa hi kyun / Why not only `if` (bina `else`)?** Agar `else` hata doge toh fake username pe screen pe kuch print hi nahi hoga — user ko lagega program hang ho gaya.
- **Aisa hi kyun / Why not only `if / else`?** Sirf `else: print("User not found")` likhne se `403` (rate limit) pe bhi jhootha `"User not found"` dikhega. `elif == 404` aur `else` alag rakhna zyada honest aur accurate hai.
- **Dhyan rakhein:** Check ke liye `==` use karo, `=` nahi. `history.append(username)` hamesha `200` ke andar rakho.

**(6) `.get(key)` aur `.get(key, fallback)`**
- **Kya karta hai:**
  - `data.get("bio")` → key ho toh value deta hai, key **missing** ho toh crash (`KeyError`) ki jagah `None` deta hai.
  - `data.get("nothing_here", "N/A")` → key **missing** ho toh `None` ki jagah diya hua fallback (`"N/A"`) deta hai.
- **Kab use karein:** Real-world APIs mein jab koi field kabhi-kabhi gayab ho sakti hai aur program crash nahi karwana ho.
- **Aisa hi kyun / Why not `data["key"]`?** `data["nothing_here"]` seedha `KeyError` dekar poora program band kar deta hai; `.get()` safely handle karta hai.
- **Dhyan rakhein (SABSE BADA TRAP):**
  1. Fallback sirf **missing key** pe chalta hai, **null value** pe NAHI! Agar `"bio": null` JSON mein maujood hai, toh `data.get("bio", "Not set")` phir bhi `None` hi dega.
  2. Galat spelling (`"public_repo"` instead of `"public_repos"`) pe `.get()` crash nahi karta — chupchaap `None` de deta hai (silent bug).
- **Example:**
  - `data.get("bio", "MISSING")` → `None` *(key hai, value `null` hai)*
  - `data.get("nothing_here", "MISSING")` → `"MISSING"` *(key gayab hai)*

**(7) `"key" in data` (Key Maujood Hai Ya Nahi)**
- **Kya karta hai:** `True` ya `False` batata hai ki key dictionary mein exist karti hai ya nahi — bhale hi uski value `None` ho.
- **Kab use karein:** Jab pata lagana ho ki key sach mein dictionary mein hai ya bilkul gayab hai.
- **Dhyan rakhein:** Dictionary pe `in` sirf **keys** check karta hai, values nahi (`"dhairyasoni-tech" in data` → `False`, `"login" in data` → `True`).

**(8) `None` Check (Khali API Fields Saaf Karna)**
- **Kya karta hai:** Jab API field ki value `None` (JSON `null`) ho, toh screen pe ganda `None` dikhane ki jagah saaf `"Not set"` set kar deta hai.
- **Kab use karein:** Optional user fields (`name`, `bio`, `location`, `email`) print karne se pehle.
- **Aisa hi kyun / Why not `if bio == "None":`?** `"None"` quotes mein ek normal word (string) hai. JSON ka `null` (bina quotes) Python mein special empty value `None` (bina quotes, capital `N`) banta hai. Quotes lagaoge toh condition kabhi `True` nahi hogi.
- **Dhyan rakhein:** `bio = "Not set"` sirf `bio` variable (sticky note) badalta hai, `data` dictionary (notebook) nahi — isliye print karte waqt `print("Bio:", bio)` likho, `data.get("bio")` nahi!
- **Syntax:**
```python
bio = data.get("bio")
if bio == None:
    bio = "Not set"
print("Bio:", bio)
```

**(9) `not in` (List Mein Duplicate Rokna)**
- **Kya karta hai:** `True` deta hai agar item list mein **nahi** hai, `False` agar pehle se andar hai. Ye `in` ka exact ulta hai.
- **Kab use karein:** Jab list mein har value sirf ek baar rakhni ho (unique `history`).
- **Aisa hi kyun / Why not `for` loop?** `not in` andar hi andar poori list scan karke 1 line mein Yes/No bata deta hai; `for` loop se wahi kaam 5–6 lines leta.
- **Syntax:**
```python
if username not in history:
    history.append(username)
```

---

### 3. Complete Error & Bug Log (Day 8 Ke Saare 7 Errors/Traps)

**(1) `Python was not found; run without arguments to install from the Microsoft Store`**
- **Kya hua:** Terminal mein `python -m pip install requests` chalaya, aur Windows ka fake `python` shortcut Store kholne chala gaya.
- **Fix:** Asli `python.exe` ka poora path use karo: `& "C:\Users\HP\AppData\Local\Python\pythoncore-3.14-64\python.exe" -m pip install requests`. *(Optional permanent fix: Windows Settings > Apps > Advanced app settings > App execution aliases mein `python.exe` / `python3.exe` off kar sakte ho.)*

**(2) `KeyError: 'login'` (Fake username `zzz-not-real-12345` pe)**
- **Kya hua:** User exist nahi karta tha, toh GitHub ne `404` ke saath chhoti dictionary `{"message": "Not Found", ...}` bheji jisme `"login"` key thi hi nahi.
- **Fix:** Data padhne se pehle `if response.status_code == 200:` check lagao.

**(3) `SyntaxError: cannot assign to attribute here. Maybe you meant '==' instead of '='?`**
- **Kya hua:** `if response.status_code = 200:` mein `==` ki jagah single `=` likh diya.
- **Kab dikhta hai:** Program chalne se **pehle** (bilkul `else choice == "4":` jaisa), kyunki Python line padh hi nahi paata.
- **Fix:** Comparison ke liye hamesha `==` likho.

**(4) `AttributeError: 'Response' object has no attribute 'get'`**
- **Kya hua:** `data = response.json()` likhe bina seedha `response.get("login")` chala diya. `response` parcel hai, dictionary nahi — `.get()` sirf dictionary pe kaam karta hai.
- **Fix:** Pehle `data = response.json()` likho, phir `data.get("login")` use karo.

**(5) `UnboundLocalError: cannot access local variable 'data' where it is not associated with a value`**
- **Kya hua:** `check_user()` ke andar line 12 pe `name = data.get("name")` likh diya jabki `data = response.json()` neeche line 20 pe tha. Python upar se neeche chalta hai.
- **Fix:** `data = response.json()` hamesha `if response.status_code == 200:` ki **pehli line** rakho.

**(6) Silent `None` Bug (Key Spelling Mistake: `"public_repo"` vs `"public_repos"`)**
- **Kya hua:** `"public_repos"` mein aakhiri `s` chhoot gaya. Kyunki `.get()` crash nahi karta, usne bina kisi error ke chupchaap `None` print kar diya.
- **Fix:** Browser mein API URL kholkar exact key spelling (singular/plural + casing) verify karo.

**(7) `name = "Not set"` Likhne Ke Baad Bhi `Name: None` Print Hona**
- **Kya hua:** Variable `name` aur `bio` update kar diye, par neeche `print("Name:", data.get("name"))` likha chhod diya.
- **Fix:** Dictionary ki jagah updated variables print karo: `print("Name:", name)` aur `print("Bio:", bio)`.

---

### 4. Complete Q&A Log (Saare 9 Sawal — Claude + Gemini Sessions)

**(Q1) Block 1 mein actually ho kya raha hai, step by step?**
- **Jawab:** `requests.get(url)` internet pe jaake GitHub server se parcel (`response`) laata hai. `response.status_code` parcel ka label batata hai (`200`/`404`). `response.json()` parcel ke JSON text ko asli Python dictionary (`data`) mein badal deta hai. Uske baad normal dictionary lookup (`data["login"]`) chalta hai.

**(Q2) `response.json()` kaunsi dictionary banata hai? Purani wali (`contacts`/`expenses`) ya koi nayi?**
- **Jawab:** Ek **bilkul nayi dictionary** jo usi second banti hai jab `data = response.json()` line chalti hai. `response.text` sirf plain text (`str`) hai; `.json()` usse `dict` banata hai aur `data =` usse naam deta hai. `data` ke andar wahi 33 key-value pairs hote hain jo browser page pe dikhte hain.

**(Q3) `data.get("bio")` dono cases mein `None` deta hai (key hai + value `null`, YA key hai hi nahi). Farak kaise pata chalega?**
- **Jawab:** Do tareeke hain:
  1. `"bio" in data` (`True`) vs `"nothing_here" in data` (`False`).
  2. Fallback use karo: `data.get("bio", "MISSING")` → `None` deta hai (kyunki key exist karti hai), jabki `data.get("nothing_here", "MISSING")` → `"MISSING"` deta hai (kyunki key missing hai). Fallback sirf missing key pe chalta hai, `null` value pe nahi.

**(Q4) Block 2 mein `404` ke liye `if / else` kyun use kiya, `try / except` kyun nahi?**
- **Jawab:** `try / except` sirf tab chalta hai jab Python **crash** ho. `404` koi crash nahi hai — delivery boy parcel sahi salamat laaya hai, bas label pe `404` likha hai. `try / except` tab kaam aata hai jab delivery bike hi crash ho jaye (Wi-Fi band ho, server down ho, koi parcel hi na aaye — **Day 9**). Aur `data["login"]` ko `try/except KeyError` mein daalne se asli wajah chhup jaati (`404` vs `403` vs typo).

**(Q5) Ye `data` dictionary (aur `history`) VS Code Explorer mein kyun nahi dikhti? Ye hai kaha?**
- **Jawab:** Laptop mein 2 jagah hoti hain: **Hard Drive / Explorer** (permanent almari — yahan sirf `.py` aur `.json` files dikhti hain) aur **RAM** (temporary blackboard). Saare Python variables (`data`, `history`, `username`, `tasks`) RAM mein bante hain aur program band hote hi mit jaate hain. Hard drive pe laane ke liye `json.dump()` se file save karni padti hai (jaise Day 5 mein `contacts.json`).

**(Q6) Maine `name = "Not set"` set kar diya tha, phir bhi pehli baar `Name: None` kyun print hua?**
- **Jawab:** `data` ek notebook hai aur `name = data.get("name")` ek sticky note hai jispe value copy hui. `name = "Not set"` sirf sticky note badalta hai, notebook (`data`) ke andar `"name"` abhi bhi `None` hai. Sticky note sudhaara par print notebook (`data.get("name")`) se kar diya tha. `print("Name:", name)` likhte hi sahi chal gaya.

**(Q7) `if bio == None:` mein quotes kyun nahi lagte (`"None"` kyun nahi)?**
- **Jawab:** Raw JSON mein text ke aas-paas quotes hote hain (`"login": "dhairyasoni-tech"`), par `null` ke aas-paas quotes **nahi** hote (`"bio": null`). Agar woh string hoti toh dictionary mein `"null"` likha aata, `None` nahi. `None` Python ki special empty value hai, string nahi.

**(Q8) Day 8 `history` mein duplicate rokne ke liye `not in` lagaya, par Day 6 `expenses` mein kyun nahi?**
- **Jawab:** Day 6 mein repeat entries zaroori thi — subah ₹20 chai aur shaam ₹20 chai dono alag kharche hain, rok dete toh total galat aata. Day 8 history mein sirf **unique** usernames chahiye, baar-baar ek hi naam repeat karna clutter hai.

**(Q9) `not in` toh naya hai — duplicate check karne ke liye yahan `for` loop kyun nahi use kiya?**
- **Jawab:** `in` aur `not in` andar hi andar poori list check karke 1 line mein `True`/`False` bata dete hain. Manual `for` loop se wahi kaam 5–6 lines mein hota (`found = False`, loop, `if`, etc.). Rule: sirf Yes/No check karna ho toh `in` / `not in`; har item pe kuch action karna ho (print ya total) toh `for` loop.