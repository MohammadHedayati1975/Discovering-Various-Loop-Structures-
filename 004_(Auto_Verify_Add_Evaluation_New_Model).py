import shutil
import pm4py
import matplotlib
import os
import ast

# توضیحات در باره این کد
'''
این کد به صورت اتوماتیک بررسی می کند آیا ساختاری که یافته شده است
در مدل دارای مسیری است یا خیر؟ اگر ساختار دارای مسیر نبود آن را به
مدل می افزاید. فرض کنیم ABA بعنوان ساختار  حلقه ی دو وظیفه ای 
عمودی یافته شده و مسیری که از A به B و از B به A باید موجود باشد 
نیست در این صورت از مکان خروجی A که در مدل وجود دارد با اضافه کردن
یک کمان جدید به B و ایجاد یک کمان جدید دیگر که باید از B خارج شده
و به یک مکان جدید وارد شود و یک کمان دیگر جدید که باید از این مکان
جدید خارج شده و به A وارد شود تا مسیر این ساختار را به مدل اولیه 
بیفزاید ایجاد شود. در روش دستی که خودم اضافه می کنم باید دومکان جدید
و چهار کمان جدید به مدل اضافه کنید. اما در این کد یک مکان جدید و 
سه کمان جدید، چون از مکان و کمان خروجی از A که در مدل وجود دارد استفاده
می کند. توجیه آن نیز به این صورت است که اگر یک کمان خروجی جدید و 
یک مکان جدید برای خروجی A بیفزاییم توکن از این مسیر عبور نمی کند و لذا
باید از کمان خروجی و مکانی که از A خارج شده و در مدل اصلی موجود
است استفاده کنیم.
'''
matplotlib.use('TkAgg')
os.environ["PATH"] += os.pathsep + 'G:/Python_Pycharm_Projects/Graphviz/bin'
from collections import deque
from graphviz import Digraph
from pm4py.objects.petri_net.obj import PetriNet, Marking
from pm4py.objects.petri_net.utils import petri_utils as pn_util

# -------------------------------------------------

# آدرس لاگ فایلی که دنباله های نویز در آن حذف شده اند و اصلاح شده است و
# به xes نیز تبدیل شده است را بجای لاگ اصلی استفاده می کنیم
# LOG_FILE = r'E:\IT\PHD\Semulation\Evaluation\xes_modified_log.xes'
LOG_FILE = os.getcwd()+r'\xes_modified_log.xes'
os.chdir('Evaluation')
# ACTIVITIES_FILE = r'E:\IT\PHD\Semulation\Evaluation\corresponding_activities.txt'
ACTIVITIES_FILE = os.getcwd() +r'\corresponding_activities.txt'

# -----------------------------------------
# در زیر برای اینکه مقدار HEAD_GROUP_FILE به طور خودکار
# انتخاب شود از فایل pattern_name.txt استفاده می شود و آخرین خط
# آن در یافت می گردد و بر اساس آن مقدار تنظیم می شود
f = open(r'pattern_name.txt', 'r')
pattern_name = []
[pattern_name.append(line.strip('\n')) for line in f]
f.close()
pattern = pattern_name.pop() # آخرین عنصر که خط آخر است را برمیگرداند
if pattern == 'simple_loop':
    HEAD_GROUP_FILE = r'Idea_result_02\simple_loop\head_group.txt'
elif pattern=='2_task_vertical':
    HEAD_GROUP_FILE = r'Idea_result_02\2_task_vertical\head_group.txt'
elif pattern=='2_task_horizontal':
    HEAD_GROUP_FILE = r'Idea_result_02\2_task_horizontal\head_group.txt'
elif pattern=='3_task_loop':
    HEAD_GROUP_FILE = r'Idea_result_02\3_task_loop\head_group.txt'
elif pattern=='3_task_vertical':
    HEAD_GROUP_FILE = r'Idea_result_02\3_task_vertical\head_group.txt'
os.chdir('..')
# خط زیر مسیر را seperate می کند
path_parts = HEAD_GROUP_FILE.split(os.sep)
os.chdir('Evaluation')
if 'simple_loop' in path_parts:
    target_path=os.getcwd()+r'\Idea_result_02\simple_loop'
    shutil.copy2(LOG_FILE, target_path)
    os.chdir(r'Idea_result_02\simple_loop')
