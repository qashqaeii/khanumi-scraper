#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
اسکریپت نصب فونت وزیر برای اپلیکیشن خانومی
"""

import os
import sys
import platform
from pathlib import Path

def install_vazir_font():
    """نصب فونت وزیر در سیستم"""
    try:
        # مسیر فونت‌ها
        fonts_dir = Path("fonts")
        
        if not fonts_dir.exists():
            print("❌ پوشه fonts یافت نشد!")
            print("💡 مطمئن شوید که پوشه fonts در مسیر فعلی وجود دارد")
            return False
        
        # فایل‌های فونت
        font_files = [
            "Vazir.ttf",
            "Vazir-Bold.ttf"
        ]
        
        system = platform.system()
        
        if system == "Windows":
            # مسیر فونت‌های Windows
            import shutil
            import winreg
            
            try:
                # دسترسی به رجیستری Windows
                key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, 
                                   r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts")
                
                # مسیر فونت‌های سیستم
                fonts_path = Path(os.environ.get('WINDIR', 'C:\\Windows')) / 'Fonts'
                
                for font_file in font_files:
                    src_path = fonts_dir / font_file
                    if src_path.exists():
                        dst_path = fonts_path / font_file
                        
                        # کپی فونت
                        shutil.copy2(src_path, dst_path)
                        print(f"✅ فونت {font_file} نصب شد")
                        
                        # اضافه کردن به رجیستری
                        font_name = font_file.replace('.ttf', '')
                        reg_name = f"{font_name} (TrueType)"
                        winreg.SetValueEx(key, reg_name, 0, winreg.REG_SZ, font_file)
                
                winreg.CloseKey(key)
                print("✅ فونت‌های وزیر با موفقیت نصب شدند!")
                return True
                
            except Exception as e:
                print(f"❌ خطا در نصب فونت: {e}")
                return False
                
        elif system == "Darwin":  # macOS
            import shutil
            fonts_path = Path.home() / "Library" / "Fonts"
            fonts_path.mkdir(exist_ok=True)
            
            for font_file in font_files:
                src_path = fonts_dir / font_file
                if src_path.exists():
                    dst_path = fonts_path / font_file
                    shutil.copy2(src_path, dst_path)
                    print(f"✅ فونت {font_file} نصب شد")
            
            print("✅ فونت‌های وزیر با موفقیت نصب شدند!")
            return True
            
        elif system == "Linux":
            import shutil
            fonts_path = Path.home() / ".fonts"
            fonts_path.mkdir(exist_ok=True)
            
            for font_file in font_files:
                src_path = fonts_dir / font_file
                if src_path.exists():
                    dst_path = fonts_path / font_file
                    shutil.copy2(src_path, dst_path)
                    print(f"✅ فونت {font_file} نصب شد")
            
            # به‌روزرسانی کش فونت‌ها
            os.system("fc-cache -fv")
            print("✅ فونت‌های وزیر با موفقیت نصب شدند!")
            return True
            
        else:
            print(f"❌ سیستم عامل {system} پشتیبانی نمی‌شود!")
            return False
            
    except Exception as e:
        print(f"❌ خطا در نصب فونت: {e}")
        return False

def check_font_installed():
    """بررسی نصب فونت وزیر"""
    try:
        import tkinter as tk
        from tkinter import font
        
        root = tk.Tk()
        available_fonts = font.families()
        root.destroy()
        
        if "Vazir" in available_fonts:
            print("✅ فونت وزیر قبلاً نصب شده است!")
            return True
        else:
            print("❌ فونت وزیر نصب نشده است!")
            return False
            
    except Exception as e:
        print(f"❌ خطا در بررسی فونت: {e}")
        return False

def main():
    """تابع اصلی"""
    print("🔤 نصب فونت وزیر برای اپلیکیشن خانومی")
    print("=" * 50)
    
    # بررسی نصب قبلی
    if check_font_installed():
        return
    
    # نصب فونت
    if install_vazir_font():
        print("\n🎉 فونت وزیر با موفقیت نصب شد!")
        print("حالا می‌توانید اپلیکیشن را اجرا کنید:")
        print("python khanoumi_gui_ctk.py")
    else:
        print("\n❌ خطا در نصب فونت!")
        print("لطفاً فونت‌ها را به صورت دستی نصب کنید.")

if __name__ == "__main__":
    main()
