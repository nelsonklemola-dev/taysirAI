import math
import random
import streamlit as st

bot_name: str = "Taysir"

st.set_page_config(page_title=f"{bot_name} - Chatbot", page_icon="Screenshot_20261130_204902_Photos.jpg")
st.title(f"{bot_name}")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": f"yo oon {bot_name} mut vaa se AI versio!"}
    ]

# Tracks multi-step prompts like "anna eka luku" -> "anna toka luku"
if "flow" not in st.session_state:
    st.session_state.flow = None
if "data" not in st.session_state:
    st.session_state.data = {}


def parse_float(text: str) -> float:
    return float(text.strip().replace(",", "."))


def parse_int(text: str) -> int:
    return int(text.strip())


def handle_flow(text: str) -> str:
    flow = st.session_state.flow
    data = st.session_state.data

    # 1. Kertolasku (multiplication)
    if flow == "mul_first":
        try:
            data["eka"] = parse_float(text)
            st.session_state.flow = "mul_second"
            return "Anna mul toka luku: "
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: anna mul vaa reaalilukuja, esim niiku 3 ja 4"

    if flow == "mul_second":
        try:
            toka = parse_float(text)
            ans = data["eka"] * toka
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: {ans:g}"
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: anna mul vaa reaalilukuja, esim niiku 3 ja 4"

    # Division
    if flow == "div_first":
        try:
            data["eka"] = parse_float(text)
            st.session_state.flow = "div_second"
            return f"{bot_name}: anna toka luku: "
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: anna kaks lukua numeroina"

    if flow == "div_second":
        try:
            toka = parse_float(text)
            ans = data["eka"] / toka
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: {ans:g}"
        except ZeroDivisionError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: nollalla ei voi jakaa"
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: anna kaks lukua numeroina"

    # Percentage of a number
    if flow == "percent_rate":
        try:
            data["percent"] = parse_float(text)
            st.session_state.flow = "percent_value"
            return f"{bot_name}: mistä luvusta lasketaan prosentti?"
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: anna prosentti numerona"

    if flow == "percent_value":
        try:
            value = parse_float(text)
            ans = data["percent"] * value / 100
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: {ans:g}"
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: anna luku numerona"

    # Square area
    if flow == "square_side":
        try:
            side = parse_float(text)
            st.session_state.flow = None
            data.clear()
            if side < 0:
                return f"{bot_name}: sivun pituus ei voi olla negatiivinen"
            return f"{bot_name}: neliön pinta-ala on {side ** 2:g}"
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: anna sivun pituus numerona"

    # Triangle area
    if flow == "triangle_base":
        try:
            base = parse_float(text)
            if base < 0:
                st.session_state.flow = None
                data.clear()
                return f"{bot_name}: kanta ei voi olla negatiivinen"
            data["base"] = base
            st.session_state.flow = "triangle_height"
            return f"{bot_name}: anna kolmion korkeus"
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: anna kanta numerona"

    if flow == "triangle_height":
        try:
            height = parse_float(text)
            st.session_state.flow = None
            base = data["base"]
            data.clear()
            if height < 0:
                return f"{bot_name}: korkeus ei voi olla negatiivinen"
            return f"{bot_name}: kolmion pinta-ala on {base * height / 2:g}"
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: anna korkeus numerona"

    # Circle area
    if flow == "circle_radius":
        try:
            radius = parse_float(text)
            st.session_state.flow = None
            data.clear()
            if radius < 0:
                return f"{bot_name}: säde ei voi olla negatiivinen"
            return f"{bot_name}: ympyrän pinta-ala on {math.pi * radius ** 2:g}"
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: anna säde numerona"

    # 2. Neliöjuuri (square root)
    if flow == "sqrt_num":
        try:
            luku = parse_float(text)
            st.session_state.flow = None
            data.clear()
            if luku < 0:
                return f"{bot_name}: mä en ikin laske reaalista neliöjuurta negatiivisesta luvust"
            return f"{bot_name}: {math.sqrt(luku):g}"
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: anna mul luku, esim 25"

    # 3. Derivaatta (a * x^n)
    if flow == "deriv_a":
        try:
            data["a"] = parse_float(text)
            st.session_state.flow = "deriv_n"
            return f"{bot_name}: Anna eksponentti n: "
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: anna kerroin ja eksponentti numeroina"

    if flow == "deriv_n":
        try:
            n = parse_float(text)
            a = data["a"]
            uusi_kerroin = a * n
            uusi_eksponentti = n - 1
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: derivaatta on {uusi_kerroin:g}*x^{uusi_eksponentti:g}"
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: anna kerroin ja eksponentti numeroina"

    # 4. Pluslasku (addition)
    if flow == "add_first":
        try:
            data["num1"] = parse_float(text)
            st.session_state.flow = "add_second"
            return f"{bot_name}: anna toka luku: "
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: vitsi äyssi"

    if flow == "add_second":
        try:
            num2 = parse_float(text)
            ans = data["num1"] + num2
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: se on {ans:g}"
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: vitsi äyssi"

    # 5. Asteet radiaaneiksi
    if flow == "deg_to_rad":
        try:
            asteet = parse_float(text)
            radiaanit = math.radians(asteet)
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: {asteet:g} astet = {radiaanit:.6f} rad"
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: anna mul asteet numerona, esim 180"

    # 6. Potenssi (kantaluku ^ eksponentti)
    if flow == "pow_base":
        try:
            data["base"] = parse_float(text)
            st.session_state.flow = "pow_exp"
            return f"{bot_name}: anna potenssi: "
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: ooks oikeest tyhmä?!"

    if flow == "pow_exp":
        try:
            exp = parse_int(text)
            base = data["base"]
            st.session_state.flow = None
            data.clear()
            if base == 0 and exp < 0:
                return f"{bot_name}: bro nolla ei voi korottaa negatiiviseen potenssiin"
            return f"{bot_name}: {base:g}^{exp} = {base ** exp:g}"
        except ValueError:
            st.session_state.flow = None
            data.clear()
            return f"{bot_name}: ooks oikeest tyhmä?!"

    st.session_state.flow = None
    return f"{bot_name}: tä vitsiä sä selität!?"