elif '2_task_horizontal' in path_parts:
    target_path = os.getcwd()+r'\Idea_result_02\2_task_horizontal'
    shutil.copy2(LOG_FILE, target_path)
    os.chdir(r'Idea_result_02\2_task_horizontal')
elif '2_task_vertical' in path_parts:
    target_path = os.getcwd() + r'\Idea_result_02\2_task_vertical'
    shutil.copy2(LOG_FILE, target_path)
    os.chdir(r'Idea_result_02\2_task_vertical')
elif '3_task_loop' in path_parts:
    target_path = os.getcwd() + r'\Idea_result_02\3_task_loop'
    shutil.copy2(LOG_FILE, target_path)
    os.chdir(r'Idea_result_02\3_task_loop')
elif '3_task_vertical' in path_parts:
    target_path = os.getcwd() + r'\Idea_result_02\3_task_vertical'
    shutil.copy2(LOG_FILE, target_path)
    os.chdir(r'Idea_result_02\3_task_vertical')

# -------------------------------------------------
# خواندن نگاشت حروف به نام فعالیت
# -------------------------------------------------
letter_to_activity = {}
with open(ACTIVITIES_FILE, "r", encoding="utf-8") as f0:
    for line in f0:
        line = line.strip()
        if "<-->" in line:
            parts = line.split("<-->")
            letter_to_activity[parts[0].strip()] = parts[1].strip()
f=open('Final_Report.txt','w', encoding="utf-8")
print("نگاشت حروف به فعالیت ها:")
f.write("نگاشت حروف به فعالیت ها:\n")
for k, v in letter_to_activity.items():
    print(f"  {k} -> {v}")
    f.write(f"{k} -> {v}\n")
f.write('-------------------------------------------------\n')
os.chdir('..\..')
x=os.getcwd()
# -------------------------------------------------
# خواندن meaningful_patterns از آخرین خط head_group.txt
# -------------------------------------------------
with open(HEAD_GROUP_FILE, "r", encoding="utf-8") as f2:
    lines = f2.readlines()

last_line = lines[-1].strip()
prefix = "meaningful_patterns ="
if not last_line.startswith(prefix):
    raise ValueError("خط آخر فایل head_group.txt شامل meaningful_patterns نیست.")

meaningful_patterns = ast.literal_eval(last_line[len(prefix):].strip())

print("\nالگوهای معنادار:")
f.write("الگوهای معنادار\n")
for pattern, count in meaningful_patterns.items():
    print(f"  {pattern} : {count}")
    f.write(f"  {pattern} : {count}\n")
f.write('-------------------------------------------------\n')
# -------------------------------------------------
# تبدیل الگوهای حرفی به نام واقعی فعالیت ها
# -------------------------------------------------
patterns_with_names = {}
for pattern, count in meaningful_patterns.items():
    patterns_with_names[pattern] = {
        "count": count,
        "sequence": [letter_to_activity[ch] for ch in pattern]
    }

print("\nالگوها با نام واقعی:")
f.write('الگوها با نام واقعی\n')
for pattern, info in patterns_with_names.items():
    print(f"  {pattern} ({info['count']}): {info['sequence']}")
    f.write(f"  {pattern} ({info['count']}): {info['sequence']}\n")


# -------------------------------------------------
# بارگذاری لاگ و مدل پتری از فایل PNML
# -------------------------------------------------
print("\nدر حال بارگذاری لاگ جدید و اصلاح شده و مدل...")
log = pm4py.read_xes(LOG_FILE)
# x=os.getcwd()
# # کد زیر برای اینکه به فولدر Evaluation تغییر دایرکتوری دهیم
# os.chdir(r'..\..')

PNML_file = [f for f in os.listdir('.') if f.endswith('.pnml')][0]
from pm4py.objects.petri_net.importer import importer

