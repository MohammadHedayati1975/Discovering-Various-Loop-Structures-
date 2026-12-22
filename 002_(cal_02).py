import time
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import re

import shutil
from colorama import *
import os
import pandas
from tqdm import tqdm

matplotlib.use('TkAgg')
os.environ["PATH"] += os.pathsep + 'G:/Python_Pycharm_Projects/Graphviz/bin'
pandas.options.display.max_rows = 1000000
pandas.options.display.max_columns = 100
t1 = time.time()

os.chdir('Evaluation')

# ---------------------------------------
# خواندن لاگ فایل و تبدیل به لیست
# در کد زیر فایل لاگ که به صورت TXT است به لیست تبدیل می کنیم
# عبارت line.strip('\n') جهت حذف '\n' یعنی خط جدید در انتهای دنباله هاست
f = open(r'new_log.txt', 'r')
print('در حال خواندن لاگ فایل ...')
log = []
[log.append(line.strip('\n')) for line in f]
# رسم نمودار همه ی دنباله های لاگ فایل اصلی
# for i in range(len(log)):
#     plt.scatter(len(log[i]), i, c='lightgreen')
# ---------------------------------------
# print(Fore.BLUE, 49 * '--')
# print(Fore.RESET)
# t2 = time.time()
# # phase1
# print(f'Duration of phase1 is: {(t2 - t1) / 60} minute(s)')
# t3 = time.time()

# ---------------------------------------------------
found_match_patterns = []
temp_result = []
temp_group = []  # نگهداری همه الگوهای یافته شده
grouped_patterns = {}
unique_group = []
export_list_02 = []

# در زیر هر یک از ساختارهایی که مورد بررسی قرار می گیرد
# از حالت کامنت خارج شود
# ---------------------------------------
# حلقه تک وظیفه ای ساده
# regEX = r'(.)(\1)+'
# دو وظیفه ای عمودی
regEX=r'(.)(?!\1)(.)(\1\2)*\1'
# حلقه دو وظیفه ای افقی
# regEX = r'(.)(?!\1)(.)(\1\2)+'
# حلقه سه وظیفه ای (افقی)
# regEX=r'(.)(?!\1)(.)(?!\1)(?!\2)(.)(\1\2\3)+'
# حلقه های سه وظیفه ای عمودی
# regEX=r'([A-Z])(?!\1)([A-Z])(?!\1|\2)([A-Z])\1(\2\3\1)*'

if regEX == r'(.)(\1)+':
    dic_name = 'simple_loop'
elif regEX == r'(.)(?!\1)(.)(\1\2)*\1':
    dic_name = '2_task_vertical'
elif regEX == r'(.)(?!\1)(.)(\1\2)+':
    dic_name = '2_task_horizontal'
elif regEX == r'(.)(?!\1)(.)(?!\1)(?!\2)(.)(\1\2\3)+':
    dic_name = '3_task_loop'
elif regEX == r'([A-Z])(?!\1)([A-Z])(?!\1|\2)([A-Z])\1(\2\3\1)*':
    dic_name = '3_task_vertical'

# ---------------------------------------
# در زیر فایل pattern_name.txt الگوهایی که در این کد انتخاب می شوند
# را در خود نگهداری می کند تا در کد 004_(Auto_Verify_Add_Evaluation_New_Model).py
# مورد استفاده قرار گیرد
f=open(r'pattern_name.txt','w')
f.write(dic_name)
f.write('\n')
f.close()
# ---------------------------------------

if os.path.exists('Idea_result_02'):
    exit
else:
    os.mkdir('Idea_result_02')
# shutil.rmtree('Idea_result_02')
# ---------------------------------------
# برای اینکه همه فایل های خروجی این کد در فولد Idea_result_02 قرار بگیرند
# ابتدا فولدر Idea_result_02 را ساخته سپس محل را به آن تغییر می دهیم
# اگر هم این دایرکتوری از قبل وجود داشته باشد آنرا ابتدا توسط if بالا حذف می کنیم

os.chdir('Idea_result_02')
if os.path.exists(dic_name):
    shutil.rmtree(dic_name)

