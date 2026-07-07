# خذ هذا الكود كامل وانسخه والصقه في ملف جديد اسمه bot.py

import json
import os
import time
import random
import string
import re
import shutil
import threading
from datetime import datetime, date
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# ======== 1. التوكنات والإعدادات ========
API_KEY = "8959851285:AAHMAi2BSRyY0ka-UY2_P9_ZVs8cAG2TPoY"
TOKEN2 = "5400612821:AAHjxznwaDChYYkbmIKuQZSUQVdJTa0VvB8"
ADMIN_ID = 7167900199
BASE_URL = f"https://api.telegram.org/bot{API_KEY}"
BASE_URL2 = f"https://api.telegram.org/bot{TOKEN2}"

# ======== 2. دوال API ========
def bot_api(method, datas=None):
    if datas is None:
        datas = {}
    url = f"{BASE_URL}/{method}"
    if datas:
        response = requests.post(url, data=datas)
    else:
        response = requests.get(url)
    return response.json()

def bot(method, datas=None):
    if datas is None:
        datas = {}
    return bot_api(method, datas)

def jamalusd(method, datas=None):
    if datas is None:
        datas = {}
    url = f"{BASE_URL2}/{method}"
    if datas:
        response = requests.post(url, data=datas)
    else:
        response = requests.get(url)
    return response.json()

# ======== 3. دوال الملفات ========
def read_file(file_path, default=""):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except:
        return default

def write_file(file_path, content):
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    except:
        return False

def append_file(file_path, content):
    try:
        with open(file_path, 'a', encoding='utf-8') as f:
            f.write(content + "\n")
        return True
    except:
        return False

def delete_file(file_path):
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            return True
    except:
        pass
    return False

def file_exists(file_path):
    return os.path.exists(file_path)

def read_json(file_path, default=None):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return default if default is not None else {}

def write_json(file_path, data):
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# ======== 4. دوال مساعدة ========
def http_build_query(datas):
    if not datas:
        return ""
    return "&".join([f"{k}={v}" for k, v in datas.items()])

def YhyaSyrian(size):
    if size < 1000:
        return f"{size} B"
    elif (size / 1024) < 1000:
        return f"{round(size / 1024, 1)} KB"
    elif (size / 1024 / 1024) < 1000:
        return f"{round(size / 1024 / 1024, 1)} MB"
    elif (size / 1024 / 1024 / 1024) < 1000:
        return f"{round(size / 1024 / 1024 / 1024, 1)} GB"
    else:
        return f"{round(size / 1024 / 1024 / 1024 / 1024, 1)} TB"

def getUserIP():
    if request:
        ip = request.remote_addr
        if request.headers.get('HTTP_CF_CONNECTING_IP'):
            ip = request.headers.get('HTTP_CF_CONNECTING_IP')
        return ip
    return "127.0.0.1"

def generate_code(length=7):
    chars = string.ascii_lowercase + string.digits
    return ''.join(random.choices(chars, k=length))

def save(data):
    write_json('sales.json', data)

def rdod(data):
    write_json('rdod.json', data)