net, initial_marking, final_marking = importer.apply(str(PNML_file))
print(f"مدل '{PNML_file}' بارگذاری شد.")
# -------------------------------------------------
# برای اینکه نتایج در فولدر مخصوص هر ساختار ذخیره شود از مسیر HEAD_GROUP_FILE
# در خط زیر آخرین بخش که نام فایل است را حذف می کنیم و به آن فولدر تغییر
# می دهیم.اینکار برای داینامیک بودن محل ذخیره است
os.chdir(os.path.dirname(HEAD_GROUP_FILE))
if os.path.exists('Auto_Evaluation_our_model'):
    shutil.rmtree('Auto_Evaluation_our_model')
os.mkdir('Auto_Evaluation_our_model')
os.chdir('Auto_Evaluation_our_model')


# -------------------------------------------------
# توابع کمکی
# -------------------------------------------------
def get_output_places(trans):
    return {arc.target for arc in trans.out_arcs}


def get_input_places(trans):
    return {arc.source for arc in trans.in_arcs}


def build_labeled_transitions():
    labeled = {}
    for trans in net.transitions:
        if trans.label is not None:
            if trans.label not in labeled:
                labeled[trans.label] = []
            labeled[trans.label].append({
                'trans': trans,
                'in': get_input_places(trans),
                'out': get_output_places(trans)
            })
    return labeled

# تابع زیر از verify جدید تغییر داده شده است
def can_follow_with_path(labeled_transitions, label_a, label_b):
    # ترانزیشن‌های A و B با برچسب مشخص
    trans_a_list = labeled_transitions.get(label_a, [])
    trans_b_list = labeled_transitions.get(label_b, [])

    if not trans_a_list or not trans_b_list:
        return False, None, None, set()

    for info_a in trans_a_list:
        for info_b in trans_b_list:

            # مکان‌های خروجی A و مکان‌های ورودی B
            out_places = info_a['out']
            in_places = info_b['in']

            # اگر A مستقیماً به B وصل باشد → مسیر معتبر
            if out_places & in_places:
                return True, info_a['trans'], info_b['trans'], set()

            # در غیر این صورت باید silent transitions را جستجو کنیم
            visited_trans = set()
            queue = deque()

            # از تمام مکان‌های خروجی A شروع می‌کنیم
            for p in out_places:
                for arc in p.out_arcs:
                    if arc.target.label is None:  # silent
                        queue.append(arc.target)
                        visited_trans.add(arc.target)

            reachable_silent = set()

            # BFS روی silent transitions
            while queue:
                st = queue.popleft()
                reachable_silent.add(st)

                # اگر silent به یکی از ورودی‌های B برسد → مسیر معتبر است
                out_places_st = set(arc.target for arc in st.out_arcs)
                if out_places_st & in_places:
                    return True, info_a['trans'], info_b['trans'], reachable_silent

                # ادامهٔ silent-chain
                for p in out_places_st:
                    for arc in p.out_arcs:
                        nxt = arc.target
                        if nxt.label is None and nxt not in visited_trans:
                            visited_trans.add(nxt)
                            queue.append(nxt)

    # اگر هیچ مسیر silent یافت نشد
    return False, None, None, set()


# -------------------------------------------------
# بررسی هر الگو روی مدل اصلی
# -------------------------------------------------
print("\n" + "-" * 60)
f.write("\n" + "-" * 60)
print("بررسی الگوها روی مدل پتری اصلی")
f.write("\nبررسی الگوها روی مدل پتری اصلی")
print("=" * 60)
f.write("\n" + "-" * 60)

found_patterns = {}
not_found_patterns = {}

