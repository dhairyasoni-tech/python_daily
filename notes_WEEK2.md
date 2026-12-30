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



## Day 9 — Crash-Proof APIs with `try / except` (Blocks 1, 2 & 3 Master Notes)

### 0. Poora Day 9 Ek Nazar Mein (Timeline & Story — Padhte Hi Sab Yaad Aa Jaye)
- **Setup & Split Notes:** Aaj se notes `notes_WEEK1.md` aur `notes_WEEK2.md` mein split ho gaye. Day 8 ke warm-up loose ends (`len(history) == 0` aur duplicate check) raat ko hi verify ho chuke the.
- **Block 1 (`scratch/scratch_net.py` — Pehla `try / except`):** Valid URL `"https://api.github.com/users/octocat"` pe `Status: 200` mila. Phir URL mein jaan-boojh ke typo daala (`api.githubb.com`) → crash nahi hua, `except` chala aur `NameResolutionError` (`getaddrinfo failed`) mila.
- **Block 2 (`scratch/scratch_net.py` — Break It On Purpose + Specific Buckets):**
  1. Valid URL wapas rakhke **Wi-Fi 10s band** kiya → wahi `NameResolutionError` mila, par is baar wajah alag thi (DNS server tak pahunch hi nahi paye).
  2. Wi-Fi on karke **`timeout=0.001`** kiya → bilkul naya error `ConnectTimeoutError` mila.
  3. Ek single `RequestException` ki jagah **3 stacked `except` blocks** lagaye (`Timeout`, `ConnectionError`, `RequestException as e`), taaki user ko neat messages dikhein.
- **Block 3 (`day09_github.py` — Crash-Proof GitHub Profile Checker):**
  1. **Planning:** Pehle 3 sawalon se design socha — wahin pakda gaya ki `if response.status_code == 200:` ko `except` ke *baad* nahi, `try:` ke *andar* rakhna hai.
  2. **Piece 1 (Core):** `404` bug (missing `/`), hidden `location.get` typo, `in None` (`TypeError`), aur missing 3rd `except` — sab solve karke Wi-Fi on (`octocat`) + Wi-Fi off dono tests pass kiye.
  3. **Piece 2 (Full App):** `show_history()` + `while True:` menu joda, `is` ko menu mein try karke `SyntaxWarning` firsthand dekha, aur saare 4 edge-case tests pass kiye (including apna smart test: Wi-Fi off pe *naya* username `dhairyasoni-tech` check karna!).

---

### 1. Hinglish Hinted Pseudocode (Rebuild Yaad Rakhne Ke Liye)
1. **Top setup:** `import requests` aur `history = []` (loop ke **bahar**, taaki RAM mein history har menu turn ke baad zinda rahe).
2. **`check_user()` function:**
   - `username` input lo aur base URL `"https://api.github.com/users/"` (end mein `/` mat bhoolna!) ke saath `+` karke `url` banao.
   - **`try:` block (jo bhi crash ho sakta hai + jis cheez ko `response` chahiye, sab yahin):**
     - `response = requests.get(url, timeout=5)`
     - `if response.status_code == 200:`
       - Sabse pehli line: `data = response.json()`
       - `name`, `bio`, `location` ko `data.get(...)` se nikaalo (`location.get` mat likhna!).
       - Teeno ko `if var is None:` se `"Not set"` banao (`is` with `s`, `in` nahi!).
       - Clean variables (`name`, `bio`, `location`) + `login`, `public_repos`, `followers` print karo.
       - Duplicate guard (`if username not in history:`) sirf `200` ke andar lagake `history.append(username)` karo.
     - `elif response.status_code == 404:` → `"User not found."`
     - `else:` → `"Error:", response.status_code`
   - **3 `except` blocks (specific upar, parent neeche):**
     - `requests.exceptions.Timeout` → `"Server took too long."`
     - `requests.exceptions.ConnectionError` → `"Check URL/Internet Connection"`
     - `requests.exceptions.RequestException as e` → `"Network Error:", e`
3. **`show_history()` function:**
   - `if len(history) == 0:` → `"No profiles searched yet."`
   - `else:` → `for username in history:` print karo.
4. **`while True:` menu (function ke bahar, `try/except` se alag):**
   - `choice` ko hamesha `==` se compare karo (`"1"`, `"2"`, `"3"`), `is` se nahi!

---

### 2. Core Concepts & Rules (Saare New Ideas, Analogies & Why Nots)

#### (a) `404` vs Real Network Crash (`if / elif / else` vs `try / except`)
- **Analogy:** Tum = program, URL = order, `requests` = delivery boy/app, GitHub server = kitchen, `response` = parcel.
  - **`404` (`if / elif / else`):** Delivery boy parcel sahi salamat laaya hai, bas label pe `404` (Not Found) likha hai. Koi crash nahi hua.
  - **Network crash (`try / except`):** Delivery bike hi raste mein ruk gayi (Wi-Fi band, galat address, server hung/down) — **koi parcel aaya hi nahi**, toh `status_code` check karne ka mauka hi nahi milta.
- **Why not sirf `if / else`?** Wi-Fi band hone pe `requests.get()` wahi line pe red crash dekar poora program maar deta hai; code `if` tak pahunchta hi nahi.