os.mkdir(dic_name)
os.chdir(dic_name)
# current_dir = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------
# فایل زیر لاگی است که دنباله هایی که الگو را داشتند با اندیس واقعی آنها
# در لاگ اصلی، ذخیره می کند
file = open(r'ex_log02_no_condition.txt', 'w')
print('در حال کشف الگوی دلخواه توسط Regular Expression ...')
for num in range(len(log)):  # پیمایش دنباله های لاگ فایل
    # حلقه زیر تمام مطابقت های موجود در هر دنباله را پیمایش می کند
    # و نتایج مطابقت ها در دنباله مورد نظر را در لیستی به نام temp_result ذخیره می کند
    # در نهایت لیست temp_result که حاوی هر تعداد از مطابقت های یافته شده در دنباله است
    # به عنوان یک عضو در لیست found_match_patterns ذخیره می گردد
    # پیمایش لاگ و یافتن الگوی خواسته شده در دنباله ها به هر تعدادی که وجود دارند
    # اگر از re.search استفاده می کردیم اولین یافته را خروجی می داد
    # ------------------------------------------------------------
    # فایل ex_log02_no_condition.txt که حاوی دنباله هایی است که الگو را شامل می شود
    # لیست خالی ثبت می گردد تا فقط دنباله های شامل الگو در فایل ذخیره شوند

    for m in re.finditer(regEX, log[num]):
        # نگهداری موقت الگو های موجود در یک دنباله از لاگ با ویژگی های
        # پوزیشن شروع و پایان و خود الگوی یافته شده و نیز اندیس آن
        mid_pattern = (m.start() + 1 + m.end()) / 2
        found_pattern = (num, m.start() + 1, m.end(), mid_pattern, m.group(0), len(m.group(0)), len(log[num]))
        temp_result.append(found_pattern)
        # نگهداری همه ی الگوهای یافته شده
        temp_group.append(found_pattern)
        # گروه بندی الگوها با سرگروه ها
        if m.group(0) not in grouped_patterns:
            grouped_patterns[m.group(0)] = []
            unique_group.append(m.group(0))  # نگهداری گروه های یکه
        # Add the item to the corresponding group
        grouped_patterns[m.group(0)].append(found_pattern)
    # در زیر همه ی الگوهای یافته شده از یک دنباله در لاگ به عنوان یک زیرلیست
    # در لیست found_match_patterns نگهداری می شود
    found_match_patterns.append(temp_result)
    # حال محتویات زیرلیست خالی می شود تا الگو یا الگوهای یافته شده در دنباله
    # بعدی در لاگ را نگهداری نماید
    temp_result = []

# ---------------------------------------------
# نوشتن و ذخیره found_match_patterns_02 در فایل
file2 = open('found_match_patterns_02.txt', 'w')
file2.write(
    '(Trace_number, Start of pattern, End of pattern, Middle of pattern, Pattern, Pattern_length, Trace_length\n')
file2.write('---------------------------------------------------------------\n')
for item in found_match_patterns:
    file2.write(f'{item}\n')
file2.close()
# ---------------------------------------------
# نوشتن دنباله های دارای الگو در خروجی لاگ فایل ex_log02_no_condition.txt
# البته هنوز روی دنباله ها هیچ فیلتر اعمال نشده است
for item in range(len(found_match_patterns)):
    if found_match_patterns[item]:
        export_list_02.append(log[found_match_patterns[item][0][0]])
    else:
        export_list_02.append('')
for item in range(len(export_list_02)):
    file.write(export_list_02[item])
    file.write('\n')
file.close()
# ---------------------------------------------
# Classification
# گروه بندی بر اساس اولین کاراکتر و کاراکترهای یونیک بعدی
print('در حال گروه بندی و فیلتر کردن ...')
sub_groups_selected = {}
sub_groups_model = {}
strings = {}