for pattern, info in patterns_with_names.items():
    subsequence = info["sequence"]
    count = info["count"]

    print(f"\nالگو: '{pattern}'  |  تعداد: {count}")
    f.write(f"\nالگو: '{pattern}'  |  تعداد: {count}")
    print(f"زیردنباله: {subsequence}")
    f.write(f"زیردنباله: {subsequence}\n")

    labeled_transitions = build_labeled_transitions()
    found = True
    red_transitions = set()
    red_places = set()

    for i in range(len(subsequence) - 1):
        a = subsequence[i]
        b = subsequence[i + 1]
        result, trans_a, trans_b, silent_trans = can_follow_with_path(labeled_transitions, a, b)
        print(f"  '{a}' -> '{b}': {'✓' if result else '✗'}")
        f.write(f"  '{a}' -> '{b}': {'✓' if result else '✗'}\n")

        if not result:
            found = False
        else:
            red_transitions.add(trans_a)
            red_transitions.add(trans_b)
            red_transitions.update(silent_trans)
            for arc in trans_a.out_arcs:
                red_places.add(arc.target)
            for arc in trans_b.in_arcs:
                red_places.add(arc.source)
            for st in silent_trans:
                for arc in st.in_arcs:
                    red_places.add(arc.source)
                for arc in st.out_arcs:
                    red_places.add(arc.target)

    if found:
        for info_first in labeled_transitions.get(subsequence[0], []):
            for p in info_first['in']:
                red_places.add(p)
        print(f"  ✓ مسیر یافت شد - ذخیره تصویر...")
        f.write(f"\n  ✓ مسیر یافت شد - ذخیره تصویر...")
        found_patterns[pattern] = info

        dot = Digraph(name="Petri Net", format="png")
        dot.attr(rankdir="LR", bgcolor="white")
        dot.attr(label=f"Pattern: {pattern}  |  Count: {count}  |  Found: Yes",
                 fontsize="14", labelloc="t")

        for place in net.places:
            if place in red_places:
                dot.node(place.name, shape="circle", style="filled",
                         fillcolor="#ffcccc", color="red", penwidth="2.5",
                         label="●" if place in initial_marking else
                         "◎" if place in final_marking else "")
            else:
                dot.node(place.name, shape="circle",
                         label="●" if place in initial_marking else
                         "◎" if place in final_marking else "")

        for trans in net.transitions:
            lbl = trans.label if trans.label else ""
            if trans in red_transitions:
                dot.node(trans.name, shape="box", style="filled",
                         fillcolor="#ff4444", fontcolor="white",
                         color="red", penwidth="2.5", label=lbl)
            else:
                dot.node(trans.name, shape="box", style="filled",
                         fillcolor="#333333", fontcolor="white", label=lbl)

        for arc in net.arcs:
            src_obj = arc.source
            tgt_obj = arc.target
            is_red_arc = False
            if hasattr(src_obj, 'in_arcs'):
                if src_obj in red_transitions and tgt_obj in red_places:
                    is_red_arc = True
            else:
                if src_obj in red_places and tgt_obj in red_transitions:
                    is_red_arc = True
            dot.edge(src_obj.name, tgt_obj.name,
                     color="red" if is_red_arc else "#666666",
                     penwidth="2.5" if is_red_arc else "1.0")

        dot.render(f"petri_net_{pattern}", cleanup=True)
        print(f"  تصویر ذخیره شد: 'petri_net_{pattern}.png'")

    else:
        print(f"  ✗ مسیری یافت نشد - الگو به مدل اضافه می شود.")
        f.write(f"  ✗ مسیری یافت نشد - الگو به مدل اضافه می شود.\n")
        not_found_patterns[pattern] = info

# -------------------------------------------------
# اضافه کردن الگوهای بدون مسیر به مدل
#
# منطق صحیح برای الگوی ABA:
#
#   مدل اصلی:
#     t_A ورودی: p_in_A   خروجی: p_out_A
#     t_B ورودی: p_in_B   خروجی: p_out_B
#
#   ساختار اضافه شده:
#     p_out_A --> t_B              (arc جدید: از خروجی t_A به t_B)
#     t_B --> p_new_return         (arc جدید: place برگشت جدید)
#     p_new_return --> t_A         (arc جدید: برگشت به t_A)
#
#   نتیجه: توکن از مسیر اصلی وارد t_A می شود،
#          از p_out_A وارد t_B می شود،
#          از p_new_return دوباره به t_A برمی گردد = حلقه واقعی
# -------------------------------------------------
print("\n" + "-" * 60)

print("اضافه کردن الگوهای بدون مسیر به مدل")
f.write("\nاضافه کردن الگوهای بدون مسیر به مدل")
print("-" * 60)
f.write("\n" + "-" * 60)

place_counter = 1
added_info = {}

