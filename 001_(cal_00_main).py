import time
import pandas
import pm4py
from colorama import *
import matplotlib
import os
import shutil
from tqdm import tqdm  # progressbar

# -------------------------------------------------
matplotlib.use('TkAgg')
os.environ["PATH"] += os.pathsep + 'G:/Python_Pycharm_Projects/Graphviz/bin'
# pandas.options.display.max_rows = 10000000000
# pandas.options.display.max_columns = 1000000
# -------------------------------------------------
# log_path=r'E:\IT\PHD\PHD Thesis\LOG FILES\BPI Challenge 2012_1_all\BPI_Challenge_2012.xes'
# log_path=r'E:\IT\PHD\PHD Thesis\LOG FILES\BPI Challenge 2013, closed problems_1_all\BPI_Challenge_2013_closed_problems.xes'
# log_path=r'E:\IT\PHD\PHD Thesis\LOG FILES\BPI Challenge 2013, incidents_1_all\BPI_Challenge_2013_incidents.xes'
# -------------------------------------------------
# log_path=r'E:\IT\PHD\PHD Thesis\LOG FILES\BPI Challenge 2013, open problems_1_all\BPI_Challenge_2013_open_problems.xes'
# -------------------------------------------------
# log_path=r'E:\IT\PHD\PHD Thesis\LOG FILES\BPI Challenge 2020_ Domestic Declarations_1_all\PBI_DomesticDeclarations.xes'
# log_path=r'E:\IT\PHD\PHD Thesis\LOG FILES\BPI Challenge 2020_ International Declarations_1_all\InternationalDeclarations.xes'
# log_path=r'E:\IT\PHD\PHD Thesis\LOG FILES\BPI Challenge 2020_ Prepaid Travel Costs_1_all\PrepaidTravelCost.xes'
# log_path=r'E:\IT\PHD\PHD Thesis\LOG FILES\BPI Challenge 2020_ Request For Payment_1_all\RequestForPayment.xes'
# log_path=r'E:\IT\PHD\PHD Thesis\LOG FILES\BPI Challenge 2020_ Travel Permit Data_1_all\PermitLog.xes'
# log_path=r'E:\IT\PHD\PHD Thesis\LOG FILES\Hospital Billing - Event Log_1_all\Hospital Billing - Event Log.xes'
# log_path=r'E:\IT\PHD\PHD Thesis\LOG FILES\Road Traffic Fine Management Process_1_all\Road_Traffic_Fine_Management_Process.xes'
# log_path=r'E:\IT\PHD\PHD Thesis\LOG FILES\Sepsis Cases - Event Log_1_all\Sepsis Cases - Event Log.xes'

log_path='Sepsis Cases - Event Log.xes'
# -------------------------------------------------
log=pm4py.read_xes(log_path)
file_name = os.path.basename(log_path)
t1=time.time()
# -------------------------------------------------
# log2=pm4py.convert_to_dataframe(log)
# print(log2)
print(f'{Fore.BLUE}Start activity:{Fore.RESET}{pm4py.get_start_activities(log)}')
print(f'{Fore.BLUE}Length of start activity:{Fore.RESET}{len(pm4py.get_start_activities(log))}')
print(f'{Fore.BLUE}End activity:{Fore.RESET}{pm4py.get_end_activities(log)}')
print(f'{Fore.BLUE}Length of end activity:{Fore.RESET}{len(pm4py.get_end_activities(log))}')

if os.path.exists(r'pattern_name.txt'):
    os.remove(r'pattern_name.txt')

if os.path.exists('Evaluation'):
    shutil.rmtree('Evaluation')
# ---------------------------------------
# برای اینکه همه فایل های خروجی این کد در فولد Evaluation قرار بگیرند
# ابتدا فولدر Evaluation را ساخته سپس محل را به آن تغییر می دهیم
# اگر هم این دایرکتوری از قبل وجود داشته باشد آنرا ابتدا توسط if بالا حذف می کنیم
os.mkdir('Evaluation')
os.chdir('Evaluation')
# ---------------------------------------
print('در حال کشف مدل توسط الگوریتم و ذخیره سازی...')
# -------------------------------------------------
# کشف مدل پتری توسط الگوریتم آلفا
#petri, in_mark, en_mark=pm4py.discover_petri_net_alpha(log)
#pm4py.view_petri_net(petri, in_mark, en_mark)
# -------------------------------------------------