#### (b) `try / except` Flow & `timeout=` Parameter
- **`try:` ke andar:** Risky line (`requests.get(url, timeout=5)`) aur woh saari lines jo uske result (`response`) pe depend karti hain.
- **Skip rule:** Jaise hi `try:` ki kisi line pe crash hota hai, Python **turant** `try:` ki baaki saari lines skip karke matching `except:` pe kood jaata hai.
- **`timeout=5` kyun zaroori hai?** `requests` library mein **koi default timeout nahi hota**. Agar `timeout=` na do aur server freeze ho jaye, toh program bina ruke atka reh sakta hai. Normal apps mein usually `timeout=5` ya `timeout=10` rakhte hain. Test ke liye `timeout=0.001` (1 ms) diya toh healthy GitHub server bhi connect nahi ho paya.

#### (c) `requests.exceptions` Hierarchy — Umbrella vs Specific Buckets & Behind-the-Scenes `urllib3`
- **`requests` ka kaam:** Andar hi andar `requests` ek lower-level helper library **`urllib3`** use karta hai (jo asli network ka kaam karti hai). `urllib3` messy errors deta hai (`NameResolutionError`, `ConnectTimeoutError`). `requests` un sabko saaf buckets mein wrap kar deta hai:
  - **`requests.exceptions.Timeout`** ← wraps `ConnectTimeoutError` (server ne `timeout=` clock ke andar reply nahi diya; delivery boy wait karke laut aaya).
  - **`requests.exceptions.ConnectionError`** ← wraps `NameResolutionError` (server tak connect hi nahi hue — Wi-Fi off, fake URL, dead server; delivery boy ko restaurant mila hi nahi ya ghar se nikal hi nahi paya).
  - **`requests.exceptions.RequestException`** ← **Parent Umbrella / Family Surname** jo upar dono + baaki sab `requests` glitches pakad leta hai.
- **`as e` (Error ka nickname):** `except requests.exceptions.RequestException as e:` error message ko `e` variable mein daalta hai (jaise `import ... as r`). Debugging ke liye mast hai, end-user ke liye ganda (`HTTPSConnectionPool... 0x...`).
- **ORDER RULE (Bahut Important!):** Python `except` blocks **upar se neeche** check karta hai aur **pehle match pe ruk jaata hai**. Isliye:
  - Specific errors (`Timeout`, `ConnectionError`) **hamesha upar**.
  - Parent (`RequestException`) **sabse neeche**.
  - *(Agar parent upar rakh diya toh neeche wale neat messages dead code ban jayenge!)*

```python
try:
    response = requests.get(url, timeout=5)
    print("Status:", response.status_code)
except requests.exceptions.Timeout:
    print("Server took too long.")
except requests.exceptions.ConnectionError:
    print("Check URL/Internet Connection")
except requests.exceptions.RequestException as e:
    print("Network Error:", e)
```

#### (d) `try / except` ki Exact Placement (Function vs `while True:` vs After `except`)
- **`if response.status_code == 200:` kahan?** `try:` ke **andar**, `requests.get()` ke theek neeche.
  - *Why not `except` ke baad?* Agar Wi-Fi band hua aur `requests.get()` fail ho gaya, toh `response` variable kabhi banega hi nahi → `except` chalne ke baad Python neeche jaake `UnboundLocalError` se crash ho jayega.
- **`try / except` kahan?** `check_user()` function ke **andar** (sirf network call ke around), `while True:` ke **bahar nahi**.
  - *Why not `while True:` ke bahar?* Agar ek lookup pe Wi-Fi gira aur `try/except` bahar hua, toh poora loop toot jaata hai aur app band ho jaata hai (saari RAM `history` gayab). Andar rakhne se sirf ek lookup abort hota hai, menu zinda rehta hai aur purani `history` safe rehti hai.
- **`history.append(username)` kahan?** Sirf `if response.status_code == 200:` ke andar (jo khud `try:` ke andar hai), taaki `404` ya Wi-Fi off pe fake/failed username kabhi save na ho.
- **Note on design intent:** Menu zinda rakhna aur failed usernames na save karna **reliability aur user experience** ka matter hai (security ka nahi).

#### (e) The Big 3-Way Comparison: `is` vs `==` vs `in` (Aaj Ka Sabse Useful Table!)

| Operator | Kya Check Karta Hai | Kab Use Karein | Example | Trap / Warning |
| :--- | :--- | :--- | :--- | :--- |
| **`is`** / **`is not`** | **Identity** — kya RAM mein dono literally **ek hi object** hain? | `None` (standard Python habit: `is None`), kabhi-kabhi `True`/`False`. | `if bio is None:` | Strings/numbers pe mat lagao (`choice is "1"` gives `SyntaxWarning` — `input()` se bani lambi strings alag copy ho sakti hain aur `False` de sakti hain). |
| **`==`** / **`!=`** | **Value** — kya dono ki keemat/text barabar hai? | Strings, numbers, lists, dicts compare karne ke liye. | `if choice == "1":` `if status_code == 200:` | Single `=` mat likhna (`SyntaxError`). |
| **`in`** / **`not in`** | **Membership** — kya ye item kisi container (list/dict/string) ke andar hai? | List duplicates rokne ya dict keys check karne ke liye. | `if username not in history:` | `None` koi container nahi hai — `if name in None:` pe `TypeError` aata hai! |