for pattern, info in not_found_patterns.items():
    subsequence = info["sequence"]
    print(f"\nدر حال اضافه کردن الگو '{pattern}': {subsequence}")

    trans_list = []
    all_found = True
    for act in subsequence:
        matches = [t for t in net.transitions if t.label == act]
        if not matches:
            print(f"  فعالیت '{act}' در مدل یافت نشد - نادیده گرفته می شود.")
            f.write(f"  فعالیت '{act}' در مدل یافت نشد - نادیده گرفته می شود.\n")
            all_found = False
            break
        trans_list.append(matches[0])

    if not all_found:
        continue

    pattern_new_places = set()
    pattern_new_arcs_from_places = set()
    pattern_transitions = set(trans_list)

    processed_pairs = set()

    for i in range(len(trans_list) - 1):
        t_a = trans_list[i]
        t_b = trans_list[i + 1]
        pair = (t_a.name, t_b.name)

        if pair in processed_pairs:
            continue
        processed_pairs.add(pair)

        # place خروجی موجود t_a در مدل اصلی
        out_places_a = get_output_places(t_a)

        if not out_places_a:
            print(f"  transition '{t_a.label}' هیچ place خروجی در مدل ندارد - نادیده گرفته می شود.")
            f.write(f"  transition '{t_a.label}' هیچ place خروجی در مدل ندارد - نادیده گرفته می شود.\n")
            continue

        # از هر place خروجی t_a که هنوز به t_b وصل نیست، arc جدید اضافه می کنیم
        for out_place in out_places_a:
            arc_exists = any(
                arc.source == out_place and arc.target == t_b
                for arc in net.arcs
            )
            if not arc_exists:
                pn_util.add_arc_from_to(out_place, t_b, net)
                pattern_new_arcs_from_places.add(out_place)
                print(f"  + arc جدید: '{out_place.name}' --> '{t_b.label}'")
                f.write(f"  + arc جدید: '{out_place.name}' --> '{t_b.label}'\n")

        # place برگشت جدید از t_b به t_a
        p_return = PetriNet.Place(f"p_new_{place_counter}")
        net.places.add(p_return)
        pn_util.add_arc_from_to(t_b, p_return, net)
        pn_util.add_arc_from_to(p_return, t_a, net)
        pattern_new_places.add(p_return)
        print(f"  + place برگشت '{p_return.name}': '{t_b.label}' --> '{p_return.name}' --> '{t_a.label}'")
        f.write(f"  + place برگشت '{p_return.name}': '{t_b.label}' --> '{p_return.name}' --> '{t_a.label}'\n")
        place_counter += 1

    added_info[pattern] = {
        'new_places': pattern_new_places,
        'connected_out_places': pattern_new_arcs_from_places,
        'transitions': pattern_transitions
    }
    print(f"  الگو '{pattern}' به صورت حلقه واقعی به مدل اضافه شد.")
    f.write(f"  الگو '{pattern}' به صورت حلقه واقعی به مدل اضافه شد.\n")
    f.write('\n')

# -------------------------------------------------
# ترسیم مدل جدید با مسیرهای اضافه شده به رنگ قرمز
# -------------------------------------------------
all_new_places = set()
all_connected_out_places = set()
all_added_transitions = set()

for pat_info in added_info.values():
    all_new_places.update(pat_info['new_places'])
    all_connected_out_places.update(pat_info['connected_out_places'])
    all_added_transitions.update(pat_info['transitions'])

dot = Digraph(name="New Petri Net", format="png")
dot.attr(rankdir="LR", bgcolor="white")
added_patterns_str = ", ".join(not_found_patterns.keys()) if not_found_patterns else "None"
dot.attr(label=f"New Model | Added loops (red): {added_patterns_str}",
         fontsize="13", labelloc="t")

for place in net.places:
    if place in all_new_places:
        # place های برگشت جدید - قرمز
        dot.node(place.name, shape="circle", style="filled",
                 fillcolor="#ffcccc", color="red", penwidth="2.5",
                 label="●" if place in initial_marking else
                 "◎" if place in final_marking else "")
    elif place in all_connected_out_places:
        # place های موجود که arc جدید از آنها رفته - قرمز کمرنگ
        dot.node(place.name, shape="circle", style="filled",
                 fillcolor="#ffe0e0", color="red", penwidth="1.5",
                 label="●" if place in initial_marking else
                 "◎" if place in final_marking else "")
    else:
        dot.node(place.name, shape="circle",
                 label="●" if place in initial_marking else
                 "◎" if place in final_marking else "")

