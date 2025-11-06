حاسبة مالية بسيطة جدًا
# 
print("=== مرحبًا في الحاسبة المالية ===")

# إدخال مجموع الدخل
income = float(input("أدخل مجموع الدخل: "))

# إدخال مجموع المصاريف
expenses = float(input("أدخل مجموع المصاريف: "))

# حساب المتبقي
remaining = income - expenses

# عرض النتيجة
print("\nالمتبقي بعد المصاريف:", remaining)

# تقييم سريع
if remaining > 0:
    print("رائع! لديك فائض مالي ")
elif remaining == 0:
    print("تمت الموازنة بالضبط ")
else:
    print("انتبه! لديك عجز مالي ") 