- **Real-life analogy (`is` vs `==`):**
  - `==` = *"Kya in dono ₹100 notes ki value ₹100 hai?"* (Haan, alag-alag notes hon phir bhi).
  - `is` = *"Kya hum dono literally ek hi physical ₹100 note ki taraf ishara kar rahe hain?"*
  - Poori Python mein `None` ka sirf **ek hi single copy** hota hai RAM mein, isliye `is None` hamesha reliable hai.

---

### 3. Mera Complete Error & Slip Log (Blocks 1, 2 & 3 — Sab Ek Jagah!)

**(1) `"Network Problm "` string typo** *(Block 1 — `scratch_net.py` line 8)*
- **Kya hua:** `"Problem"` mein `e` chhoot gaya tha.
- **Fix:** Block 2 mein `"Network Problem "` kar diya.

**(2) Comment misunderstanding: DNS "not found" vs "no address found"** *(Block 1/2 — `scratch_net.py` line 3)*
- **Kya hua:** `api.githubb.com` pe comment likh diya `#NameResolutionError - DNS server not gound for githubB.` (typo `gound` + thoda off explanation).
- **Exact farak (correct fix):**
  - `api.githubb.com` (Wi-Fi ON): DNS server **mil gaya tha**, bas phonebook mein fake naam `api.githubb.com` ka koi address nahi tha.
  - `api.github.com` (Wi-Fi OFF): Laptop DNS server tak **pahunch hi nahi paya** (`getaddrinfo failed`).

**(3) `NameResolutionError` (`[Errno 11001] getaddrinfo failed`)** *(Blocks 1 & 2)*
- **Kya hua:** Do bilkul alag galtiyon (typo URL aur Wi-Fi off) pe ek hi error dikha.
- **Fix:** URL spelling aur internet dono check karo; code mein `requests.exceptions.ConnectionError` pakadta hai.

**(4) `ConnectTimeoutError` (`connect timeout=0.001`)** *(Block 2)*
- **Kya hua:** 1 millisecond mein GitHub server connect nahi ho paya.
- **Fix:** Normal timeout (`timeout=5`) rakho; code mein `requests.exceptions.Timeout` pakadta hai.

**(5) Planning error: `if response.status_code == 200:` ko `except` ke baad rakhna socha** *(Block 3 Plan)*
- **Kya hua:** Coding se pehle answer diya ki `status_code` check `except` blocks ke *baad* aayega.
- **Why wrong:** Wi-Fi off pe `requests.get()` fail → `response` variable banega hi nahi → `except` ke baad `if response.status_code` chalte hi `UnboundLocalError`.
- **Fix:** `if / elif / else` ko `try:` ke andar rakho.

**(6) Planning wording slips** *(Block 3 Plan)*
- `Exceptions.exception` likha tha → sahi naam: `requests.exceptions.RequestException`.
- "Menu should restart" bola → sahi idea: menu **continue** karega (restart nahi, warna `history` ud jayegi).
- "Security issue" bola → yeh **reliability / UX** issue hai.

**(7) `404` on real users (`dhairyasoni-tech`, `octocat`) — Missing `/` in URL** *(Block 3 Piece 1 — `day09_github.py` line 5)*
- **Kya hua:** `url = "https://api.github.com/users" + username` se URL ban gaya `"https://api.github.com/usersoctocat"` → GitHub ne `404` diya.
- **Fix:** End mein slash lagao: `"https://api.github.com/users/" + username`.

**(8) Hidden bug: `location = location.get("location")`** *(Block 3 Piece 1 — `day09_github.py` line 12)*
- **Kya hua:** `data.get("location")` ki jagah galti se `location.get(...)` likh diya.
- **Cool lesson:** Ye crash tab tak *chhupa raha* jab tak `404` fix nahi hua, kyunki Python kabhi `if 200:` block ke andar ghusa hi nahi tha! Bug fix karne se pehle kabhi assume mat karo ki unreached lines sahi hain.
- **Fix:** `location = data.get("location")`.

**(9) Missing 3rd `except` block** *(Block 3 Piece 1)*
- **Kya hua:** First pass mein `Timeout` aur `ConnectionError` likhe, par fallback `except requests.exceptions.RequestException as e:` chhoot gaya tha.
- **Fix:** Neeche `RequestException as e:` safety net add kiya.

**(10) `TypeError: argument of type 'NoneType' is not a container or iterable`** *(Block 3 Piece 1 — lines 13, 15, 17)*
- **Kya hua:** Claude ke note `is None` ko jaldi mein `in None` padh liya, aur `if name in None:` likh diya.
- **Fix:** `in` (with `n`) ko **`is`** (with `s`) kiya: `if name is None:`.

**(11) `SyntaxWarning: "is" with 'str' literal. Did you mean "=="?`** *(Block 3 Piece 2 — lines 48, 50, 52)*
- **Kya hua:** Menu mein `is` test karne ke liye `if choice is "1":`, `elif choice is "2":`, `elif choice is "3":` likh diya.
- **Why did it still work?** Python kuch chhoti (1-char) strings ko RAM mein reuse/recycle kar leta hai (interning), toh luck se chal gaya — par multi-char strings (`input()`) ke saath `is` fail ho sakta hai.
- **Fix:** Lines 48, 50, 52 pe `is` → `==` karo (`is None` lines 13/15/17 pe rehne do!).