# کشف مدل پتری توسط الگوریتم Alpha++
#petri, in_mark, en_mark = pm4py.discover_petri_net_alpha_plus(log)
#pm4py.view_petri_net(petri, in_mark, en_mark)
# -------------------------------------------------

# کشف مدل پتری توسط الگوریتم استنتاجی(قیاسی)
petri, in_mark, en_mark = pm4py.discover_petri_net_inductive(log)
# ذخیره مدل در فایل
pm4py.save_vis_petri_net(petri, in_mark, en_mark, str(file_name)+'_Original_inductive.png')
# ذخیره مدل با فورمت PNML
pm4py.write_pnml(petri, in_mark, en_mark, str(file_name)+'_Original_inductive.pnml')
# -------------------------------------------------

#کشف مدل پتری توسط الگوریتم ابتکاری
# petri, in_mark, en_mark=pm4py.discover_petri_net_heuristics(log,0.5,0.65,0.5)
# ذخیره مدل در فایل
# pm4py.save_vis_petri_net(petri, in_mark, en_mark, str(file_name)+'_Original_heuristics.png')
# ذخیره مدل با فورمت PNML
# pm4py.write_pnml(petri, in_mark, en_mark, str(file_name)+'_Original_heuristics.pnml')
# -------------------------------------------------

# کشف مدل پتری توسط الگوریتم ILP miner
from pm4py.algo.discovery.ilp import algorithm as ilp_miner
# petri, in_mark, en_mark = ilp_miner.apply(log)
# ذخیره مدل در فایل
# pm4py.save_vis_petri_net(petri, in_mark, en_mark, str(file_name)+'_Original_ILP.png')
# ذخیره مدل با فورمت PNML
# pm4py.write_pnml(petri, in_mark, en_mark, str(file_name)+'_Original_ILP.pnml')
# -------------------------------------------------

# نمایش مدل کشف شده
# pm4py.view_petri_net(petri, in_mark, en_mark)

print('مدل کشف و با فورمت های png و pnml و ذخیره شد. ')
# -------------------------------------------------
# ارزیابی مدل اصلی
# -------------------------------------------------
print('در حال محاسبه Fitness ...')
fitness = pm4py.fitness_token_based_replay(log, petri,in_mark,en_mark)
print('در حال محاسبه Precision ...')
precision = pm4py.precision_token_based_replay(log, petri,in_mark,en_mark)
print('در حال محاسبه Generalization ...')
generalization = pm4py.algo.evaluation.generalization.algorithm.apply(log, petri,in_mark,en_mark)
print('در حال محاسبه Simplicity ...')
simplicity = pm4py.algo.evaluation.simplicity.algorithm.apply(petri)
print('-------- Evaluation Original model --------')
print(f"Fitness:        {fitness['average_trace_fitness']}\n"
      f"Precision:      {precision}\n"
      f"Generalization: {generalization}\n"
      f"Simplicity:     {simplicity}\n")
# -------------------------------------------------
# نوشتن ارزیابی مدل اصلی در
# -------------------------------------------------
f = open('Original_Model_Evaluation.txt', 'w')
f.write(str(log_path))
f.write('\n')
f.write('------- Original_Model_Evaluation -------')
f.write('\n')
f.write('fitness = ')
f.write(str(fitness))
f.write('\n')
f.write('fitness = ')
f.write(str(fitness['average_trace_fitness']))
f.write('\n')
f.write('precision = ')
f.write(str(precision))
f.write('\n')
f.write('generalization = ')
f.write(str(generalization))
f.write('\n')
f.write('simplicity = ')
f.write(str(simplicity))
f.write('\n')
f.close()


'''
# تبدیل شبکه پتری کشف شده به فایل PNML برای بدست آوردن مکان ها و گذرها و کمان ها
from pm4py.objects.petri_net.exporter import exporter as pnml_exporter
PNML_file_path = r'E:\IT\PHD\PHD Thesis\LOG FILES\Evaluation\log.pnml'
pnml_exporter.apply(petri, in_mark, PNML_file_path, final_marking=en_mark)

'''
# -------------------------------------------------
log = pm4py.convert_to_dataframe(log)
# print(log)
# stop=input('to continue press any key...')
#  تغییر نام ستون های لاگ فایل اصلی به مقادیر استاندارد
log=log.rename(columns={'case:concept:name': 'case_id','concept:name':'activity','time:timestamp':'timestamp'})
# در کار روی لاگ فایل به آدرس زیر
# E:\IT\PHD\PHD Thesis\LOG FILES\Process Discovery Contest 2023_1_all\Base Logs\pdc2023_000000.xes
# ستون timestamp موجود نیست لذا خطا رخ می دهد به همین منظور این ستون را
# حذف می کنیم
log=log[['case_id','activity','timestamp']]
# print(log[['case_id','activity','timestamp']])
# log=log[['case_id','activity']]