def respond(user_input: str) -> str:
    clean = user_input.strip().lower()

    if st.session_state.flow is not None:
        return handle_flow(user_input)

    if clean in ["moi", "hei", "terve", "yo"]:
        return "sanoin jo moi, mitä vitsii sä haluut?!"
    if clean in ["miks oot AI", "miks oot AI?", "miks oot ai versio", "Miksi olet ai" "miks oot ai"]:
        return f"{bot_name}: nooo, Nelson teki mut AI'ks, mä oon oikeesti ihminen"
    if clean in ["kakka"]:
        return f"{bot_name}: joo oon lowkey Tom Pearl."
    if clean in ["miten menee", "mite menee", "mitä kuuluu"]:
        return f"{bot_name}: kaikki hyvi veli, ent sul?"
    if clean in ["goonaaks", "goonaaks bro", "goonaaks veli", "goonaaksä", "goonaatsä", "goonaatko sinä"]:
        return f"{bot_name}: joo joka päivä."
    if clean in ["mikä on sun lempiväri", "mikä on sun lempiväri", "mikä o sun lempiväri" "lempiväri"]:
        return f"{bot_name}: ei mul oo lempivärii!?"
    if clean in ["onks kivaa", "onko kivaa", "onksul kivaa", "onko sinulla kivaa" ]:
        return f"{bot_name}: no ei vitsis oo, nelson muutti mut AI'ks"
    if clean in ["mikä on sun lempiruoka", "mikä on sun lempiruoka", "lempiruoka"]:
        return f"{bot_name}: en ees tiiä lowkey. Syön vaa punajuurii?"
    elif clean in ["hyvin menee", "hyvin menee veli", "hyvin bro", "iha hyvi", "hyvi", "hyvin", "hyvin menee bro"]:
        return f"{bot_name}: millo mä kysyin!?"
    if clean in ["mitä teet", "mitä sä teet", "mitä sä teet?"]:
        return f"{bot_name}: Syön pitsaa ja goonaan bro mitä muut"
    if clean in ["timeout t", "time out t"]:
        return f"{bot_name}: bro oo hiljaa bro!"
    if clean in ["sinä olet kaunis", "sinä olet komee", "oot kaunis", "oot komee", "oot kaunis veli", "oot komee veli", "oot kaunis bro", "oot komee bro", "oot söpä", "sä oot kaunis", "sä oot komee", "sä oot söpö"]:
        return f"{bot_name}: Ayo bro ooks homo?!"
    if clean in ["oot homo", "sä oot homo", "homo"]:
        return f"{bot_name}: ehk vähä, mut ei puhuta tost sshhh"
    if clean in [
        "mikä on elämän tarkoitus",
        "mikä o elämän tarkotus",
        "mikä on elämän tarkotus",
        "mikä o elämän tarkoitus",
        "mikä on elämän tarkoitus?",
    ]:
        return f"{bot_name}: sssh mä en ees tiiä, syön ite vaa pitsää ja pelaan gta6"
    if clean in ["big t", "iso t", "oot big t", "oot iso t", "sä oot big t", "sä oot iso t"]:
        return random.choice([
            f"{bot_name}: sano toi viel kerra sä näät",
            f"{bot_name}: pääskii!",
            f"{bot_name}: oo vitsi hiljaa"
        ])
    if clean in [
        "osaaks matikkaa?",
        "osaaks laskee matikkaa",
        "osaatsä laskee matikkaa",
        "osaaksä laskee matikkaa",
        "pystyks laskee matikkaa",
        "osaatko matikkaa",
        "osaatsä matikkaa",
    ]:
        return f"{bot_name}: sshh bro ofcourse mitä vitsiä"
    if clean in [
        "nähää",
        "nähtii",
        "moikka",
        "nhä",
        "nähti"
        "nähä",
        "nähää bro",
        "nähää veli",
        "nähään",
        "lopeta",
    ]:
        return f"{bot_name}: oo vitsi hiljaa, mee pois"
    
    
      # Kertolasku
    if clean in ["tehdään kertolasku", "kertolasku"]:
        st.session_state.flow = "mul_first"
        st.session_state.data = {}
        return "Anna mul eka luku: "

    # Division
    if clean in ["jakolasku", "jako", "tehdään jakolasku", "jaa", "miten jaetaan", "miten tehdään jakolasku"]:
        st.session_state.flow = "div_first"
        st.session_state.data = {}
        return f"{bot_name}: anna eka luku: "

    # Percentage of a number
    if clean in ["prosentti", "prosenttilasku", "laske prosentti"]:
        st.session_state.flow = "percent_rate"
        st.session_state.data = {}
        return f"{bot_name}: kuinka monta prosenttia?"

    # Area
    if clean in ["neliön pinta-ala", "neliön pinta ala", "laske neliön pinta-ala"]:
        st.session_state.flow = "square_side"
        st.session_state.data = {}
        return f"{bot_name}: anna neliön sivun pituus"

    if clean in ["kolmion pinta-ala", "kolmion pinta ala", "laske kolmion pinta-ala"]:
        st.session_state.flow = "triangle_base"
        st.session_state.data = {}
        return f"{bot_name}: anna kolmion kanta"

    if clean in ["ympyrän pinta-ala", "ympyrän pinta ala", "laske ympyrän pinta-ala"]:
        st.session_state.flow = "circle_radius"
        st.session_state.data = {}
        return f"{bot_name}: anna ympyrän säde"

    # Neliöjuuri
    if clean in ["neliöjuuri", "lasketaan neliöjuuri", "tehää neliöjuuri"]:
        st.session_state.flow = "sqrt_num"
        st.session_state.data = {}
        return "Minkä luvun neliöjuuren sä haluut veli? "

    # Derivaatta
    if clean in ["derivaatta", "lasketaan derivaatta", "derivoidaan", "derivoidaa", "miten derivoidaan", "miten derivoidaa"]:
        st.session_state.flow = "deriv_a"
        st.session_state.data = {}
        return f"{bot_name}: MÄ OON NIIN VIHAINEN! Anna funktion kerroin a (-funktio on a*x^n): "

    # Pluslasku
    if clean in ["tehää plus lasku", "plus laksku", "plussaa"]:
        st.session_state.flow = "add_first"
        st.session_state.data = {}
        return f"{bot_name}: hye anna mul kaks lukuu\n\nanna eka luku: "

    # Radiaani
    if clean in [
        "asteet radiaaneiksi",
        "muunna asteet radiaaneiksi",
        "radiaani",
        "radiaanit",
        "convert degrees to radians",
    ]:
        st.session_state.flow = "deg_to_rad"
        st.session_state.data = {}
        return f"{bot_name}: anna mul asteet numeroina: "

    # Fysiikka
    if clean in ["osaaks fysiikka", "osaatsä fysiikkaa", "osaaksä fysiikkaa"]:
        return f"{bot_name}: nah en viel. (muista viel)"

    # Potenssi
    if clean in ["potenssi", "lasketaan potenssi", "potenssilasku"]:
        st.session_state.flow = "pow_base"
        st.session_state.data = {}
        return f"{bot_name}: anna kantaluku: "

    return f"{bot_name}: tä vitsiä sä selität!?"


for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Kirjoita viesti..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    reply = respond(prompt)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)