**(12) Real sneaky bug STILL hiding in `day09_github.py` (Case sensitivity!)**
- **Kya hua:** Agar koi pehle `"octocat"` check kare aur phir `"Octocat"` (capital `O`): GitHub dono pe `200` dega (same profile), par Python dono ko **alag strings** samjhega → `history` mein dono save ho jayenge!
- **Future fix:** Ya toh `username.lower()` use karo, ya `history` mein `data.get("login")` store karo.

---

### 4. Saare Doubts, Questions, Predictions & Answers (Blocks 1, 2 & 3)

**(Q1) Claude ne Wi-Fi off karne ko nahi bola tha Block 1 mein — kya try karoon?**
- **Jawab:** Haan, par pehle URL ko wapas sahi `"https://api.github.com/users/octocat"` karo. Ek time pe ek hi cheez todo (isolate variables), warna pata nahi chalega ki error typo se aaya ya Wi-Fi se. Claude ne Wi-Fi off Block 2 ke liye bachaya tha taaki chat beech mein disconnect na ho.

**(Q2) Prediction — `api.githubb.com` pe `try` chalega ya `except`?**
- **Jawab:** `except` (sahi predict kiya!). `NameResolutionError` catch hua bina red crash ke.

**(Q3) Prediction — `timeout=0.001` pe same `NameResolutionError` aayega ya alag error?**
- **Jawab:** Alag error (`ConnectTimeoutError`) — sahi predict kiya! Aur dono ko ek hi `RequestException` ne pakad liya kyunki woh parent umbrella hai.

**(Q4) "You never told me about `Timeout` and `ConnectionError`!" (Fair callout)**
- **Jawab:** `Timeout` = connect/reply mein time limit khatam. `ConnectionError` = connect hi nahi ho paaye (Wi-Fi off, galat URL, dead server). `RequestException` = dono ka parent umbrella.

**(Q5) Terminal mein `NameResolutionError` aaya tha, toh `except` mein `NameError` ya `NameResolutionError` kyun nahi likha?**
- **Jawab:** Do alag cheezein:
  1. Python ka **`NameError`** internet error nahi hai — woh sirf tumhare apne variable name typo pe aata hai (`print(usernam)`).
  2. **`NameResolutionError`** aur **`ConnectTimeoutError`** neeche ki helper library **`urllib3`** ke errors hain. `requests` un messy errors ko wrap karke apne clean buckets (`ConnectionError` aur `Timeout`) mein daal deta hai.

**(Q6) Brain teaser — Agar `except requests.exceptions.RequestException as e:` ko sabse UPAR rakh dein toh kya hoga?**
- **Jawab:** Sahi guess kiya! Wahi sabse pehle saare errors pakad lega aur ganda messy `e` print hoga; neeche wale neat `Timeout` aur `ConnectionError` messages kabhi chalenge hi nahi.

**(Q7) Planning Q1–Q3 (`status_code` kahan, `history`/`while True` kya karein, `except` order kya)?**
- **Jawab:** `status_code` `try:` ke **andar** (warna `UnboundLocalError`), failed username save nahi hoga aur loop chalta rahega (UX/reliability), aur order: `Timeout` → `ConnectionError` → `RequestException`.

**(Q8) "Why is the status code 404?" (Jab real usernames `dhairyasoni-tech` aur `octocat` dale)**
- **Jawab:** Base URL mein trailing `/` miss hone se `"https://api.github.com/usersoctocat"` ban gaya tha.

**(Q9) "Claude told me `in` is more standard with `None`!"**
- **Jawab:** Screenshot zoom karke dekha toh Claude ne **`is None`** (`s`) likha tha, **`in None`** (`n`) nahi! `is` = RAM identity (`None` ke liye), `in` = container membership (list/dict/str ke liye). *(Side note: aise 1-letter typos / missing `/` senior devs se bhi hote hain — inpe embarrass hone ki zaroorat nahi!)*

**(Q10) `choice is "1"` ne `SyntaxWarning` kyun diya aur warning ke bawajood chala kyun?**
- **Jawab:** Kyunki `is` identity check karta hai, value nahi. Chhoti 1-character strings ko Python memory mein recycle kar leta hai isliye `"1"` luck se match ho gaya — par real strings/inputs ke liye hamesha `==` use karo, `is` sirf `None` (ya `True`/`False`) ke liye.

**(Q11) "What are some sneaky ways those 4 Block-3 tests could go wrong, and what's in my code holding it together?"**
- **Test 1 — Empty history message:**
  - *Sneaky break:* `if len(history) == 0:` bhool jao (blank screen), ya `history = []` ko `while True:` ke andar rakh do (har turn pe history clear!).
  - *Holding it together:* Top pe `history = []` + lines 38–39 pe `len(history) == 0`.
- **Test 2 — Duplicate username appears once:**
  - *Sneaky break:* Guard bhool jao; ya **`"octocat"` vs `"Octocat"`** (abhi bhi code mein real sneaky gap hai!).
  - *Holding it together:* `if username not in history:` strictly `200` ke andar.
- **Test 3 — Wi-Fi off: clean error, menu alive, old history intact, failed user NOT saved:**
  - *Sneaky break:* `try/except` ko `while True:` ke bahar rakhna (ek drop mein app band), `if 200` ko `except` ke baad rakhna (`UnboundLocalError`), ya `append` ko `requests.get()` se pehle rakhna.
  - *Holding it together:* `try/except` `check_user()` ke andar + `if 200` & `append` `try:` ke andar. *(Bonus win: Wi-Fi off pe **naya** username `dhairyasoni-tech` test kiya, sirf `octocat` nahi — isse actually prove hua ki `try/except` ne append roka, `not in` ne nahi!)*