for pattern_str, items in grouped_patterns.items():
    count = len(items)

    #  گروه‌بندی برای head_groupe_selected و head_groupe_model
    key_selected = (pattern_str[0], frozenset(pattern_str))
    key_model = frozenset(pattern_str)

    sub_groups_selected.setdefault(key_selected, []).append((pattern_str, count))
    sub_groups_model.setdefault(key_model, []).append((pattern_str, count))

    #  گروه‌بندی برای strings
    first_char = pattern_str[0]
    seen = set()
    remain_char = ''
    for ch in pattern_str[1:]:
        if ch not in seen:
            seen.add(ch)
            remain_char += ch

    key_str = (first_char, remain_char)
    strings.setdefault(key_str, []).extend(items)

head_group_selected = [max(items, key=lambda x: x[1]) for items in sub_groups_selected.values()]
head_group_model = [max(items, key=lambda x: x[1]) for items in sub_groups_model.values()]
groups = list(strings.values())  # همه گروه‌ها حداقل ۱ عضو دارند

# ---------------------------------------------------
# حذف الگوهایی که نویز محسوب می شوند از groups
# این بخش در تاریخ 14041204 اضافه شده است
# در واقع الگوهای یافته شده ای که بر اساس کاراکتر اول گروه بندی شده بودند
#  با استفاده threshold بر اساس اینکه فرکانسشان بیشتر از میانگین فرکانسها
# است مجدد فیلتر می شوند.
# ---------------------------------------------------
# ابتدا نزولی مرتب کردن لیست head_group_model
head_group_model = sorted(head_group_model, key=lambda x: x[1], reverse=True)
counts = np.array([c for _, c in head_group_model])
mean = np.mean(counts)

# استخراج الگوهای معنادار (غیر نویز)
meaningful_patterns = {p: c for p, c in head_group_model if c >= mean}
# meaningful_patterns = {p for p, c in head_group_model if c >= mean}
# استخراج الگوهای نویز
noise_patterns = {p: c for p, c in head_group_model if c < mean}
# noise_patterns      = {p for p, c in head_group_model if c <  mean}
# حذف گروه‌هایی که تمام عناصرشان نویز هستند
groups_filtered = [
    group for group in groups
    if any(item[4] in meaningful_patterns for item in group)
]
for i, group in enumerate(groups_filtered):
    patterns_in_group = set(item[4] for item in group)

groups = groups_filtered
# ---------------------------------------------------
# ذخیره لیست های head_group_selected و head_group_model و meaningful_patterns در فایل
with open("head_group.txt", "w" , encoding="utf-8") as f:
    f.write(f'-------- {dic_name} --------\n')
    f.write(f'ساختارهای یافته شده:' + '\n')

    f.write("head_group_selected = " + str(head_group_selected) + "\n")
    f.write("head_group_selected_length = " + str(len(head_group_selected)) + "\n")

    f.write('حذف ساختارهای با مسیرهای یکسان و ' + '\n')
    f.write('ساختارهایی که تکرارشان از میانگین کمتر است :' + '\n')
    f.write("head_group_model = " + str(head_group_model) + "\n")
    f.write("head_group_model_length = " + str(len(head_group_model)) + "\n")

    f.write("mean count patterns = " + str(mean) + "\n")

    f.write("noise_patterns = " + str(noise_patterns) + "\n")
    f.write("meaningful_patterns_length = " + str(len(meaningful_patterns)) + "\n")
    f.write("meaningful_patterns = " + str(meaningful_patterns) + "\n")

# ---------------------------------------------------
# می خواهم یک کپی از فایل head_group.txt نیز در پوشه idea.result_02 باشد
# زیرا در کد بعدی از آن استفاده می شود

# دایرکتوری جاری که فایل head_group.txt در آن است
# current_dir = os.path.dirname(os.path.abspath(__file__))
current_dir = os.getcwd()
# یک سطح بالاتر
dest_dir = os.path.dirname(current_dir)

# کپی فایل
shutil.copy2(os.path.join(current_dir, 'head_group.txt'), dest_dir)

# ---------------------------------------------------