for trans in net.transitions:
    lbl = trans.label if trans.label else ""
    if trans in all_added_transitions:
        dot.node(trans.name, shape="box", style="filled",
                 fillcolor="#ff4444", fontcolor="white",
                 color="red", penwidth="2.5", label=lbl)
    else:
        dot.node(trans.name, shape="box", style="filled",
                 fillcolor="#333333", fontcolor="white", label=lbl)

for arc in net.arcs:
    src_obj = arc.source
    tgt_obj = arc.target
    is_red_arc = False
    if hasattr(src_obj, 'in_arcs'):
        # src یک transition است
        if src_obj in all_added_transitions and (
                tgt_obj in all_new_places or tgt_obj in all_connected_out_places
        ):
            is_red_arc = True
    else:
        # src یک place است
        if (src_obj in all_new_places or src_obj in all_connected_out_places) and \
                tgt_obj in all_added_transitions:
            is_red_arc = True
    dot.edge(src_obj.name, tgt_obj.name,
             color="red" if is_red_arc else "#666666",
             penwidth="2.5" if is_red_arc else "1.0")

dot.render("Auto_new_model_highlighted", cleanup=True)
print("تصویر مدل جدید ذخیره شد: 'Auto_new_model_highlighted'")

pm4py.write_pnml(net, initial_marking, final_marking, 'Auto_New_Model.pnml')
pm4py.save_vis_petri_net(net, initial_marking, final_marking, 'Auto_New_Model.png')
# pm4py.view_petri_net(net, initial_marking, final_marking)
print("مدل جدید در فولدر 'Auto_Evaluation_our_model' درون فولدر حلقه مربوطه ذخیره شد.")

# -------------------------------------------------
# ارزیابی مدل جدید
# -------------------------------------------------
print("\nدر حال محاسبه معیارهای ارزیابی...")
fitness = pm4py.fitness_token_based_replay(log, net, initial_marking, final_marking)
precision = pm4py.precision_token_based_replay(log, net, initial_marking, final_marking)
generalization = pm4py.algo.evaluation.generalization.algorithm.apply(log, net, initial_marking, final_marking)
simplicity = pm4py.algo.evaluation.simplicity.algorithm.apply(net)

print("-------- ارزیابی مدل جدید --------")
f.write("-------- ارزیابی مدل جدید --------")
f.write('\n')
print(f"Fitness:        {fitness['average_trace_fitness']}")
f.write(f"Fitness:          {fitness['average_trace_fitness']}\n")
print(f"Precision:      {precision}")
f.write(f"Precision:        {precision}\n")
print(f"Generalization: {generalization}")
f.write(f"Generalization:   {generalization}\n")
print(f"Simplicity:     {simplicity}")
f.write(f"Simplicity:       {simplicity}\n")


with open('Auto_New_Model_Evaluation.txt', 'w', encoding="utf-8") as f1:
    f1.write("------- Auto Evaluation New Model -------\n\n")
    f1.write("-- الگوهایی که مسیر داشتند (Found) --\n")
    for p, inf in found_patterns.items():
        f1.write(f"  {p} ({inf['count']}): {inf['sequence']}\n")
    f1.write("\n-- الگوهایی که به صورت حلقه واقعی اضافه شدند (Not Found - Added) --\n")
    for p, inf in not_found_patterns.items():
        f1.write(f"  {p} ({inf['count']}): {inf['sequence']}\n")
    f1.write("\n-- معیارهای ارزیابی --\n")
    f1.write(f"Fitness (full)                  = {fitness}\n")
    f1.write(f"Fitness (average_trace_fitness) = {fitness['average_trace_fitness']}\n")
    f1.write(f"Precision                       = {precision}\n")
    f1.write(f"Generalization                  = {generalization}\n")
    f1.write(f"Simplicity                      = {simplicity}\n")

print("\nنتایج در 'Auto_New_Model_Evaluation.txt' ذخیره شد.")
print("\n" + "-" * 60)
print("پردازش کامل به پایان رسید.")
print("-" * 60)

# -------------------------------------------------
# بیپ برای پایان کار
import winsound

frequency = 2000  # فرکانس صدا
duration = 1000  # مدت زمان صدا به میلی‌ثانیه (1 ثانیه)
winsound.Beep(frequency, duration)