- **Test 4 — Fake username (`404`): `"User not found."`, NOT saved:**
  - *Sneaky break:* `history.append()` ko `if 200:` ke bahar un-indent kar dena, ya base URL mein `/` miss karna (sab `404`!).
  - *Holding it together:* `elif response.status_code == 404:` + `append` strictly `200` ke andar.
### 6. Block 4 Addition (`day09_rebuild.py` — Case-Sensitive Duplicate Fix)

**(a) `history` mein `username` ki jagah `login = data.get("login")` store karna**
- **Kya karta hai:** User ne jo bhi capitalization type ki ho (`"Octocat"`, `"OCTOCAT"`, `"octocat"`), GitHub API ka canonical `login` (`"octocat"`) check aur append karta hai.
- **Kab use karein:** Jab API khud case-insensitive lookup kare, par tumhari local Python list (`history`) `"Octocat"` aur `"octocat"` ko alag strings maan rahi ho.
- **Aisa hi kyun (why not raw `username`):** Raw `username` se `"octocat"` aur `"Octocat"` dono save ho sakte hain. `data.get("login")` se API se aaya hua exact normalized naam save hota hai — aur `.lower()` alag se lagane ki zaroorat nahi padti (GitHub usernames ke liye).
- **Dhyan rakhein:**
  - Variable naam lowercase `login` rakho (`Login` nahi — standard Python convention).
  - `data.get("name")` jaisi optional fields ko **pehle variable mein nikaalo aur `is None` se clean karo**, seedha `print("Name:", data.get("name"))` mat karo (warna `None` dikhega). `login` generally missing nahi hota real accounts mein, phir bhi `.get("login")` safe habit hai.
- **Syntax:**
```python
login = data.get("login")
print("Login:", login)
if login not in history:
    history.append(login)
```
- **Example:** Pehle `"octocat"`, phir `"Octocat"` search kiya → `history` mein `"octocat"` sirf **ek baar** save hua.
---
# Day 9 Variation Notes — Persistent GitHub History (`github_history.json`)

## 1. Every Question You Asked (With Code)

### Q1: "Load once at start, and save right after changes right below functions?"
- **Why:** Loading once at startup keeps the script from re-reading the file on every menu press. Saving *inside* each function that changes `history` (not loose beneath `def`) ensures edits hit disk right away and won't be lost if the terminal closes.
- **Wrong placement (loose beneath `def` runs only once at startup, before the menu opens):**
```python
def search_profile():
    ...
    history.append(profile)

save_history()   # WRONG — runs once when the file loads, NOT after each search
```
- **Right placement (indented *inside* the function, right after `history` changes):**
```python
if found == False:
    history.append(profile)
    save_history()   # RIGHT — runs every time a NEW profile is added

def clear_history():
    history.clear()
    save_history()   # RIGHT — runs every time history is wiped
```

### Q2: "Have I encountered `JSONDecodeError` before? Why didn't I use both `except`s in Day 5 / Day 6?"
- In `day05_contacts.py` and `day06_expenses.py`, you used `except FileNotFoundError:` (falling back to `{}` or `[]`), not `except json.JSONDecodeError:`.
- When a file was empty or broken on Day 5, you hit `JSONDecodeError` and fixed it manually by deleting or repairing the file. Now the code itself handles a missing, blank, or corrupted `github_history.json` without crashing.
- **How the two `except` blocks split the job:**
```python
try:
    with open("github_history.json", "r") as f:   # fails with FileNotFoundError if file doesn't exist
        history = json.load(f)                     # fails with JSONDecodeError if blank or "{{{abc"
except FileNotFoundError:
    history = []
except json.JSONDecodeError:
    history = []
```
- **Optional shorthand when both errors run the exact same fallback:**
```python
except (FileNotFoundError, json.JSONDecodeError):
    history = []
```

### Q3: "Why is Pylance saying `Expected ':'` when my code looks completely fine?"
- Your indentation was fine at column 1; Pylance flagged line 5 col 16 (`Expected ":"`) and a cascade warning on line 6 col 29 (`"f" is not defined`) on valid Python 3.14.7 code.
- **When Pylance disagrees with valid-looking code:** run the script in the terminal first. Python itself is the real judge—if it runs with no `SyntaxError`, it's likely a Pylance glitch (fix via `Ctrl + Shift + P` -> `Python: Restart Language Server`).
- **If Python itself throws a `SyntaxError`:** there's likely an invisible stray character on that line—delete the line and retype it by hand.

### Q4: "If it runs, what do I have to do to test startup loading?"
- Pressing `2` three times in **one** run only reads `history` in RAM three times; it does **not** re-run the startup `try/except` block.
- Run **3 separate launches** (quit and re-run each time):
  1. **Junk file** (`{{{abc` in `github_history.json`) -> run -> press `2` -> quit
  2. **Blank file** (empty `github_history.json`, saved) -> run -> press `2` -> quit
  3. **Missing file** (delete `github_history.json`) -> run -> press `2` -> quit
- All three should print `No user profiles searched yet.` with no crash.

