import numpy as np

weight = np.array([8.5, 3])
bias = 10

print("مرحبا بك في برنامج التنبؤ بالدرجات الذكي")

try:
    study_h = float(input("كم ساعة درست اليوم: "))
    sleep_h = float(input("كم ساعة نمت اليوم: "))
    user_data = np.array([study_h, sleep_h])
    
   
    score = np.dot(user_data, weight) + bias
    
    final_result = min(score, 100)

    print(f"\nبناءً على تحليلي، درجتك المتوقعة هي: {final_result:.1f} من 100")
    
    if final_result >= 50:
        print("مبروك! أنت في طريقك للنجاح.")
    else:
        print("تحذير: قد تحتاج لزيادة ساعات الدراسة.")

except ValueError:
    print("خطأ: يرجى إدخال أرقام صحيحة لساعات الدراسة والنوم.")