t2=time.time()
# phase1
print(f'{Fore.BLUE}Duration of phase1 is: {Fore.RESET}{(t2-t1)/60} minute(s)')

# # -------------------------------------------------
# print(f'number of events : {len(log)}')
# print(f'number of Traces : {len(log.case_id.unique())}')
# # -------------------------------------------------
# چاپ دنباله ای که case_id آن برابر یک است
# print(log.loc[log['case_id'] == 1])
# چاپ activity هایی که case_id  دنباله آن برابر یک است
# print(log.loc[log['case_id'] == 1]['activity'])
# -------------------------------------------------
# در زیر تمامی activityهای یونیک Log را در log_activities که از نوع آرایه از نامپای است
# ذخیره کرده ایم

log_activities = log.activity.unique()
# print(f'log_activities =\n{log_activities}')
# می خواهیم نام فعالیتها را در لاگ اصلی تغییر دهیم لذا با استفاده از فعالیتهایی
# که در log_activities است و در واقع همان فعالیت های لاگ است اما غیر تکراری
#  استفاده می کنیم و با مقایسه ی فعالیتهای موجود در لاگ اصلی آنها با حروف الفبا
# موجود در رشته alphabet تغییر می دهیم
# البته باید توجه داشته باشیم که اگر تعداد فعالیتها از تعداد کاراکترهای الفبا بیشتر باشد
# به نوعی دیگر نامگذاری را انجام دهیم
activity_to_alphabet=[]

# برچسب حروف الفبا
'''
alphabet=['A1','B1','C1','D1','E1','F1','G1','H1','I1','J1','K1','L1','M1','N1'
    ,'O1','P1','Q1','R1','S1','T1','U1','X1','Y1','W1','V1','Z1','A2','B2','C2','D2'
    ,'E2','F2','G2','H2','I2','J2','K2','L2','M2','N2','O2','P2','Q2','R2','S2','T2'
    ,'U2','X2','Y2','W2','V2','Z2','A3','B3','C3','D3','E3','F3','G3','H3','I3','J3'
    ,'K3','L3','M3','N3','O3','P3','Q3','R3','S3','T3','U3','X3','Y3','W3','V3','Z3'
    ,'A4','B4','C4','D4','E4','F4','G4','H4','I4','J4','K4','L4','M4','N4','O4','P4'
    ,'Q4','R4','S4','T4','U4','X4','Y4','W4','V4','Z4']
'''

alphabet = 'ABCDEFGHIJKLMNOPQRSTUXYWVZabcdefghijklmnopqrstuxywvz'
for i in tqdm(range(len(log.activity.unique())),desc='Changing correspond activity name with alphabet'):
    log.loc[log['activity'] == log_activities[i], 'activity'] = alphabet[i]
    activity_to_alphabet.append([log_activities[i],alphabet[i]])
# حالا با اجرای حلقه ی فوق بجای نام فعالیتها، حروف الفبا داریم
# در فایل corresponding_activities.txt نام فعالیت های اصلی و نیز حرف
# الفبای متناظر با آن را ذخیره می کنیم تا در صورت تجزیه و تحلیل
# از آن استفاده نماییم
f=open('corresponding_activities.txt','w')
for i in activity_to_alphabet:
    f.write(f'{i[1]} <--> {i[0]}')
    f.write('\n')
f.close()
# print(type(log_activities))
# ----------------------------------------
# در دستور زیر نام فعالیتها و حروف متناظر با آنها چاپ می شود
# print(f'{Fore.BLUE}One-to-one correspondence between names of '
#       f'previous activities and new activities :\n{Fore.RESET} {activity_to_alphabet}')
# ---------------------------------------

# log2=pm4py.convert_to_event_stream(log)
# print(log2)