### Q5: "Isn't `data` already a dictionary? Why make a new `profile` dictionary?"
- Yes, `data = response.json()` is already a dictionary—but it typically holds dozens of extra GitHub API fields you don't use (IDs, avatar URLs, timestamps) and raw `None` values (which JSON saves as `null`).
- Packing your 4 cleaned variables into `profile` keeps `github_history.json` small and stores `"Not set"` directly so `show_history()` doesn't have to re-check `is None` every time.
```python
# Raw `data` -> bulky + still has None ("null" in JSON)
# data = {"login": "dhairyasoni-tech", "id": ..., "avatar_url": ..., "name": None, ...}

# Cleaned variables -> small + ready to save and print
profile = {"Name": name, "Bio": bio, "Location": location, "Login": login}
# saves as: {"Name": "Not set", "Bio": "Not set", "Location": "Not set", "Login": "dhairyasoni-tech"}
```

### Q6: "What is `found = False` / `break` doing, and where does it go?"
- **When to use it:** Whenever you need to check *every* item in a list of dictionaries before deciding to append a new one (especially when the list might start empty).
- **Where it goes:** Inside `search_profile()` under `if response.status_code == 200:`, right *after* creating `profile` and *before* your `print(...)` lines.
```python
found = False                              # 1. Start assuming "not in history yet"

for profile_item in history:               # 2. Check every saved dict one by one
    if profile_item["Login"] == login:     #    Does this saved dict match the new login?
        found = True                       #    Yes -> flip the flag to True
        break                              #    Stop checking the rest of the list

if found == False:                         # 3. AFTER the loop ends, check the flag
    history.append(profile)                #    Still False -> add the new dict
    save_history()                         #    Save updated list to github_history.json
```
- *(Shortcut: `if not found:` means the exact same thing as `if found == False:`.)*

### Q7: "What list method empties a list inside a function (instead of `del history`)?"
- **Use `history.clear()`.** See why the other two break inside a function:
```python
# 1. BROKEN — tries to delete the variable name itself -> UnboundLocalError
def clear_history():
    del history

# 2. BROKEN — creates a NEW local list named `history`, leaves global `history` full
def clear_history():
    history = []

# 3. RIGHT — empties the REAL global list in place, then overwrites the JSON file with []
def clear_history():
    history.clear()
    save_history()
    print("History cleared.")
```

---

## 2. Core Concepts — Why, When, and How

### Concept A: `FileNotFoundError` vs. `json.JSONDecodeError`
- **Why:** Opening a file and reading JSON are two separate steps that fail for two separate reasons.
- **When:** Any time a script loads saved state from a `.json` file at startup.
- **How:**
```python
try:
    with open("github_history.json", "r") as f:   # Step 1: file must exist
        history = json.load(f)                     # Step 2: text must be valid JSON
except FileNotFoundError:                          # catches Step 1 failure
    history = []
except json.JSONDecodeError:                       # catches Step 2 failure (empty or broken)
    history = []
```

### Concept B: Clean Data *Before* Packing Into a Dictionary
- **Why:** Python executes top to bottom and copies the *current* value of each variable when building a dictionary. Changing `name` later does not change an already-built `profile` dict.
- **When:** Any time you sanitize API/user data (`None` -> `"Not set"`, `.strip()`, `.lower()`) before saving it.
- **How:**
```python
# WRONG — profile captures raw None values before the if-checks run
profile = {"Name": name, "Bio": bio, "Location": location, "Login": login}
if name is None:
    name = "Not set"      # only updates `name`, NOT profile["Name"]

# RIGHT — sanitize first, build dict second
if name is None:
    name = "Not set"
if bio is None:
    bio = "Not set"
if location is None:
    location = "Not set"
profile = {"Name": name, "Bio": bio, "Location": location, "Login": login}
```

### Concept C: Match Dictionary Key Casing Exactly
- **Why:** Python dictionary keys are case-sensitive (`"Name"` and `"name"` are treated as different keys). A mismatch raises `KeyError` when reading the dict back.
- **When:** Whenever one function *writes* keys (`search_profile()`) and another function *reads* them (`show_history()`).
- **How:**
```python
# Writer (search_profile)
profile = {"Name": name, "Bio": bio, "Location": location, "Login": login}

# Reader (show_history) — exact same capitalized keys
print("Name->", profile["Name"], "\nLogin->", profile["Login"], "\nBio->", profile["Bio"], "\nLocation->", profile["Location"])
```

### Concept D: Separate Loop Variable Name (Don't Shadow `profile`)
- **Why:** `for profile in history:` overwrites your brand-new `profile` dict with each old saved dict from `history`. On your 2nd unique user, `history.append(profile)` would append the *old* user again instead of the new one.
- **When:** Anytime you loop through a list of dicts while holding a new dict of the same type.
- **How:**
```python
# WRONG — overwrites profile["Login"] on every iteration
for profile["Login"] in history:
    ...

# STILL WRONG — replaces the whole `profile` dict with saved items once history isn't empty
for profile in history:
    if profile["Login"] == login:
        ...

# RIGHT — separate name (`profile_item`) keeps your new `profile` safe
for profile_item in history:
    if profile_item["Login"] == login:
        found = True
        break
```

### Concept E: How Indentation Controls *When* `save_history()` Runs
- **Why:** A line indented *under* `if found == False:` only runs when a new user is added. At the same indent as `if`, it runs even on duplicate searches (unnecessary disk write).
- **How:**
```python
# WRONG — unindented; rewrites github_history.json even on duplicates
if found == False:
    history.append(profile)
save_history()

# RIGHT — indented inside the if-block; writes ONLY when history actually changed
if found == False:
    history.append(profile)
    save_history()
```