'''
برای خواند فایل فوق از کد زیر استفاده می کنیم تا دوباره همان
دو لیست را داشته باشیم
import ast
with open("head_groupe.txt", "r") as f:
    lines = f.readlines()

head_groupe_selected = ast.literal_eval(lines[0].strip())
head_groupe_model = ast.literal_eval(lines[1].strip())
'''
# ---------------------------------------------------

# ذخیره گروه بندی، لیست groups در فایل
file2 = open('groups_02.txt', 'w')
file2.write(
    '(Trace_number, Start of pattern, End of pattern, Middle of pattern, Pattern, Pattern_length, Trace_length\n')
file2.write(50 * '\n')

for i in groups:
    file2.write(
        f'Group ({groups.index(i) + 1}): number of pattern in group {len(i)} --------------------------------------------------\n\n')

    for j in i:
        file2.write(str(j))
        file2.write('\n')
file2.close()
# ---------------------------------------------------
groups_temp = []
statistical_groups = []
mean_pattern_groups_temp = []
mean_pattern_groups = []
len_groups_trace = []
rate_len_trace_to_pattern_group = []
rate_len_trace_to_pattern_group_temp = []
index_trace = []
# mid_and_index_group = []
cal_02_outcome = []
cal_02_export_log = []

'''
بعد از اینکه گروه بندی انجام شد حال باید محاسبات واریانس یا انحراف معیار و میانگین
'BCB', 'BCBCB', 'BCBCBCB', 'BCBCBCBCBCB', 'BCBCBCBCB'برای هر گروه انجام شود مثلا برای گروه
که از عبارات باقاعده "(.)(?!\1)(.)(\1\2)*\1" برای کشف حلقه دوتایی عمودی بدست آمده است
ابتدا از grouped_patterns  با توجه به عناصر گروه مثلا BCB مقادیر ابتدا و انتهای
 عناصری از grouped_patterns که برابر BCB است میانگین گیری می شود سپس عنصر بعدی
 گروه یعنی BCBCB از grouped_patterns یافته شده و میانگیری می شود
 در نهایت انحراف معیار این میانگین ها بدست می آید و عناصری که در بازه ی دوبرابر 
 انجراف معیار از میانگین است (بازه 95درصدی داده می شود) نگهداری شده
 بقیه حذف می شوند.  
'''
# ---------------------------------------------------
# Statistical Calculations
# ---------------------------------------------------
print('در حال انجام محاسبات آماری ...')
index_temp = []
for num in range(len(groups)):
    for num2 in range(len(groups[num])):
        mean_pattern_groups_temp.append(groups[num][num2][3])
        rate_len_trace_to_pattern_group_temp.append(groups[num][num2][6] / (groups[num][num2][5]))
        index_temp.append(groups[num][num2][0])
        min_mid_in_group = min(mean_pattern_groups_temp)
        max_mid_in_group = max(mean_pattern_groups_temp)
    # -----------------------------------
    # محاسبه واریانس و انحراف معیار و شرط برای ایده دوم - شروع
    var = np.var(mean_pattern_groups_temp)
    std = np.std(mean_pattern_groups_temp)
    mid = np.mean(mean_pattern_groups_temp)
    if groups[num][0] not in statistical_groups:
        statistical_groups.append((groups[num][0][0], groups[num][0][4], mid, std, var))

    groups_temp = []
    index_trace.append(index_temp)
    index_temp = []
    mean_pattern_groups.append(mean_pattern_groups_temp)
    rate_len_trace_to_pattern_group.append(rate_len_trace_to_pattern_group_temp)
    mean_pattern_groups_temp = []

