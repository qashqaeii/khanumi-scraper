#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
تست اپلیکیشن گرافیکی ریسپانسیو و مینیمال خانومی
"""

import sys
import os

# اضافه کردن مسیر فعلی به sys.path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from khanoumi_gui_modern import main
    
    if __name__ == "__main__":
        print("🚀 شروع اپلیکیشن گرافیکی ریسپانسیو خانومی...")
        print("🎨 طراحی مینیمال با Dark Mode و Glass Effect")
        print("📱 چیدمان ریسپانسیو با سایدبار در سمت راست")
        main()
        
except ImportError as e:
    print(f"❌ خطا در import: {e}")
    print("لطفاً مطمئن شوید که تمام وابستگی‌ها نصب شده‌اند:")
    print("pip install -r requirements_gui.txt")
    
except Exception as e:
    print(f"❌ خطای غیرمنتظره: {e}")