### Concept F: Why `octocat` and `Octocat` Didn't Duplicate
- Even without `.lower()`, searching `Octocat` didn't add a duplicate because GitHub's API returned `"login": "octocat"` (already lowercase) for both inputs. So `profile_item["Login"] == login` compared `"octocat" == "octocat"` -> `True`.
- **Good habit later:** if an API or user input isn't normalized, compare with `.lower()` on both sides: `profile_item["Login"].lower() == login.lower()`.

### Concept G: `in` Only Checks Direct List Items (Not Dict Fields)
- **Why:** In Day 9, `history` held plain strings (`["octocat"]`), so `if login not in history:` worked. Once `history` holds only dictionaries (`[{"Login": "octocat", ...}]`), `"octocat" not in history` evaluates to `True` because a string doesn't equal a dictionary.
- That's why the leftover Day 9 lines (`if login not in history: history.append(login)`) had to be removed/commented out—they would mix plain strings into your list of dicts and crash `show_history()` on `profile["Name"]`.

---

## 3. Step-by-Step Trace (How the Loop Actually Runs)

```python
found = False
for profile_item in history:
    if profile_item["Login"] == login:
        found = True
        break
if found == False:
    history.append(profile)
    save_history()
```

- **Run 1 — Search `octocat` (`history` is `[]`):**
  - `found` starts `False`.
  - `for profile_item in []:` runs **0 times** (skips straight past).
  - `if found == False:` is `True` -> appends `octocat` dict -> saves `[{"Login": "octocat", ...}]`.
- **Run 2 — Search `Octocat` (`history` has `[octocat_dict]`):**
  - API returns `login = "octocat"`. `found` starts `False`.
  - Loop item 1: `profile_item` is `octocat_dict`. `"octocat" == "octocat"` is `True` -> `found = True` -> `break` exits loop.
  - `if found == False:` is `False` -> **skips** append and save. No duplicate.
- **Run 3 — Search `dhairyasoni-tech` (`history` has `[octocat_dict]`):**
  - API returns `login = "dhairyasoni-tech"`. `found` starts `False`.
  - Loop item 1: `profile_item` is `octocat_dict`. `"octocat" == "dhairyasoni-tech"` is `False`. Loop ends.
  - `if found == False:` is `True` -> appends `profile` (untouched because we used `profile_item`!) -> saves both dicts.

---

## 4. Every Bug You Hit & Fixed in `day09_rebuild.py`

| Bug | What was written | Why it broke | Fix |
| :--- | :--- | :--- | :--- |
| Filename typo | `"github_hisoty.json"` | Saved to a different file than line 5 read | `"github_history.json"` |
| Missing JSON error | Only `except FileNotFoundError:` | Empty/corrupt file crashed `json.load(f)` | Added `except json.JSONDecodeError:` |
| `profile` too early | Built before `if ... is None:` | Saved raw `None` (`null` in JSON) | Moved below `"Not set"` checks |
| Key-case mismatch | `"Name"` written, `"name"` read | Would raise `KeyError` in `show_history()` | Matched all 4 keys as `"Name"`, `"Bio"`, `"Location"`, `"Login"` |
| Bad duplicate loop | `for profile["Login"] in history:` + append string | Overwrote new key; skipped 1st item on empty list; appended string | `found = False` + `for profile_item in history:` + `break` + decide after loop |
| Leftover Day 9 lines | `if login not in history: history.append(login)` | Would push raw string into list of dicts | Commented out / delete |
| Save before append | `save_history()` on line 24 | Wrote old list before new user was added | Moved beneath `history.append(profile)` |
| Loop overwrote `profile` | `for profile in history:` | Replaced new dict with old saved dict | Renamed to `profile_item` |
| Save outside `if` | `save_history()` lined up with `if found == False:` | Rewrites file even on duplicate searches | Indent once inside `if found == False:` |
| `del history` | `del history` in `clear_history()` | `UnboundLocalError` + didn't clear file | `history.clear()` + `save_history()` |
| Print typos | `"Histroy cleared"` and `"\n Login->"` | Visual typos | `"History cleared."` and `"\nLogin->"` |

---

## Day 9 Variation: Saved GitHub History (github_history.json) [ REBUILD ]

### Is program ne kya kiya
GitHub profile checker ab har profile ko `github_history.json` mein save karta hai, taaki program band karke dobara kholne pe bhi history wapas mile.

### Pura skeleton (padhte hi yaad aaye)
```python
import requests, json

try:
    with open("github_history.json", "r") as f:
        history = json.load(f)          # file hai aur theek hai
except FileNotFoundError:
    history = []                        # file hai hi nahi
except json.JSONDecodeError:
    history = []                        # file hai par khaali ya kharab

def save_history():
    with open("github_history.json", "w") as f:
        json.dump(history, f)
```

### (a) Dictionary tab banao jab values saaf ho chuki ho
- **Kya karta hai:** `profile = {"Name": name}` likhte hi Python `name` ki *abhi ki* value ki copy dictionary mein rakh deta hai.
- **Kab use karein:** jab None ko "Not set" mein badalna ho, toh pehle badlo, PHIR dictionary banao.
- **Aisa hi kyun:** dictionary pehle bana li toh usme `None` (file mein `null`) save ho jaata hai. Baad mein `name = "Not set"` likhne se dictionary nahi badalti, sirf variable badalta hai (sticky note vs notebook).
- **Dhyan rakhein:** order upar se neeche: data.get() -> None cleanup -> profile = {...}.
```python
name = None
if name is None:
    name = "Not set"            # pehle saaf karo
profile = {"Name": name}        # phir banao -> {'Name': 'Not set'}
```

