import re
import sys
import os

os.chdir('Evaluation')
# در زیر آدرس لاگ از فایل 'Original_Model_Evaluation.txt'
# خوانده می شود
with open('Original_Model_Evaluation.txt', "r", encoding="utf-8") as f:
    lines = f.readlines()
log_path=lines[0].strip('\n')
# -------------------------------------------------
xes_path = log_path
# خواندن فایل new_log_modified.txt از محل دلخواه
txt_path = os.getcwd()+r'\new_log_modified.txt'
output_path = "xes_modified_log.xes"
# -------------------------------------------------

def read_txt_keep_flags(txt_path):
    """
    فایل TXT را می‌خواند و یک لیست bool برمی‌گرداند.
    True  = این trace باید نگه داشته شود (خط غیرخالی)
    False = این trace باید حذف شود (خط خالی)
    """
    with open(txt_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    flags = [line.strip() != "" for line in lines]
    return flags


def filter_xes(xes_path, keep_flags, output_path):
    """
    فایل XES را خط ‌به‌ خط پردازش می‌کند.
    هر <trace>...</trace> بلاک یک trace است.
    اگر keep_flags[i] == True باشد، trace i-ام نوشته می‌شود.
    """
    os.chdir('..')

    with open(xes_path, "r", encoding="utf-8") as f:
        content = f.read()

    # ─── جدا کردن header (قبل از اولین <trace>) و footer (بعد از آخرین </trace>) ───
    first_trace_pos = content.find("<trace>")
    last_trace_end  = content.rfind("</trace>") + len("</trace>")

    if first_trace_pos == -1:
        print("خطا: هیچ <trace> ای در فایل XES یافت نشد.")
        sys.exit(1)

    header  = content[:first_trace_pos]
    body    = content[first_trace_pos:last_trace_end]
    footer  = content[last_trace_end:]

    # ─── استخراج تمام trace‌ها با regex ───
    # این pattern هر <trace>...</trace> را به‌صورت lazy می‌گیرد
    trace_pattern = re.compile(r"<trace>.*?</trace>", re.DOTALL)
    traces = trace_pattern.findall(body)

    total_xes = len(traces)
    total_txt = len(keep_flags)

    print(f"تعداد trace در XES : {total_xes}")
    print(f"تعداد خطوط در TXT  : {total_txt}")



    if total_xes != total_txt:
        print(f"\n⚠️  هشدار: تعداد trace‌های XES ({total_xes}) با تعداد خطوط TXT ({total_txt}) برابر نیست!")
        print("ادامه پردازش با حداقل تعداد مشترک...")
        min_count = min(total_xes, total_txt)
        traces     = traces[:min_count]
        keep_flags = keep_flags[:min_count]

    # ─── فیلتر کردن trace‌ها ───
    kept_traces   = [t for t, keep in zip(traces, keep_flags) if keep]
    removed_count = sum(1 for keep in keep_flags if not keep)
    kept_count    = len(kept_traces)

    print(f"\n‌دنباله های نگه‌داشته‌شده : {kept_count}")
    print(f" دنباله های حذف‌شده  : {removed_count}")

    # ─── ساخت فایل XES جدید ───
    # فاصله‌گذاری را از header الگوبرداری می‌کنیم
    # در فایل اصلی هر trace با tab شروع می‌شد، همان را حفظ می‌کنیم
    traces_text = "\n\t".join(kept_traces)
    # اگر header با تب تمام می‌شود نیازی به تب اضافه نیست
    if header.rstrip().endswith(">"):
        new_content = header + "\t" + traces_text + "\n" + footer
    else:
        new_content = header + "\t" + traces_text + "\n" + footer

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(new_content)

    print(f"\n✅ فایل خروجی با موفقیت ذخیره شد: {output_path}")


if __name__ == "__main__":
    print("=" * 55)
    print("  فیلتر کردن فایل XES بر اساس فایل TXT")
    print("=" * 55)

    keep_flags = read_txt_keep_flags(txt_path)
    print(f"\nخطوط TXT: {len(keep_flags)}  |  نگه‌داشته‌شده: {sum(keep_flags)}  |  حذف‌شده: {sum(not f for f in keep_flags)}")

    filter_xes(xes_path, keep_flags, output_path)


# -------------------------------------------------
# بیپ برای پایان کار
import winsound

frequency = 2000  # فرکانس صدا
duration = 1000  # مدت زمان صدا به میلی‌ثانیه (1 ثانیه)
winsound.Beep(frequency, duration)