# ---------------------------------------------------
# Statistical Filtering
# ---------------------------------------------------
ok_result = []
nok_result = []
in_bound = []
index_in_bound = []
out_bound = []
index_out_bound = []
# فیلتر کردن عناصری که در بازه ی دوبرابری انجراف معیار از میانگین نیستند
# colors = ['green', 'blue', 'purple', 'teal', 'orange', 'maroon', 'coral', 'fuchsia', 'Golden', 'Cyan',
#           'Olive', 'Hot pink', 'Crimson', 'Aquamarine']
index_not_in_bound = []
export_list_02 = [''] * (len(log))
consumed_index = []
# os.mkdir('plot02')
# os.chdir('plot02')
os.mkdir('Graph02')
os.chdir('Graph02')
f = open('ex_log_02_statistical.txt', 'w')
f.write('*** The Statistical Export of Filter 2 ***\n')
f.write(f'Log length (Number of traces in Log) = {len(log)}\n')
f.write('----------------------------------------------------------\n')
for itter in tqdm(range(len(mean_pattern_groups)),
                  desc='Calculating Statistical Information of Groupes and Drwing Graphs', unit=' Groups'):
    # رسم نمودار همه ی دنباله های لاگ فایل اصلی
    # for i in range(len(log)):
    #     plt.scatter(len(log[i]), i, c='lightgreen')
    mid_group = statistical_groups[itter][2]
    std_group = statistical_groups[itter][3]
    var_group = statistical_groups[itter][4]
    # for itter1 in tqdm(range(len(mean_pattern_groups[itter])), desc=f'{itter+1}th group of {len(mean_pattern_groups)}',
    #                    unit=' Element of Groups',colour='BLUE'):
    for itter1 in range(len(mean_pattern_groups[itter])):
        # محاسبات مربوط به ایده دوم
        lbound = mid_group - (2 * std_group)
        rbound = mid_group + (2 * std_group)
        if (mean_pattern_groups[itter][itter1] >= lbound) and (mean_pattern_groups[itter][itter1] <= rbound):
            in_bound.append(mean_pattern_groups[itter][itter1])
            index_in_bound.append(index_trace[itter][itter1])
            if index_trace[itter][itter1] not in consumed_index:
                export_list_02.pop(index_trace[itter][itter1])
                export_list_02.insert(index_trace[itter][itter1], log[index_trace[itter][itter1]])
                consumed_index.append(index_trace[itter][itter1])
            if found_match_patterns[index_trace[itter][itter1]] not in ok_result:
                ok_result.append(found_match_patterns[index_trace[itter][itter1]])
            plt.scatter(in_bound, index_in_bound, c='blue')
            # plt.scatter(mean_pattern_groups[itter], index_trace[itter], c=colors[itter1])
            # plt.annotate(f'({index_trace[itter]}, {mean_pattern_groups[itter]})', (mean_pattern_groups[itter], index_trace[itter]), textcoords="offset points", xytext=(0, 10), ha='center')

        else:
            # if (found_match_patterns[index_trace[itter][itter1]] not in nok_result) and (found_match_patterns
            # if found_match_patterns[index_trace[itter][itter1]] not in (nok_result and ok_result):
            if found_match_patterns[index_trace[itter][itter1]] not in nok_result:
                nok_result.append(found_match_patterns[index_trace[itter][itter1]])
                out_bound.append(mean_pattern_groups[itter][itter1])
                index_out_bound.append(index_trace[itter][itter1])
            plt.scatter(out_bound, index_out_bound, c='red')
            # plt.annotate(f'({index_trace[itter]}, {mean_pattern_groups[itter]})', (mean_pattern_groups[itter], index_trace[itter]), textcoords="offset points", xytext=(0, 10), ha='center')

    index_not_in_bound.append(index_out_bound)
    plt.axvline(mid_group + (2 * std_group))
    plt.axvline(mid_group - (2 * std_group))
    plt.axvline(mid_group)
    # --------------------------
    Y=itter1 #مختصات محل نوشتن مشخصات روی نمودار متناسب با محور Yها
    plt.title(str(groups[itter][0]) + ' ' + str(itter + 1) + 'th Groups , Len' + str(itter1 + 1))
    # plt.text((mid_group + (2 * std_group)), int(Y*0.2), f'mean = {mid_group}')
    # plt.text((mid_group + (2 * std_group)), int(Y*0.4), f'var = {var_group}')
    # plt.text((mid_group + (2 * std_group)), int(Y*0.6), f'std = {std_group}')
    # plt.text((mid_group + (2 * std_group)), int(Y*0.8), f'Left border = {mid_group - (2 * std_group)}')
    # plt.text((mid_group + (2 * std_group)), int(Y), f'Right border = {mid_group + (2 * std_group)}')
    plt.savefig(f'plot_G{itter + 1}_02.png')
    plt.close()
    # ذخیره آمار هر گروه در فایل خروجی
    f.write(f'Statistical of {itter + 1}th Groups ({statistical_groups[itter][1]}):\n')
    f.write(f'G{itter + 1} Length (Number of Patterns in this group) = {itter1 + 1}\n')
    f.write(f'mean = {mid_group}\n')
    f.write(f'std = {std_group}\n')
    f.write(f'var = {var_group}\n')
    f.write(f'Left Border = {mid_group - (2 * std_group)}\n')
    f.write(f'Right Border = {mid_group + (2 * std_group)}\n')
    f.write(f'Indexes that can pass conditions: {len(index_in_bound)}\n')
    f.write(f'Indexes that cannot pass conditions: {len(index_out_bound)}\n{index_out_bound}\n')
    f.write('----------------------------------------------------------\n')
    in_bound = []
    index_in_bound = []
    out_bound = []
    index_out_bound = []