t3=time.time()
# phase2
print(f'{Fore.BLUE}Duration of phase2 is: {Fore.RESET}{(t3-t1)/60} minute(s)')
# -----------------------------------------------------
# محاسبه طول هر دنباله در لاگ
# **** حواسمان باشد چون مقادیر دیتافریم text است لذا برای یافتن دنباله هایی که
# در آن case_id=1 است باید عدد 1 را در تساوی بودن، رشته در نظر بگیریم یعنی '1'
# یا str(1)
# چون case_id از 1 شروع می شود پس شمارنده حلقه را از 1 تا طول تعداد case_idهای
# یکه بعلاوه 1 در نظر می گیریم
'''
length_of_enach_trace = []
i=0
for num in range(1, len(log.case_id.unique()) + 1):
    length_of_enach_trace.append(len(log.loc[log['case_id'] == str(num)]))
    print(f'length_of_trace[{i}] = {length_of_enach_trace[i]}')
    i+=1
# print(f'The length of each Trace or the number of each Events is:\n{length_of_enach_trace}')
# چاپ دنباله ای که case_id آن برابر 1 است
# print(log.loc[log['case_id'] == str(1)])
# چاپ طول کل دنباله های لاگ فایل

print(f'Tne length of Log or the number of Traces is:\n{len(log.case_id.unique())} Traces')
t4=time.time()
# phase3
print(f'Duration of phase3 is: {(t4-t1)/60} minute(s)')

'''

# -----------------------------------------------------
# براساس مقادیر case_idهای یکسان دنباله ها را در فایل new_log.txt می نویسیم
# از این به بعد از این فایل در دیگر ماژول ها به عنوان لاگ استفاده می کنیم
# print(f'log = \n{log}')
t4=time.time()
print('در حال نوشتن لاگ فایل جدید ...')
txt = ''
f = open('new_log.txt', 'w')
for m in tqdm(log.case_id.unique(),desc='Writing log in new_log.txt file',unit=' Trace'):
    txt = ''.join(log.loc[log['case_id'] == m]['activity'])
    f.write(txt)
    f.write('\n')
print(f'{Fore.RED}log file saved in new_log.txt.{Fore.RESET}')

t5=time.time()
# phase4
print(f'{Fore.BLUE}Duration of phase4 is: {Fore.RESET}{(t5-t1)/60} minute(s)')

# فایلی با نام activities.txt تولید می کند که تمامی فعالیتهای لاگ در آن وجود دارد
#  از این فایل برای محاسبه فعالیت های کلیدی درkey_task.py استفاده می کنیم
ac=str(log.activity.unique())

# خط زیر به این دلیل است که کاراکتر 'n\' نیز در ac ذخیره می شود و این باعث
# اشکال می شود لذا خط جدید را حذف می کنیم یا با هیچی تعویض می کنیم
ac=ac.replace('\n','')
# print(ac)
f1=open('activities.txt','w')
f1.write(ac)
print(f'{Fore.RED}Unique activities saved in activities.txt file.{Fore.RESET}')
f1=open('activities.txt','r')
print(f'{Fore.BLUE}activity is : {Fore.RESET}{f1.read()}')
# ---------------------------------
# چاپ نام تمامی activityهای موجود در لاگ
# print(log.activity.unique())
# print(log.case_id.unique())
# ---------------------------------
t6=time.time()
# phase5
print(f'{Fore.BLUE}Duration of phase5 is:{Fore.RESET} {(t6-t1)/60} minute(s)')
# متد زیر بدون آرگومان است و فایل متنی که توسط load_log با نام new_log.txt ساخته می شود
# را خوانده و متد داختلی cal آن عبارت منظم را با آن مطابقت داده
#  و الگوهای مطابقت پیدا کرده را در لیستی با نام x ذخیره می کند و محاسبات روی این الگوها
#  صورت می گیرد
# calculat_log.cal()

# print(f'The TXT log file is:\n{f.read()}')

'''
# ------------------------------------------
# regex=r"F(\w)*F"
# در متد زیر آرگومان ورودی فایل لاگ است که به صورت txt است
# f=open('new_log.txt',"r")
# import key_task
# key_task.key_task(f)
# t7=time.time()
# # phase6
# print(f'Duration of phase6 is: {(t7-t1)/60} minute(s)')
# -----------------------------------------
# f=open('new_log.txt',"r")
# import cal_01()
# cal_01.cal01(f)
# -----------------------------------------
# f=open('new_log.txt',"r")
# import cal_04
# cal_04.cal_04(f)
'''
# -------------------------------------------------
# بیپ برای پایان کار
import winsound
frequency = 2000  # فرکانس صدا
duration = 1000   # مدت زمان صدا به میلی‌ثانیه (1 ثانیه)
winsound.Beep(frequency, duration)