# ======== 5. دالة الإذاعة ========
def sender():
    members = read_file("users.txt", "").split("\n")
    members = [m.strip() for m in members if m.strip()]
    sting = read_json("sting.json", {})
    
    if 'send' not in sting:
        return 0
        
    send_data = sting['send']
    method = send_data.get('method', 'text')
    count = len(members)
    text = send_data.get('text', '')
    mode = send_data.get('mode', '')
    num = send_data.get('num', 0)
    from_id = send_data.get('from', '')
    mes = send_data.get('id', '')
    file_id = send_data.get('file', '')
    caption = send_data.get('caption', '')
    
    if 'ban' not in sting['send']:
        sting['send']['ban'] = 0
        
    ban_count = sting['send']['ban']
    
    for i in range(num, min(num + 31, count)):
        to = members[i].strip()
        if not to:
            ban_count += 1
            continue
            
        try:
            if method == 'text':
                ok = bot('sendMessage', {'chat_id': to, 'text': text})
            elif method == 'forward':
                ok = bot('forwardMessage', {
                    'chat_id': to,
                    'from_chat_id': from_id,
                    'message_id': mes
                })
            else:
                method_key = method.replace('_', '')
                ok = bot(f'send{method_key}', {
                    'chat_id': to,
                    method: file_id,
                    'caption': caption
                })
        except:
            ban_count += 1
            continue
            
        if not ok.get('ok', False):
            ban_count += 1
            continue
            
        if mode == 'pin':
            try:
                bot('pinChatMessage', {
                    'chat_id': to,
                    'message_id': ok.get('result', {}).get('message_id', 0)
                })
            except:
                pass
    
    all_count = count - ban_count
    
    if i >= count:
        bot('editMessageText', {
            'chat_id': from_id,
            'message_id': mes,
            'text': f"""
تم الإنتهاء من الإذاعة بنجاح ✓
عدد الأشخاص التي تم الإرسال إليهم : {i} 👤
عدد الأشخاص التي قامو بحظر البوت {ban_count} 💔
عدد الأشخاص التي وصلت لهم الإذاعة {all_count} 🗣️
"""
        })
        if 'send' in sting:
            del sting['send']
        write_json("sting.json", sting)
    else:
        syria = round(count / 100, 2)
        nesb = f"{round(i / syria, 1)}%"
        bot('editMessageText', {
            'chat_id': from_id,
            'message_id': mes,
            'text': f"""
تم الإذاعة لـ
عدد الأشخاص التي تم الإرسال إليهم : {i} 👤
عدد الأشخاص التي قامو بحظر البوت {ban_count} 💔
نسبة الأشخاص التي وصلت لهم الإذاعة هي : {nesb}
جاري الإذاعة للباقي 😉
""",
            'reply_markup': json.dumps({
                'inline_keyboard': [[
                    {'text': 'الاستمرار بالإذاعة 💕', 'url': f"https://{request.host}{request.path}"}
                ]]
            })
        })
        sting['send']['num'] = i
        sting['send']['ban'] = ban_count
        write_json("sting.json", sting)
    
    return i