### (b) found + break pattern (duplicate rokna)
- **Kya karta hai:** `for` loop saare saved profiles dekhta hai. Mil jaaye toh `found = True` aur `break`. Loop ke BAAD decide hota hai: `found` abhi bhi False ho tabhi append.
- **Kab use karein:** jab list mein ek cheez sirf ek baar rakhni ho.
- **Aisa hi kyun / Why not `if profile not in history`:** history mein poore dictionaries hain. `not in` poora dictionary compare karta hai, aur ek field bhi alag (jaise bio badal gayi) toh alag maan leta hai. Hume sirf "Login" same hai ya nahi dekhna hai, isliye loop mein `profile_item["Login"]` compare karte hain.
- **Dhyan rakhein:** `found = False` loop se PEHLE. `append` loop ke BAHAR. Loop ke andar append kiya toh har non-matching profile pe ek baar add ho jaayega, aur khaali history pe loop chalega hi nahi.
```python
found = False
for profile_item in history:
    if profile_item["Login"] == login:
        found = True
        break
if found == False:
    history.append(profile)
    save_history()
```

### (c) Loop variable ka naam alag rakho
- **Kya karta hai:** `for X in list:` har round mein X ko overwrite karta hai.
- **Aisa hi kyun:** `for profile in history:` likha toh nayi `profile` dictionary loop ke baad purani saved dictionary ban jaati hai, aur galat profile append hota hai.
- **Dhyan rakhein:** loop ke liye naya naam (`profile_item`). Jo naam kahin aur kaam mein hai, wo loop ka naam mat banao.
```python
total = 100
for total in [5, 10]:
    pass
print(total)       # 10, purani 100 gayab
```

### (d) save_history() ki indentation
- **Kya karta hai:** `if found == False:` ke andar wali lines sirf naye user pe chalti hain.
- **Aisa hi kyun:** `save_history()` ek level baayein gaya toh har search pe file dobara likhi jaati hai, chahe kuch badla ho ya nahi.
- **Dhyan rakhein:** save tab karo jab kuch change hua ho.

### (e) .clear() vs del vs = []
- **Kya karta hai:** `history.clear()` wahi list khaali karta hai.
- **Aisa hi kyun:** function ke andar `history = []` ek NAYI local list banata hai, aur `del history` local naam ko delete karne ki koshish karta hai (UnboundLocalError).
- **Dhyan rakhein:** `.clear()` ke baad `save_history()` zaroor, warna file mein purani profiles reh jaati hain. File ke top level pe (jaise except ke andar) `history = []` hi likhna hai, kyunki list abhi bani hi nahi.
```python
def clear_history():
    history.clear()
    save_history()
    print("History is cleared.")
```

### (f) Do alag errors, do alag lines se
- **FileNotFoundError:** `open()` se, jab file exist hi nahi karti.
- **json.JSONDecodeError:** `json.load(f)` se, jab file hai par khaali ya kharab (jaise `{{{abc`).
- **Dhyan rakhein:** load program ke shuru mein sirf EK baar chalta hai. Har test ko alag launch karo.

### (g) Sirf kaam ki fields kyun save karte hain
- `data` mein 33 fields hain (ids, urls, timestamps). Humne sirf 4 key wali nayi dictionary (`Login`, `Name`, `Bio`, `Location`) banai, taaki file chhoti aur saaf rahe.
- `Octocat` aur `octocat` duplicate nahi banate, kyunki `login` GitHub ke reply se aata hai, jo hamesha asli lowercase naam bhejta hai, tumhare type kiye hue se nahi.

### (h) Git: kaun si files push karni hain
- `git add .` se local `github_history.json` bhi chali jaati hai.
- Sahi: `git add day09_variation_rebuild.py notes_WEEK2.md wins.md`

### Error log (is variation ke)
1. **NameError (top level pe `history.clear()`):** `json.load` crash hua toh `history` bana hi nahi. Fix: except ke andar `history = []`.
2. **KeyError (`"login"` vs `"Login"`):** dictionary mein key bade L se likhi, loop mein chhote l se padhi. Fix: dono jagah same.
3. **UnboundLocalError (`del history` function ke andar).** Fix: `history.clear()`.
4. **Galat profile append hona (`for profile in history`).** Fix: loop ka naam `profile_item`.
5. **Pylance ka false `Expected ":"` error:** program chalta tha. Terminal ka result sahi maano, editor ka warning nahi.

### Sawal-jawab
- **`data` toh pehle se dictionary hai, phir nayi kyun banayi?** Kyunki `data` mein bahut faltu fields hain, aur uske None "Not set" nahi hue. Nayi dictionary chhoti aur saaf hai.
- **`if profile not in history` kyun nahi?** Poore dictionary ko compare karta hai, sirf login ko nahi.
- **Append mein kya jaata hai?** Poori nayi `profile` dictionary, loop ke baad, sirf jab `found` False ho.
- **Test ko ek hi run mein kyun nahi, alag launch kyun?** Kyunki load shuru mein ek baar chalta hai.