t4 = time.time()
print(f'process duration of time : {t4 - t1}')
pass_traces = []
for i in consumed_index:
    pass_traces.append(i)
# pass_traces.sort()
# print(f'**** current dir is : {os.getcwd()}')
print(f'{Fore.GREEN}Traces pass filter 2 {len(pass_traces)} Traces :{Fore.RESET}')
# os.chdir(r'G:\Python_Pycharm_Projects\14030213_simulation\Idea_result_02')
os.chdir("../..")
# ذخیره آمار خروجی فیلتر 2 در فایل
f.write(f'The Log Traces pass filter 2 is {len(pass_traces)} Traces :\n')
f.write(f'Total Indexes cannot pass condition:\n{index_not_in_bound}\n ')
pass_traces.sort()
for trace in pass_traces:
    set_temp = set(log[trace])  # برای شمارش تعداد فعالیت های یک دنباله
    print(
        f'{Fore.CYAN} {trace}th Trace (len={len(log[trace])}) (Number of Activities = {len(set_temp)}):{Fore.RESET} {log[trace]}')
    f.write(f'{trace}th Trace (len={len(log[trace])}) (Number of Activities = {len(set_temp)}): {log[trace]}\n')
    set_temp = {}
f.close()

os.chdir('..')


# os.chdir(r'E:\IT\PHD\Semulation\Evaluation')
# f = open('ex_log_02_condition.txt', 'w')
# for line in export_list_02:
#     f.write(line)
#     f.write('\n')
# f.close()
# در زیر می خواهیم دنباله هایی که در ایده دوم حذف شده اند در گراف
# با رنگ قرمز نشان داده شده اند را از لاگ فایل حذف کنیم اما اگر
# برای اینکار از pop() استفاده کنیم هر بار که یک عنصر از لیست log
# را حذف کنیم عنصر بعدی جایگزین می شود لذا برای حذف عنصرهای بعدی
# اندیس ها مشکل دار می شود لذا به جای آن دنباله ها رشته خالی '' قرار
# می دهیم و آنرا در new_log_modified.txt برای ارزیابی مجدد
# ذخیره می کنیم
f = open('new_log_modified.txt', 'w')
# باتوجه به ساختار لیست index_not_in_bound که هر عنصر یک لیست است
# لذا در زیر از حلقه تو در تو استفاده شده است
print('در حال اصلاح و ایجاد لاگ فایل و حذف دنباله های نویزی ...')
print('در حال ذخیره لاگ فایل در new_log_modified.txt ...')
for i in index_not_in_bound:
    for j in i:
        log[j] = ''

for trace in log:
    # if trace: اگر این خط باشد دنباله هایی که حذف شدند اندیسشان در لاگ حذف می شود
    f.write(trace)
    f.write('\n')
f.close()

# -------------------------------------------------
# بیپ برای پایان کار
import winsound
frequency = 2000  # فرکانس صدا
duration = 1000   # مدت زمان صدا به میلی‌ثانیه (1 ثانیه)
winsound.Beep(frequency, duration)