# ======== 6. معالجة الأزرار ========
def handle_callback(chat_id, message_id, data, callback_query):
    stingggg = read_json('stingggg.json', {
        'stingggg': {'admins': [], 'band': []},
        'com': {},
        'bot': 'on',
        'twasss': 'on'
    })
    sales = read_json('sales.json', {'sales': {}})
    rd = read_json('rdod.json', {'rd': {}})
    roadt = read_json('roadt.json', {'roadt': {}})
    
    if data == 'c':
        user = callback_query.get('from', {}).get('username', '')
        bot_status = 'مفعل ✅' if stingggg.get('bot') == 'on' else 'معطل ❎'
        twasss_status = 'مفعل ✅' if stingggg.get('twasss') == 'on' else 'معطل ❎'
        
        keyboard = {
            'inline_keyboard': [
                [{'text': f"عمل البوت : {bot_status}", 'callback_data': "bot"}, {'text': f"اشعار الدخول: {twasss_status}", 'callback_data': "twasss"}],
                [{'text': 'الاختصارات 🍃', 'callback_data': "comm"}],
                [{'text': "قسم الردود 🔱", 'callback_data': "rdod"}],
                [{'text': 'تعين رسالة ستارت 🙋‍♂️', 'callback_data': "startjj"}],
                [{'text': 'قسم الحظر ⚠️', 'callback_data': "band"}],
                [{'text': 'قسم الادمنيه️', 'callback_data': "addadm"}],
                [{'text': "قسم الاشتراك الاجباري 💳", 'callback_data': "ch"}],
                [{'text': 'قسم الاحصائيات ⚜', 'callback_data': "starts"}],
                [{'text': "قسم الاذاعه 📨", 'callback_data': "adaan"}],
                [{'text': 'اعدادات بوت متجر', 'callback_data': "stengbott"}]
            ]
        }
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': f"- مرحبـٲ عـزيزي الـمـطـور @{user} 👋🏻\n- انت المـطـور الاسـاسـي هـنـا 👑\n- اليـكـ ازرار تحـكـم في الـبوت 🤖",
            'reply_markup': json.dumps(keyboard)
        })
    
    elif data == 'rdod':
        alrdod_status = 'مفعل ✅' if stingggg.get('alrdod') == 'on' else 'معطل ❎'
        keyboard = {
            'inline_keyboard': [
                [{'text': "أضف رد ➕", 'callback_data': "addrd"}, {'text': "الردود 💬", 'callback_data': "Rdod"}],
                [{'text': f"الردود 🍃 «{alrdod_status}»", 'callback_data': "alrdod"}],
                [{"text": "رجوع 🔙", "callback_data": "c"}]
            ]
        }
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': "• مرحبا بك في قسم الردود 👮‍♀️\n- يمكنك اضافه ردود وحذفها",
            'reply_markup': json.dumps(keyboard)
        })
    
    elif data == 'addrd':
        rd_data = read_json('rdod.json', {})
        rd_data['id'] = chat_id
        rdod(rd_data)
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': "قم بإرسال الكلمة الأن 📪",
            'reply_markup': json.dumps({
                'inline_keyboard': [[{'text': "إلغاء ❎", 'callback_data': "rdod"}]]
            })
        })
    
    elif data == 'Rdod':
        rd_data = read_json('rdod.json', {'rd': {}})
        keyboard = {'inline_keyboard': []}
        for key in rd_data.get('rd', {}):
            keyboard['inline_keyboard'].append([
                {'text': key, 'callback_data': 's'},
                {'text': '🗑️', 'callback_data': f"delrd×{key}"}
            ])
        keyboard['inline_keyboard'].append([{'text': 'رجوع 🔙', 'callback_data': 'rdod'}])
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': "تفضل عزيزي قائمة الردود",
            'reply_markup': json.dumps(keyboard)
        })
    
    elif data.startswith('delrd×'):
        key = data.split('×')[1]
        rd_data = read_json('rdod.json', {'rd': {}})
        if key in rd_data.get('rd', {}):
            del rd_data['rd'][key]
            rdod(rd_data)
        handle_callback(chat_id, message_id, 'Rdod', callback_query)
    
    elif data == 'comm':
        keyboard = {'inline_keyboard': []}
        for code, sale in stingggg.get('com', {}).items():
            keyboard['inline_keyboard'].append([
                {'text': sale.get('com1', ''), 'callback_data': 's'},
                {'text': '🗑️', 'callback_data': f"dellll×{code}"}
            ])
        keyboard['inline_keyboard'].append([{'text': 'إضافة اختصار 🌱', 'callback_data': 'adddcd'}])
        keyboard['inline_keyboard'].append([{'text': '- رجوع', 'callback_data': 'c'}])
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': '• مرحبا بك في قسم الاختصارات ✨\n- يمكنك وضع اوامر مختصره في البوت',
            'reply_markup': json.dumps(keyboard)
        })
    
    elif data == 'adddcd':
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': '• ارسل الاختصار الان بدون / مثال : start - رساله البدء',
            'reply_markup': json.dumps({
                'inline_keyboard': [[{'text': '- إلغاء الأمر 🚫', 'callback_data': 'c'}]]
            })
        })
        stingggg['modee'] = 'add'
        write_json('stingggg.json', stingggg)
    
    elif data.startswith('dellll×'):
        code = data.split('×')[1]
        if code in stingggg.get('com', {}):
            del stingggg['com'][code]
            write_json('stingggg.json', stingggg)
        handle_callback(chat_id, message_id, 'comm', callback_query)
    
    elif data == 'band':
        band_list = stingggg.get('stingggg', {}).get('band', [])
        band_count = len(band_list)
        keyboard = {
            'inline_keyboard': [
                [{'text': f"المحظورين 📛 «{band_count}»", 'callback_data': "bander"}],
                [{'text': "حظر ➕⛔", 'callback_data': "bandadd"}, {'text': "إلغاء حظر ➖⛔", 'callback_data': "delband"}],
                [{'text': "مسح المحضورين 🚮🚫", 'callback_data': "bandajjdd"}],
                [{'text': 'رجوع 🔙', 'callback_data': 'c'}]
            ]
        }
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': "• مرحبا بك في قسم الحظر 👮‍♀️\n- يمكنك حظر شخص & الغاء حظر شخص ☣",
            'reply_markup': json.dumps(keyboard)
        })
    
    elif data == 'bander':
        band_list = stingggg.get('stingggg', {}).get('band', [])
        s = ""
        for band_id in band_list:
            if band_id:
                s += f"`{band_id}` » [للدخول إلى الحساب 🍃](tg://user?id={band_id})\n"
        if not s:
            s = "لا يوجد محظورين 📛"
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': f"إليك قائمة المحظورين 📛\n{s}",
            'parse_mode': "MarkDown",
            'reply_markup': json.dumps({
                'inline_keyboard': [[{'text': "رجوع 🔙", 'callback_data': "band"}]]
            })
        })
    
    elif data == 'bandadd' or data == 'delband':
        action_text = 'لأحظره من البوت 📛' if data == 'bandadd' else 'لأزيله من المحظورين 😃'
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': f"أرسل الان ايدي 🆔 الشخص {action_text}",
            'reply_markup': json.dumps({
                'inline_keyboard': [[{'text': "إلغاء ❎", 'callback_data': "band"}]]
            })
        })
        if 'stingggg' not in stingggg:
            stingggg['stingggg'] = {}
        stingggg['stingggg']['stingggg'] = data
        stingggg['stingggg']['id'] = chat_id
        write_json('stingggg.json', stingggg)
    
    elif data == 'bandajjdd':
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': 'تم حذف جميع المحظورين 🚮🚫',
            'reply_markup': json.dumps({
                'inline_keyboard': [[{'text': 'العودة', 'callback_data': 'band'}]]
            })
        })
        if 'stingggg' in stingggg and 'band' in stingggg['stingggg']:
            del stingggg['stingggg']['band']
        write_json('stingggg.json', stingggg)
    
    elif data == 'addadm':
        admins = stingggg.get('stingggg', {}).get('admins', [])
        admin_count = len(admins)
        keyboard = {
            'inline_keyboard': [
                [{'text': f"الأدمنة 👥👮 «{admin_count}»", 'callback_data': "admins"}],
                [{'text': "رفع مشرف ⁦👮🏻‍♂️⁩", 'callback_data': "addadmin"}, {'text': "تنزيل مشرف ⁦👳🏻‍♂️⁩", 'callback_data': "deladmin"}],
                [{"text": "مسح الادمنيه 🚮💂‍♂️", "callback_data": "dalalladmin"}],
                [{"text": "رجوع 🔙", "callback_data": "c"}]
            ]
        }
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': "• مرحبا بك في الادمنيه 👮‍♀️\n- يمكنك رفع ادمن وتنزيل ادمن 👮🏻‍♂️",
            'reply_markup': json.dumps(keyboard)
        })
    
    elif data == 'admins':
        admins = stingggg.get('stingggg', {}).get('admins', [])
        addmins = ""
        for admin_id in admins:
            try:
                chat_info = bot('getChat', {'chat_id': admin_id})
                name = chat_info.get('result', {}).get('first_name', admin_id)
                addmins += f"[{name}](tg://user?id={admin_id})\n"
            except:
                addmins += f"{admin_id}\n"
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': f"تفضل عزيزي الأدمن ⁦👮🏻‍♂️⁩ قائمة الأدمنة 📃\n{addmins}",
            'parse_mode': "MarkDown",
            'reply_markup': json.dumps({
                'inline_keyboard': [[{'text': 'رجوع 🔙', 'callback_data': 'addadm'}]]
            })
        })
    
    elif data == 'Nkatn':
        setengss = read_file("setengss.txt", "1")
        ccoin = read_file("ccoin.txt", "5")
        hadehday = read_file("hadehday.txt", "1")
        setcoin1 = read_file("setcoin1.txt", "1")
        
        keyboard = {
            'inline_keyboard': [
                [{'text': '🎁 ¦ إنشاء هدية', 'callback_data': "offerfree"}],
                [{'text': '🔄 ¦ تعيين عدد نقاط تحويل', 'callback_data': "ccoin"}],
                [{'text': '➕ ¦ إرسال نقاط', 'callback_data': "sendcoin"}, {'text': '➖ ¦ خصم نقاط', 'callback_data': "takecoin"}],
                [{'text': "تصفير النقاط 🗑️", 'callback_data': 'delallnkat'}],
                [{'text': '📬 ¦ إرسال نقاط للكل', 'callback_data': "sendcoincc"}, {'text': '📈 ¦ خصم نقاط للكل', 'callback_data': "sendcoinxx"}],
                [{'text': 'تعيين عدد نقاط الدخول ☢', 'callback_data': "setengss"}],
                [{'text': 'تعيين عدد نقاط الهديه اليوميه 🎁', 'callback_data': "hadehday"}],
                [{"text": "رجوع 🔙", "callback_data": "stengbott"}]
            ]
        }
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': f"اهلا عزيزي في قسم ارسال نقاط وا خصم نقاط وا انشاء هدايا\nعدد نقاط الدخول : {setengss} 💰\nعدد نقاط تحويل : {ccoin} 💰\nعدد نقاط الهديه : {hadehday} 💰",
            'reply_markup': json.dumps(keyboard)
        })
    
    elif data == 'adaan':
        keyboard = {
            'inline_keyboard': [
                [{'text': "اذاعه قنواة 📡", 'callback_data': "adaanq"}],
                [{'text': '📝 ¦ إرسال رسالة', 'callback_data': "sendmessage"}],
                [{'text': "إذاعة 📣👤", 'callback_data': 'sendprofile'}, {'text': "اذاعه بلتوجيه 🔄", 'callback_data': "forward"}],
                [{"text": "رجوع 🔙", "callback_data": "c"}]
            ]
        }
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': "اهلا بك عزيزي في قسم الاذاعه 🤗👇",
            'reply_markup': json.dumps(keyboard)
        })
    
    elif data == 'adaanq':
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': "قم بإرسال أي شيء حتى أرسله لـالقنوات",
            'reply_markup': json.dumps({
                'inline_keyboard': [[{'text': 'رجوع 🔙', 'callback_data': 'adaan'}]]
            })
        })
        write_file("yhya", "send")
    
    elif data == 'sendprofile':
        members = read_file("users.txt", "").split("\n")
        members = [m.strip() for m in members if m.strip()]
        count = len(members)
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': f"قم بإرسال أي شيء حتى أرسله لـ {count} عضو 👤",
            'reply_markup': json.dumps({
                'inline_keyboard': [[{'text': 'إلغاء ❎', 'callback_data': 'adaan'}]]
            })
        })
        sting = read_json("sting.json", {})
        sting['sting'] = {'sting': 'send', 'id': chat_id}
        write_json("sting.json", sting)
    
    elif data == 'forward':
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': "قم بإرسال أي شيء لأقوم بتوجيهه لجميع الأعضاء 📣",
            'reply_markup': json.dumps({
                'inline_keyboard': [[{'text': "إلغاء ❎", 'callback_data': "adaan"}]]
            })
        })
        sting = read_json("sting.json", {})
        sting['sting'] = {'sting': 'forward', 'id': chat_id}
        write_json("sting.json", sting)
    
    elif data == 'startjj':
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': """اهلا عزيزي ارسل الان رسالة ستارت 🙋‍♂️
لطبع الاسم اكتب #name
لطبع النقاط اكتب #points
لطبع الايدي اكتب #id
لطبع المعرف اكتب #user""",
            'reply_markup': json.dumps({
                'inline_keyboard': [[{"text": "رجوع 🔙", "callback_data": "c"}]]
            })
        })
        write_file("sting.txt", "start1")
    
    elif data == 'ch':
        ch1 = stingggg.get('stingggg', {}).get('ch1', 'لا يوجد')
        ch2 = stingggg.get('stingggg', {}).get('ch2', 'لا يوجد')
        
        keyboard = {
            'inline_keyboard': [
                [{'text': f"{ch1}", 'callback_data': "ch"}],
                [{'text': "وضع قناة 👌", 'callback_data': "ch1add"}, {'text': "حذف قناة 🤟", 'callback_data': "ch1del"}],
                [{'text': f"{ch2}", 'callback_data': "ch"}],
                [{'text': "وضع قناة 😼", 'callback_data': "ch2add"}, {'text': "حذف قناة 🤙", 'callback_data': "ch2del"}],
                [{'text': 'رجوع 🔙', 'callback_data': 'c'}]
            ]
        }
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': "اهلا عزيزي 🙋‍♂️ اليك قسم الاشتراك الاجباري",
            'reply_markup': json.dumps(keyboard)
        })
    
    elif data == 'stengbott':
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': "*مرحباً عزيزي المطور 🔥.*",
            'parse_mode': "MarkDown",
            'reply_markup': json.dumps({
                'inline_keyboard': [
                    [{'text': '🏷 ¦ جميع السلع', 'callback_data': 'del'}],
                    [{'text': '🛒 ¦ إضافة سلعة', 'callback_data': 'add'}, {'text': '➖ ¦ حذف سلعة', 'callback_data': 'deljj'}],
                    [{'text': '🎁 ¦ قسم النقاط', 'callback_data': "Nkatn"}],
                    [{"text": "رجوع 🔙", "callback_data": "c"}]
                ]
            })
        })
    
    elif data == 'starts':
        users = read_file("users.txt", "").split("\n")
        users = [u.strip() for u in users if u.strip()]
        user_count = len(users)
        
        band_list = stingggg.get('stingggg', {}).get('band', [])
        band_count = len(band_list)
        
        admins = stingggg.get('stingggg', {}).get('admins', [])
        admin_count = len(admins)
        
        s = ""
        for band_id in band_list[:5]:
            if band_id:
                s += f"`{band_id}`\n"
        
        addmins = ""
        for admin_id in admins[:5]:
            try:
                chat_info = bot('getChat', {'chat_id': admin_id})
                name = chat_info.get('result', {}).get('first_name', admin_id)
                addmins += f"[{name}](tg://user?id={admin_id})\n"
            except:
                addmins += f"{admin_id}\n"
        
        bot('editMessageText', {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': f"""احصائيات البوت:🔱
📮 عدد المشتركين : {user_count}
المحظورين 📛 «{band_count}»
{s}
الأدمنة 👥👮 «{admin_count}»
{addmins}""",
            'parse_mode': "MarkDown",
            'reply_markup': json.dumps({
                'inline_keyboard': [[{'text': 'رجوع ', 'callback_data': 'c'}]]
            })
        })
    
    else:
        try:
            bot('answerCallbackQuery', {
                'callback_query_id': callback_query.get('id'),
                'text': "هذا الزر غير مفعل حالياً",
                'show_alert': True
            })
        except:
            pass

# ======== 7. Webhook الرئيسي ========
@app.route(f"/webhook/{API_KEY}", methods=["POST"])
def webhook():
    try:
        update = request.get_json()
        if not update:
            return jsonify({"status": "ok"})
        
        # التحقق من IP
        ip = getUserIP()
        ip_parts = ip.split('.')
        yhya_syrian = json.dumps(update)
        
        if len(ip_parts) > 1 and ip_parts[0] != "91" and ip_parts[1] != "108":
            if 'update_id' in yhya_syrian:
                return jsonify({"status": "ok"})
        
        # تحميل البيانات
        sting = read_json("sting.json", {})
        stingggg = read_json("stingggg.json", {
            'stingggg': {'admins': [], 'band': []},
            'com': {},
            'bot': 'on',
            'twasss': 'on'
        })
        
        # معالجة الإذاعة
        if sting.get('send') is not None and not update:
            sender()
            return jsonify({"status": "ok"})
        
        # استخراج البيانات
        message = update.get('message', {})
        callback_query = update.get('callback_query', {})
        
        # معالجة الرسائل
        if message:
            chat_id = message['chat']['id']
            text = message.get('text', '')
            from_user = message.get('from', {})
            username = from_user.get('username', '')
            first_name = from_user.get('first_name', '')
            message_id = message.get('message_id', 0)
            
            # معالجة /start
            if text and text == '/start':
                admins = stingggg.get('stingggg', {}).get('admins', [])
                if chat_id == ADMIN_ID or chat_id in admins:
                    keyboard = {
                        'inline_keyboard': [
                            [{'text': "لوحة التحكم", 'callback_data': "c"}]
                        ]
                    }
                    bot('sendMessage', {
                        'chat_id': chat_id,
                        'text': f"مرحباً مطور @{username} 👋",
                        'reply_to_message_id': message_id,
                        'reply_markup': json.dumps(keyboard)
                    })
                else:
                    start_text = read_file("start.txt", "👋 مرحباً بك في البوت!")
                    bot('sendMessage', {
                        'chat_id': chat_id,
                        'text': start_text,
                        'reply_to_message_id': message_id
                    })
            
            # معالجة /id
            elif text and text == '/id':
                bot('sendMessage', {
                    'chat_id': chat_id,
                    'text': f"ايديك: `{chat_id}`",
                    'parse_mode': "MarkDown",
                    'reply_to_message_id': message_id
                })
            
            # معالجة إضافة اختصار
            elif text and stingggg.get('modee') == 'add':
                parts = text.split(' - ')
                if len(parts) == 2:
                    code = generate_code()
                    if 'com' not in stingggg:
                        stingggg['com'] = {}
                    stingggg['com'][code] = {'com1': parts[0], 'com2': parts[1]}
                    stingggg['modee'] = None
                    write_json('stingggg.json', stingggg)
                    bot('sendMessage', {
                        'chat_id': chat_id,
                        'text': "تم حفظ الاختصار ✅",
                        'reply_to_message_id': message_id
                    })
            
            # معالجة تعيين رسالة ستارت
            elif text and read_file("sting.txt") == "start1":
                write_file("start.txt", text)
                delete_file("sting.txt")
                bot('sendMessage', {
                    'chat_id': chat_id,
                    'text': "تم حفظ رسالة الترحيب ✅",
                    'reply_to_message_id': message_id
                })
        
        # معالجة الأزرار
        elif callback_query:
            data = callback_query.get('data', '')
            chat_id = callback_query['message']['chat']['id']
            message_id = callback_query['message']['message_id']
            handle_callback(chat_id, message_id, data, callback_query)
        
        return jsonify({"status": "ok"})
        
    except Exception as e:
        print(f"خطأ: {e}")
        return jsonify({"status": "error"}), 500

# ======== 8. تشغيل البوت ========
if __name__ == "__main__":
    # إنشاء الملفات الافتراضية
    if not file_exists("start.txt"):
        write_file("start.txt", "👋 مرحباً بك في البوت!")
    
    if not file_exists("users.txt"):
        write_file("users.txt", "")
    
    if not file_exists("stingggg.json"):
        write_json("stingggg.json", {
            'stingggg': {'admins': [], 'band': []},
            'com': {},
            'bot': 'on',
            'twasss': 'on'
        })
    
    if not file_exists("sales.json"):
        write_json("sales.json", {'sales': {}, 'allllyhya': 0})
    
    if not file_exists("rdod.json"):
        write_json("rdod.json", {'rd': {}})
    
    print("🤖 البوت شغال!")
    app.run(host="0.0.0.0", port=5000, debug=False)
