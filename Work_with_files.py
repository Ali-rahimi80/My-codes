import re

# بخش فایل‌ها
input_log_file = 'log.server'
output_report_file = 'report.txt'

# آمارگیری
total_messages_count = 0
log_level_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
message_categories = {
    "ورود کاربران": 0,
    "خطاهای سیستمی": 0,
    "هشدارهای ذخیره‌سازی": 0
}
recommendations_set = set()

# استخراج و پردازش فایل
with open(input_log_file, 'r', encoding='utf-8') as log_file:
    log_lines = log_file.readlines()

for line in log_lines:
    total_messages_count += 1
    
    # شناسایی سطح لاگ
    log_level_match = re.search(r"\b(INFO|WARNING|ERROR)\b", line)
    if log_level_match:
        log_level = log_level_match.group(1)
        log_level_counts[log_level] += 1
    
    # دسته‌بندی بر اساس محتوا
    if "User login" in line:
        message_categories["ورود کاربران"] += 1
    if "Database" in line or "File" in line:
        message_categories["خطاهای سیستمی"] += 1
        recommendations_set.add("بررسی اتصال پایگاه داده و سلامت فایل‌ها توصیه می‌شود.")
    if "disk" in line.lower() or "storage" in line.lower():
        message_categories["هشدارهای ذخیره‌سازی"] += 1
        recommendations_set.add("بررسی فضای دیسک و وضعیت ذخیره‌سازی توصیه می‌شود.")

# تابع محاسبه درصد
def calculate_percentage(count):
    if total_messages_count > 0:
        return round((count / total_messages_count) * 100, 2)
    else:
        return 0.0

# تولید گزارش
with open(output_report_file, 'w', encoding='utf-8') as report_file:
    report_file.write(f"تعداد کل پیام‌ها: {total_messages_count}\n")
    report_file.write("آمار نوع پیام‌ها:\n")
    for level in log_level_counts:
        percentage = calculate_percentage(log_level_counts[level])
        report_file.write(f"  {level}: {log_level_counts[level]} پیام ({percentage}%)\n")

    report_file.write("\nدسته‌بندی پیام‌ها:\n")
    for category in message_categories:
        report_file.write(f"  {category}: {message_categories[category]} پیام\n")

    if recommendations_set:
        report_file.write("\nپیشنهادات و هشدارها:\n")
        for recommendation in recommendations_set:
            report_file.write(f"  - {recommendation}\n")

# نمایش خلاصه در ترمینال
print(f"✅ پردازش کامل شد. تعداد کل پیام‌ها: {total_messages_count}")
for level in log_level_counts:
    percentage = calculate_percentage(log_level_counts[level])
    print(f"{level}: {log_level_counts[level]} پیام ({percentage}%)")

print(f"📄 گزارش در فایل '{output_report_file}' ذخیره شد.")
