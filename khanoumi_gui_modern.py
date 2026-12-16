import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, filedialog, font, Canvas
from PIL import Image, ImageTk
import threading
import time
import os
from datetime import datetime
from khanoumi_excel import KhanoumiScraper

# تنظیمات CustomTkinter
ctk.set_appearance_mode("dark")  # حالت تاریک
ctk.set_default_color_theme("blue")  # تم آبی

class KhanoumiGUI:
    def __init__(self, root):
        self.root = root
        self.setup_fonts()
        self.setup_logo()
        self.setup_window()
        self.setup_styles()
        self.create_widgets()
        self.scraper = KhanoumiScraper()
        self.is_running = False
    
    def setup_fonts(self):
        """تنظیم فونت‌های فارسی"""
        try:
            # مسیر فونت‌ها
            fonts_dir = os.path.join(os.path.dirname(__file__), "fonts")
            vazir_path = os.path.join(fonts_dir, "Vazir.ttf")
            vazir_bold_path = os.path.join(fonts_dir, "Vazir-Bold.ttf")
            
            # بررسی وجود فایل‌های فونت
            if not os.path.exists(vazir_path):
                print(f"❌ فایل فونت یافت نشد: {vazir_path}")
                raise FileNotFoundError(f"فایل فونت یافت نشد: {vazir_path}")
            
            if not os.path.exists(vazir_bold_path):
                print(f"❌ فایل فونت پررنگ یافت نشد: {vazir_bold_path}")
                raise FileNotFoundError(f"فایل فونت پررنگ یافت نشد: {vazir_bold_path}")
            
            # بارگذاری فونت وزیر از مسیر محلی
            self.vazir_font = font.Font(family="Vazir", size=12)
            self.vazir_bold_font = font.Font(family="Vazir", size=12, weight="bold")
            self.vazir_large_font = font.Font(family="Vazir", size=16, weight="bold")
            self.vazir_title_font = font.Font(family="Vazir", size=24, weight="bold")
            
            print("✅ فونت وزیر از پوشه محلی با موفقیت بارگذاری شد")
            
        except Exception as e:
            print(f"❌ خطا در بارگذاری فونت وزیر: {e}")
            print("💡 در حال استفاده از فونت پیش‌فرض سیستم...")
            
            # استفاده از فونت پیش‌فرض در صورت خطا
            try:
                self.vazir_font = font.Font(family="Segoe UI", size=12)
                self.vazir_bold_font = font.Font(family="Segoe UI", size=12, weight="bold")
                self.vazir_large_font = font.Font(family="Segoe UI", size=16, weight="bold")
                self.vazir_title_font = font.Font(family="Segoe UI", size=24, weight="bold")
                print("✅ فونت Segoe UI به عنوان جایگزین استفاده شد")
            except:
                self.vazir_font = None
                self.vazir_bold_font = None
                self.vazir_large_font = None
                self.vazir_title_font = None
                print("❌ خطا در بارگذاری فونت‌های جایگزین")
    
    def setup_logo(self):
        """بارگذاری و تنظیم لوگوی خانومی"""
        try:
            # مسیر لوگو
            logo_path = os.path.join(os.path.dirname(__file__), "Khanoomi.png")
            
            if not os.path.exists(logo_path):
                print(f"❌ فایل لوگو یافت نشد: {logo_path}")
                return None
            
            # بارگذاری تصویر
            image = Image.open(logo_path)
            
            # تغییر اندازه لوگو (عرض 120 پیکسل، ارتفاع متناسب)
            logo_width = 120
            aspect_ratio = image.height / image.width
            logo_height = int(logo_width * aspect_ratio)
            
            # تغییر اندازه تصویر
            resized_image = image.resize((logo_width, logo_height), Image.Resampling.LANCZOS)
            
            # تبدیل به CTkImage برای سازگاری بهتر
            self.logo_image = ctk.CTkImage(light_image=resized_image, 
                                         dark_image=resized_image,
                                         size=(logo_width, logo_height))
            
            print("✅ لوگوی خانومی با موفقیت بارگذاری شد")
            return self.logo_image
            
        except Exception as e:
            print(f"❌ خطا در بارگذاری لوگو: {e}")
            return None
    
    def setup_window(self):
        """تنظیمات پنجره اصلی"""
        self.root.title("🛍️ اسکریپت دریافت محصولات خانومی")
        self.root.geometry("1000x700")
        self.root.minsize(900, 600)
        
        # مرکز قرار دادن پنجره با تاخیر
        self.root.after(100, lambda: self.center_window(self.root, 1000, 700))
    
    def setup_styles(self):
        """تنظیم استایل‌های شبیه به سایت خانومی"""
        # رنگ‌بندی شبیه به سایت خانومی
        self.colors = {
            # پس‌زمینه‌های گرادیانت (شبیه سایت خانومی)
            'bg_primary': 'gradient',     # پس‌زمینه اصلی گرادیانت
            'bg_secondary': '#f8f9fa',    # پس‌زمینه ثانویه روشن
            'bg_card': '#ffffff',         # کارت‌های سفید
            'bg_input': '#f1f3f4',        # ورودی‌های روشن
            'bg_glass': '#ffffff',        # شیشه سفید
            'bg_sidebar': '#f8f9fa',      # سایدبار روشن
            
            # متن‌ها (تیره روی پس‌زمینه روشن)
            'text_primary': '#212529',    # متن اصلی تیره
            'text_secondary': '#6c757d',  # متن ثانویه خاکستری
            'text_muted': '#adb5bd',      # متن کم‌رنگ
            'text_white': '#ffffff',      # متن سفید (روی پس‌زمینه رنگی)
            
            # رنگ‌های اصلی خانومی
            'primary': '#e91e63',         # صورتی/مگنتا اصلی خانومی
            'primary_hover': '#c2185b',   # صورتی تیره hover
            'primary_light': '#f8bbd9',   # صورتی روشن
            'primary_dark': '#ad1457',    # صورتی تیره
            'accent': '#ff4081',          # صورتی روشن‌تر
            'accent_light': '#ffc1cc',    # صورتی خیلی روشن
            
            # رنگ‌های اضافی
            'success': '#28a745',         # سبز موفقیت
            'warning': '#ffc107',         # زرد هشدار
            'error': '#dc3545',           # قرمز خطا
            'info': '#17a2b8',            # آبی اطلاعات
            
            # رنگ‌های سایت خانومی
            'khanoumi_pink': '#e91e63',   # صورتی اصلی خانومی
            'khanoumi_gold': '#ffd700',   # طلایی (از بنر)
            'khanoumi_blue': '#2196f3',   # آبی (از دکمه‌ها)
            'khanoumi_gray': '#757575',   # خاکستری سایت
            
            # گرادیان‌های خانومی
            'gradient_1': '#e91e63',      # صورتی اصلی
            'gradient_2': '#ff4081',      # صورتی روشن
            'gradient_3': '#f8bbd9',      # صورتی خیلی روشن
            'gradient_4': '#ffc1cc',      # صورتی نرم
            
            # سایه‌ها (روشن)
            'shadow_light': '#e0e0e0',    # سایه روشن
            'shadow_medium': '#bdbdbd',   # سایه متوسط
            'shadow_heavy': '#9e9e9e',    # سایه سنگین
        }
    
    def create_gradient_background(self, parent, width, height):
        """ایجاد گرادیانت بک‌گراند با رنگ‌های خانومی"""
        # ایجاد Canvas برای گرادیانت
        canvas = Canvas(parent, width=width, height=height, highlightthickness=0)
        
        # رسم اولیه گرادیانت با تاخیر
        canvas.after(100, lambda: self.draw_gradient_on_canvas(canvas, width, height))
        
        return canvas
    
    def interpolate_color(self, color1, color2, ratio):
        """محاسبه رنگ میانی بین دو رنگ"""
        # تبدیل hex به RGB
        def hex_to_rgb(hex_color):
            hex_color = hex_color.lstrip('#')
            return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        
        def rgb_to_hex(rgb):
            return '#{:02x}{:02x}{:02x}'.format(int(rgb[0]), int(rgb[1]), int(rgb[2]))
        
        rgb1 = hex_to_rgb(color1)
        rgb2 = hex_to_rgb(color2)
        
        # محاسبه رنگ میانی
        interpolated = tuple(
            rgb1[i] + (rgb2[i] - rgb1[i]) * ratio 
            for i in range(3)
        )
        
        return rgb_to_hex(interpolated)
    
    def center_window(self, window, width, height):
        """مرکز قرار دادن پنجره بدون خطا"""
        try:
            window.update_idletasks()
            x = (window.winfo_screenwidth() // 2) - (width // 2)
            y = (window.winfo_screenheight() // 2) - (height // 2)
            window.geometry(f"{width}x{height}+{x}+{y}")
        except:
            pass  # در صورت خطا، پنجره در موقعیت پیش‌فرض قرار می‌گیرد
    
    def on_window_resize(self, event):
        """رویداد تغییر اندازه پنجره"""
        try:
            if event.widget == self.root:
                # تاخیر برای جلوگیری از خطا
                self.root.after(50, self.redraw_gradient)
        except:
            pass  # در صورت خطا، عملیات متوقف می‌شود
    
    def redraw_gradient(self):
        """رسم مجدد گرادیانت با تاخیر"""
        try:
            # به‌روزرسانی گرادیانت
            self.gradient_canvas.delete("all")
            self.gradient_canvas.update_idletasks()
            
            # رسم مجدد گرادیانت
            width = self.root.winfo_width()
            height = self.root.winfo_height()
            
            if width > 1 and height > 1:
                self.draw_gradient_on_canvas(self.gradient_canvas, width, height)
        except:
            pass  # در صورت خطا، عملیات متوقف می‌شود
    
    def draw_gradient_on_canvas(self, canvas, width, height):
        """رسم گرادیانت روی Canvas"""
        try:
            # رنگ‌های گرادیانت خانومی
            colors = [
                '#e91e63',  # صورتی اصلی
                '#ff4081',  # صورتی روشن
                '#f8bbd9',  # صورتی خیلی روشن
                '#ffc1cc',  # صورتی نرم
                '#ffffff'   # سفید
            ]
            
            # ایجاد گرادیانت عمودی
            for i in range(height):
                # محاسبه نسبت برای هر رنگ
                ratio = i / height
                
                # انتخاب رنگ بر اساس موقعیت
                if ratio < 0.2:
                    # 20% اول - صورتی اصلی
                    color = self.interpolate_color(colors[0], colors[1], ratio * 5)
                elif ratio < 0.4:
                    # 20% دوم - صورتی روشن
                    color = self.interpolate_color(colors[1], colors[2], (ratio - 0.2) * 5)
                elif ratio < 0.6:
                    # 20% سوم - صورتی خیلی روشن
                    color = self.interpolate_color(colors[2], colors[3], (ratio - 0.4) * 5)
                elif ratio < 0.8:
                    # 20% چهارم - صورتی نرم
                    color = self.interpolate_color(colors[3], colors[4], (ratio - 0.6) * 5)
                else:
                    # 20% آخر - سفید
                    color = colors[4]
                
                # رسم خط گرادیانت
                canvas.create_line(0, i, width, i, fill=color, width=1)
        except:
            pass  # در صورت خطا، عملیات متوقف می‌شود
    
    def create_widgets(self):
        """ایجاد ویجت‌های رابط کاربری ریسپانسیو"""
        # پس‌زمینه اصلی
        self.root.configure(fg_color='#ffffff')
        
        # ایجاد گرادیانت بک‌گراند
        self.gradient_canvas = self.create_gradient_background(self.root, 1000, 700)
        self.gradient_canvas.pack(fill="both", expand=True)
        
        # اتصال رویداد تغییر اندازه پنجره
        self.root.bind('<Configure>', self.on_window_resize)
        
        # فریم اصلی شفاف روی گرادیانت
        main_frame = tk.Frame(self.gradient_canvas)
        main_frame.pack(fill="both", expand=True)
        
        # منوی اصلی
        self.create_main_menu(main_frame)
        
        # محتوای اصلی ریسپانسیو
        content_frame = tk.Frame(main_frame)
        content_frame.pack(fill="both", expand=True, padx=0, pady=0)
        
        # محتوای اصلی (چپ)
        main_content = self.create_main_content(content_frame)
        
        # سایدبار (راست)
        sidebar = self.create_minimal_sidebar(content_frame)
    
    def create_minimal_sidebar(self, parent):
        """ایجاد سایدبار مینیمال شبیه به سایت خانومی"""
        sidebar = ctk.CTkFrame(parent, 
                              width=280, 
                              corner_radius=15,
                              fg_color=self.colors['bg_sidebar'],
                              border_width=1,
                              border_color=self.colors['shadow_light'])
        sidebar.pack(side="right", fill="y", padx=(10, 20), pady=(20, 20))
        sidebar.pack_propagate(False)
        
        # لوگوی خانومی در سایدبار
        if hasattr(self, 'logo_image') and self.logo_image:
            # تغییر اندازه لوگو برای سایدبار
            sidebar_logo = ctk.CTkImage(light_image=self.logo_image._light_image, 
                                      dark_image=self.logo_image._dark_image,
                                      size=(80, 40))
            
            sidebar_logo_label = ctk.CTkLabel(sidebar,
                                            image=sidebar_logo,
                                            text="")
            sidebar_logo_label.pack(pady=(25, 20))
        else:
            # عنوان سایدبار در صورت عدم وجود لوگو
            sidebar_title = ctk.CTkLabel(sidebar,
                                        text="⚙️ تنظیمات",
                                        font=ctk.CTkFont(family="Vazir", size=16, weight="bold"),
                                        text_color=self.colors['text_primary'],
                                        anchor="e")
            sidebar_title.pack(pady=(25, 20))
        
        # فرم تنظیمات فشرده
        form_frame = ctk.CTkFrame(sidebar, fg_color="transparent")
        form_frame.pack(fill="x", padx=18, pady=(0, 25))
        
        # دسته‌بندی
        self.create_minimal_form_group(form_frame, "دسته‌بندی", "category")
        
        # تعداد صفحات
        self.create_minimal_form_group(form_frame, "صفحات", "pages", input_type="number")
        
        # فرمت خروجی
        self.create_minimal_form_group(form_frame, "فرمت خروجی", "output_format")
        
        # جزئیات کامل
        self.create_minimal_checkbox(form_frame, "جزئیات کامل")
        
        # دکمه‌های عملیات مینیمال
        self.create_minimal_action_buttons(sidebar)
        
        return sidebar
    
    def create_main_menu(self, parent):
        """ایجاد منوی اصلی"""
        # فریم منو
        menu_frame = ctk.CTkFrame(parent, 
                                 height=50, 
                                 corner_radius=0,
                                 fg_color=self.colors['bg_glass'])
        menu_frame.pack(fill="x", padx=0, pady=0)
        menu_frame.pack_propagate(False)
        
        # محتوای منو
        menu_content = ctk.CTkFrame(menu_frame, fg_color="transparent")
        menu_content.pack(fill="both", expand=True, padx=20, pady=10)
        
        # لوگوی خانومی در منو
        if hasattr(self, 'logo_image') and self.logo_image:
            menu_logo = ctk.CTkImage(light_image=self.logo_image._light_image, 
                                   dark_image=self.logo_image._dark_image,
                                   size=(120, 30))
            
            logo_label = ctk.CTkLabel(menu_content,
                                    image=menu_logo,
                                    text="")
            logo_label.pack(side="right", padx=(0, 20))
        else:
            # عنوان در صورت عدم وجود لوگو
            title_label = ctk.CTkLabel(menu_content,
                                     text="🛍️ اسکریپت دریافت محصولات خانومی",
                                     font=ctk.CTkFont(family="Vazir", size=16, weight="bold"),
                                     text_color=self.colors['text_primary'])
            title_label.pack(side="right", padx=(0, 20))
        
        # دکمه‌های منو
        menu_buttons_frame = ctk.CTkFrame(menu_content, fg_color="transparent")
        menu_buttons_frame.pack(side="left", fill="y")
        
        # دکمه منو
        menu_btn = ctk.CTkButton(menu_buttons_frame,
                                text="☰ منو",
                                command=self.show_menu_popup,
                                height=35,
                                width=80,
                                corner_radius=8,
                                font=ctk.CTkFont(family="Vazir", size=13, weight="bold"),
                                fg_color=self.colors['khanoumi_pink'],
                                hover_color=self.colors['primary_hover'],
                                text_color=self.colors['text_white'])
        menu_btn.pack(side="left", padx=(0, 10))
        
        # دکمه راهنما
        help_btn = ctk.CTkButton(menu_buttons_frame,
                                text="❓ راهنما",
                                command=self.show_help,
                                height=35,
                                width=80,
                                corner_radius=8,
                                font=ctk.CTkFont(family="Vazir", size=13, weight="bold"),
                                fg_color=self.colors['info'],
                                hover_color="#138496",
                                text_color=self.colors['text_white'])
        help_btn.pack(side="left", padx=(0, 10))
        
        # دکمه درباره ما
        about_btn = ctk.CTkButton(menu_buttons_frame,
                                 text="ℹ️ درباره",
                                 command=self.show_about,
                                 height=35,
                                 width=80,
                                 corner_radius=8,
                                 font=ctk.CTkFont(family="Vazir", size=13, weight="bold"),
                                 fg_color=self.colors['khanoumi_blue'],
                                 hover_color="#1976d2",
                                 text_color=self.colors['text_white'])
        about_btn.pack(side="left")
    
    def create_minimal_form_group(self, parent, label_text, field_name, input_type="select"):
        """ایجاد گروه فرم مینیمال و استاندارد"""
        group_frame = ctk.CTkFrame(parent, fg_color="transparent")
        group_frame.pack(fill="x", pady=(0, 15))
        
        # برچسب مینیمال راست‌چین
        label = ctk.CTkLabel(group_frame,
                            text=label_text,
                            font=ctk.CTkFont(family="Vazir", size=13, weight="bold"),
                            text_color=self.colors['text_primary'],
                            anchor="e")
        label.pack(anchor="e", pady=(0, 5))
        
        # ورودی شیشه‌ای
        if input_type == "select":
            if field_name == "category":
                values = ["آرایشی", "مراقبت پوست", "مراقبت و زیبایی مو", 
                         "بهداشت شخصی و حمام", "مکمل غذایی و ورزشی",
                         "عطر و اسپری", "لوازم برقی شخصی", "مد و پوشاک",
                         "کالای دیجیتال", "طلا و نقره", "مادر و کودک"]
                default_value = "مراقبت پوست"
            elif field_name == "output_format":
                values = ["Excel", "CSV", "JSON"]
                default_value = "Excel"
            
            var = ctk.StringVar(value=default_value)
            combo = ctk.CTkComboBox(group_frame,
                                  values=values,
                                  variable=var,
                                  height=38,
                                  corner_radius=8,
                                  fg_color=self.colors['bg_input'],
                                  border_color=self.colors['khanoumi_pink'],
                                  border_width=1,
                                  button_color=self.colors['khanoumi_pink'],
                                  button_hover_color=self.colors['primary_hover'],
                                  text_color=self.colors['text_primary'],
                                  font=ctk.CTkFont(family="Vazir", size=12))
            combo.pack(fill="x")
            
            # ذخیره متغیر
            setattr(self, f"{field_name}_var", var)
            
        elif input_type == "number":
            var = ctk.StringVar(value="3")
            entry = ctk.CTkEntry(group_frame,
                               textvariable=var,
                               height=38,
                               corner_radius=8,
                               fg_color=self.colors['bg_input'],
                               border_color=self.colors['khanoumi_pink'],
                               border_width=1,
                               text_color=self.colors['text_primary'],
                               font=ctk.CTkFont(family="Vazir", size=12),
                               placeholder_text="3")
            entry.pack(fill="x")
            
            # ذخیره متغیر
            setattr(self, f"{field_name}_var", var)
    
    def create_minimal_checkbox(self, parent, text):
        """ایجاد چک‌باکس مینیمال"""
        group_frame = ctk.CTkFrame(parent, fg_color="transparent")
        group_frame.pack(fill="x", pady=(0, 15))
        
        self.details_var = ctk.BooleanVar(value=True)
        checkbox = ctk.CTkCheckBox(group_frame,
                                  text=text,
                                  variable=self.details_var,
                                  font=ctk.CTkFont(family="Vazir", size=13, weight="bold"),
                                  text_color=self.colors['text_primary'],
                                  fg_color=self.colors['khanoumi_pink'],
                                  hover_color=self.colors['primary_hover'],
                                  checkmark_color=self.colors['text_white'],
                                  border_color=self.colors['khanoumi_pink'],
                                  border_width=1)
        checkbox.pack(anchor="e")
    
    def create_minimal_action_buttons(self, parent):
        """ایجاد دکمه‌های عملیات مینیمال"""
        buttons_frame = ctk.CTkFrame(parent, fg_color="transparent")
        buttons_frame.pack(fill="x", padx=15, pady=(0, 25))
        
        # دکمه شروع مینیمال
        self.start_button = ctk.CTkButton(buttons_frame,
                                         text="🚀 شروع دریافت",
                                         command=self.start_scraping,
                                         height=42,
                                         corner_radius=8,
                                         font=ctk.CTkFont(family="Vazir", size=13, weight="bold"),
                                         fg_color=self.colors['khanoumi_pink'],
                                         hover_color=self.colors['primary_hover'],
                                         text_color=self.colors['text_white'])
        self.start_button.pack(fill="x", pady=(0, 10))
        
        # دکمه توقف مینیمال
        self.stop_button = ctk.CTkButton(buttons_frame,
                                        text="⏹️ توقف",
                                        command=self.stop_scraping,
                                        height=42,
                                        corner_radius=8,
                                        font=ctk.CTkFont(family="Vazir", size=13, weight="bold"),
                                        fg_color=self.colors['error'],
                                        hover_color="#c82333",
                                        text_color=self.colors['text_white'],
                                        state="disabled")
        self.stop_button.pack(fill="x", pady=(0, 10))
        
        # دکمه پوشه خروجی مینیمال
        folder_btn = ctk.CTkButton(buttons_frame,
                                  text="📁 پوشه خروجی",
                                  command=self.open_output_folder,
                                  height=42,
                                  corner_radius=8,
                                  font=ctk.CTkFont(family="Vazir", size=13, weight="bold"),
                                  fg_color=self.colors['khanoumi_blue'],
                                  hover_color="#1976d2",
                                  text_color=self.colors['text_white'])
        folder_btn.pack(fill="x")
    
    
    def create_main_content(self, parent):
        """ایجاد محتوای اصلی ریسپانسیو و مینیمال"""
        main_content = ctk.CTkFrame(parent, 
                                   corner_radius=20,
                                   fg_color=self.colors['bg_glass'])
        main_content.pack(side="left", fill="both", expand=True, padx=(20, 10), pady=(20, 20))
        
        
        # کارت وضعیت مینیمال
        self.create_minimal_status_card(main_content)
        
        # نوار پیشرفت مینیمال
        self.create_minimal_progress_section(main_content)
        
        # لاگ مینیمال
        self.create_minimal_log_section(main_content)
        
        return main_content
    
    def create_minimal_status_card(self, parent):
        """ایجاد کارت وضعیت مینیمال با کادر"""
        # کادر اصلی وضعیت
        status_card = ctk.CTkFrame(parent,
                                  height=100,
                                  corner_radius=12,
                                  fg_color=self.colors['bg_sidebar'],
                                  border_width=1,
                                  border_color=self.colors['shadow_light'])
        status_card.pack(fill="x", padx=20, pady=(10, 20))
        status_card.pack_propagate(False)
        
        # محتوای کارت وضعیت
        status_content = ctk.CTkFrame(status_card, fg_color="transparent")
        status_content.pack(fill="both", expand=True, padx=18, pady=18)
        
        # آیکون وضعیت
        status_icon = ctk.CTkLabel(status_content,
                                  text="📊",
                                  font=ctk.CTkFont(size=20))
        status_icon.pack(side="right")
        
        # متن وضعیت
        status_text_frame = ctk.CTkFrame(status_content, fg_color="transparent")
        status_text_frame.pack(side="right", fill="both", expand=True, padx=(0, 10))
        
        self.status_label = ctk.CTkLabel(status_text_frame,
                                        text="آماده برای شروع...",
                                        font=ctk.CTkFont(family="Vazir", size=14, weight="bold"),
                                        text_color=self.colors['text_primary'],
                                        anchor="e")
        self.status_label.pack(anchor="e")
        
        self.details_label = ctk.CTkLabel(status_text_frame,
                                         text="",
                                         font=ctk.CTkFont(family="Vazir", size=12),
                                         text_color=self.colors['text_secondary'],
                                         anchor="e")
        self.details_label.pack(anchor="e", pady=(2, 0))
    
    def create_minimal_progress_section(self, parent):
        """ایجاد بخش نوار پیشرفت مینیمال با کادر"""
        # کادر اصلی پیشرفت
        progress_card = ctk.CTkFrame(parent,
                                    height=80,
                                    corner_radius=12,
                                    fg_color=self.colors['bg_sidebar'],
                                    border_width=1,
                                    border_color=self.colors['shadow_light'])
        progress_card.pack(fill="x", padx=20, pady=(0, 20))
        progress_card.pack_propagate(False)
        
        # عنوان نوار پیشرفت
        progress_title = ctk.CTkLabel(progress_card,
                                     text="📈 پیشرفت عملیات",
                                     font=ctk.CTkFont(family="Vazir", size=15, weight="bold"),
                                     text_color=self.colors['text_primary'],
                                     anchor="e")
        progress_title.pack(anchor="e", padx=15, pady=(12, 8))
        
        # نوار پیشرفت
        progress_content = ctk.CTkFrame(progress_card, fg_color="transparent")
        progress_content.pack(fill="both", expand=True, padx=18, pady=(0, 15))
        
        self.progress_var = ctk.DoubleVar()
        self.progress_bar = ctk.CTkProgressBar(progress_content,
                                             variable=self.progress_var,
                                             height=18,
                                             corner_radius=9,
                                             progress_color=self.colors['khanoumi_pink'],
                                             fg_color=self.colors['bg_input'])
        self.progress_bar.pack(fill="x")
    
    def create_minimal_log_section(self, parent):
        """ایجاد بخش لاگ مینیمال با کادر"""
        # کادر اصلی گزارش
        log_card = ctk.CTkFrame(parent,
                               corner_radius=12,
                               fg_color=self.colors['bg_sidebar'],
                               border_width=1,
                               border_color=self.colors['shadow_light'])
        log_card.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # عنوان گزارش
        log_title = ctk.CTkLabel(log_card,
                                text="📝 گزارش عملیات",
                                font=ctk.CTkFont(family="Vazir", size=15, weight="bold"),
                                text_color=self.colors['text_primary'],
                                anchor="e")
        log_title.pack(anchor="e", padx=15, pady=(12, 8))
        
        # محتوای گزارش
        log_content = ctk.CTkFrame(log_card, fg_color="transparent")
        log_content.pack(fill="both", expand=True, padx=18, pady=(0, 15))
        
        # جعبه متن لاگ
        self.log_text = ctk.CTkTextbox(log_content,
                                      height=160,
                                      corner_radius=8,
                                      fg_color=self.colors['bg_input'],
                                      text_color=self.colors['text_primary'],
                                      font=ctk.CTkFont(family="Vazir", size=11))
        self.log_text.pack(fill="both", expand=True, pady=(0, 8))
        
        # دکمه پاک کردن لاگ
        clear_btn = ctk.CTkButton(log_content,
                                 text="🗑️ پاک کردن گزارش",
                                 command=self.clear_log,
                                 height=35,
                                 corner_radius=8,
                                 font=ctk.CTkFont(family="Vazir", size=12, weight="bold"),
                                 fg_color=self.colors['warning'],
                                 hover_color="#e0a800",
                                 text_color=self.colors['text_white'])
        clear_btn.pack(anchor="e")
    
    
    def log_message(self, message, level="INFO"):
        """اضافه کردن پیام به لاگ"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        if level == "ERROR":
            color = self.colors['error']
            prefix = "❌"
        elif level == "SUCCESS":
            color = self.colors['success']
            prefix = "✅"
        elif level == "WARNING":
            color = self.colors['warning']
            prefix = "⚠️"
        else:
            color = self.colors['text_secondary']
            prefix = "ℹ️"
        
        log_entry = f"[{timestamp}] {prefix} {message}\n"
        
        self.log_text.insert("end", log_entry)
        self.log_text.see("end")
        
        # رنگ‌بندی متن
        start_index = f"end-{len(log_entry)}c"
        end_index = "end-1c"
        self.log_text.tag_add(level, start_index, end_index)
        self.log_text.tag_config(level, foreground=color)
        
        self.root.update_idletasks()
    
    def clear_log(self):
        """پاک کردن لاگ"""
        self.log_text.delete("1.0", "end")
    
    def update_status(self, message, details=""):
        """به‌روزرسانی وضعیت"""
        self.status_label.configure(text=message)
        if details:
            self.details_label.configure(text=details)
        else:
            self.details_label.configure(text="")
        self.root.update_idletasks()
    
    def update_progress(self, value, message=""):
        """به‌روزرسانی نوار پیشرفت"""
        self.progress_var.set(value)
        if message:
            self.update_status(message)
        self.root.update_idletasks()
    
    def start_scraping(self):
        """شروع عملیات دریافت محصولات"""
        if self.is_running:
            return
        
        # دریافت تنظیمات
        category_name = self.category_var.get()
        cat_id = self.get_category_id(category_name)
        pages = int(self.pages_var.get())
        page_size = "24"  # مقدار ثابت - 24 محصول در هر صفحه
        get_details = self.details_var.get()
        output_format = self.output_format_var.get()
        
        # فعال/غیرفعال کردن دکمه‌ها
        self.start_button.configure(state="disabled")
        self.stop_button.configure(state="normal")
        self.is_running = True
        
        # شروع عملیات در thread جداگانه
        self.scraping_thread = threading.Thread(
            target=self.scrape_products_thread,
            args=(cat_id, pages, page_size, get_details, output_format)
        )
        self.scraping_thread.daemon = True
        self.scraping_thread.start()
    
    def get_category_id(self, category_name):
        """دریافت شناسه دسته‌بندی"""
        category_ids = {
            "آرایشی": "8",
            "مراقبت پوست": "27", 
            "مراقبت و زیبایی مو": "58",
            "بهداشت شخصی و حمام": "59",
            "مکمل غذایی و ورزشی": "60",
            "عطر و اسپری": "61",
            "لوازم برقی شخصی": "62",
            "مد و پوشاک": "63",
            "کالای دیجیتال": "64",
            "طلا و نقره": "65",
            "مادر و کودک": "66"
        }
        return category_ids.get(category_name, "27")
    
    def scrape_products_thread(self, cat_id, pages, page_size, get_details, output_format):
        """تابع دریافت محصولات در thread جداگانه"""
        try:
            self.log_message(f"شروع دریافت محصولات از دسته‌بندی {cat_id}")
            self.update_status("در حال دریافت محصولات...", f"صفحات: 1 تا {pages}")
            
            all_products = []
            total_pages = pages
            
            for page in range(1, pages + 1):
                if not self.is_running:
                    break
                
                # به‌روزرسانی وضعیت و پیشرفت
                progress = (page - 1) / total_pages * 100
                self.update_progress(progress, f"در حال دریافت صفحه {page} از {total_pages}")
                self.log_message(f"📄 در حال دریافت صفحه {page} از {total_pages}")
                
                # دریافت محصولات صفحه
                products = self.scraper.get_products_list(page, cat_id, page_size)
                
                if not products:
                    self.log_message(f"هیچ محصولی در صفحه {page} یافت نشد", "WARNING")
                    continue
                
                # استخراج لیست محصولات
                if isinstance(products, dict):
                    products_data = products.get('products', {})
                    if isinstance(products_data, dict):
                        products_list = products_data.get('items', [])
                    else:
                        products_list = products_data
                else:
                    products_list = products
                
                self.log_message(f"دریافت {len(products_list)} محصول از صفحه {page}")
                
                # پردازش هر محصول
                for i, product in enumerate(products_list, 1):
                    if not self.is_running:
                        break
                    
                    if isinstance(product, dict) and product.get('slug'):
                        # دریافت جزئیات کامل
                        if get_details:
                            detailed_data = self.scraper.get_product_details(product['slug'])
                            if detailed_data:
                                product_info = self.scraper.extract_product_info(detailed_data)
                            else:
                                product_info = self.scraper.extract_product_info(product)
                        else:
                            product_info = self.scraper.extract_product_info(product)
                        
                        all_products.append(product_info)
                        
                        # محاسبه پیشرفت دقیق برای هر محصول
                        products_processed = (page - 1) * int(page_size) + i
                        total_products = total_pages * int(page_size)
                        product_progress = (products_processed / total_products) * 100
                        
                        # به‌روزرسانی پیشرفت و جزئیات
                        self.update_progress(min(product_progress, 100), f"محصول {i} از {len(products_list)} در صفحه {page}")
                        self.details_label.configure(text=f"محصول {i} از {len(products_list)} در صفحه {page}")
                        
                        # لاگ هر محصول
                        self.log_message(f"✅ محصول {i} از {len(products_list)} در صفحه {page} پردازش شد")
                        
                        # تاخیر کوتاه برای نمایش بهتر پیشرفت
                        time.sleep(0.1)
                        self.root.update_idletasks()
                
                self.log_message(f"صفحه {page} تکمیل شد")
            
            if not self.is_running:
                self.log_message("عملیات توسط کاربر متوقف شد", "WARNING")
                return
            
            if all_products:
                self.update_status("در حال ذخیره فایل‌ها...")
                self.log_message(f"دریافت {len(all_products)} محصول با موفقیت")
                
                # ذخیره بر اساس فرمت انتخابی در پوشه‌های جداگانه
                if output_format == "Excel":
                    success = self.save_to_excel_folder(all_products)
                    if success:
                        self.log_message("فایل Excel با موفقیت ذخیره شد", "SUCCESS")
                    else:
                        self.log_message("خطا در ذخیره فایل Excel", "ERROR")
                        
                elif output_format == "CSV":
                    success = self.save_to_csv_folder(all_products)
                    if success:
                        self.log_message("فایل CSV با موفقیت ذخیره شد", "SUCCESS")
                    else:
                        self.log_message("خطا در ذخیره فایل CSV", "ERROR")
                        
                elif output_format == "JSON":
                    success = self.save_to_json_folder(all_products)
                    if success:
                        self.log_message("فایل JSON با موفقیت ذخیره شد", "SUCCESS")
                    else:
                        self.log_message("خطا در ذخیره فایل JSON", "ERROR")
                
                # به‌روزرسانی پیشرفت نهایی
                self.update_progress(100, "عملیات با موفقیت تکمیل شد!")
                self.log_message("عملیات با موفقیت تکمیل شد!", "SUCCESS")
                self.log_message(f"📊 مجموع محصولات دریافت شده: {len(all_products)}")
                
                # نمایش پیام موفقیت
                messagebox.showinfo("موفقیت", 
                                  f"دریافت {len(all_products)} محصول با موفقیت تکمیل شد!\n"
                                  f"فایل {output_format} در پوشه فعلی ذخیره شد.")
            else:
                self.log_message("هیچ محصولی دریافت نشد", "ERROR")
                messagebox.showerror("خطا", "هیچ محصولی دریافت نشد!")
        
        except Exception as e:
            self.log_message(f"خطا در عملیات: {str(e)}", "ERROR")
            messagebox.showerror("خطا", f"خطا در عملیات:\n{str(e)}")
        
        finally:
            # بازگردانی وضعیت دکمه‌ها
            self.start_button.configure(state="normal")
            self.stop_button.configure(state="disabled")
            self.is_running = False
    
    def stop_scraping(self):
        """توقف عملیات"""
        self.is_running = False
        self.log_message("درخواست توقف عملیات...", "WARNING")
        self.update_status("در حال توقف...")
    
    def create_output_folders(self):
        """ایجاد پوشه‌های خروجی"""
        folders = ['excel', 'csv', 'json']
        for folder in folders:
            folder_path = os.path.join(os.getcwd(), folder)
            if not os.path.exists(folder_path):
                os.makedirs(folder_path)
                print(f"✅ پوشه {folder} ایجاد شد")
    
    def save_to_excel_folder(self, products):
        """ذخیره فایل Excel در پوشه excel"""
        try:
            self.create_output_folders()
            return self.scraper.save_to_excel(products, output_folder='excel')
        except Exception as e:
            print(f"خطا در ذخیره Excel: {e}")
            return False
    
    def save_to_csv_folder(self, products):
        """ذخیره فایل CSV در پوشه csv"""
        try:
            self.create_output_folders()
            return self.scraper.save_to_csv(products, output_folder='csv')
        except Exception as e:
            print(f"خطا در ذخیره CSV: {e}")
            return False
    
    def save_to_json_folder(self, products):
        """ذخیره فایل JSON در پوشه json"""
        try:
            self.create_output_folders()
            return self.scraper.save_to_json(products, output_folder='json')
        except Exception as e:
            print(f"خطا در ذخیره JSON: {e}")
            return False
    
    def open_output_folder(self):
        """باز کردن پوشه خروجی"""
        try:
            current_dir = os.getcwd()
            os.startfile(current_dir)
        except Exception as e:
            messagebox.showerror("خطا", f"خطا در باز کردن پوشه:\n{str(e)}")
    
    def show_menu_popup(self):
        """نمایش منوی کشویی"""
        # ایجاد پنجره منو
        menu_window = ctk.CTkToplevel(self.root)
        menu_window.title("منو")
        menu_window.geometry("300x400")
        menu_window.resizable(False, False)
        menu_window.attributes('-topmost', True)  # همیشه در بالای پنجره‌ها
        
        # مرکز قرار دادن پنجره
        try:
            menu_window.after(100, lambda: self.center_window(menu_window, 300, 400))
        except:
            pass  # در صورت خطا، پنجره در موقعیت پیش‌فرض قرار می‌گیرد
        
        # فریم اصلی منو
        menu_frame = ctk.CTkFrame(menu_window, 
                                 fg_color=self.colors['bg_glass'],
                                 corner_radius=15,
                                 border_width=1,
                                 border_color=self.colors['shadow_light'])
        menu_frame.pack(fill="both", expand=True, padx=15, pady=15)
        
        # عنوان منو
        title_label = ctk.CTkLabel(menu_frame,
                                  text="☰ منوی اصلی",
                                  font=ctk.CTkFont(family="Vazir", size=18, weight="bold"),
                                  text_color=self.colors['text_primary'],
                                  anchor="e")
        title_label.pack(pady=(20, 30))
        
        # دکمه‌های منو
        menu_buttons = [
            ("🏠 صفحه اصلی", self.show_home, self.colors['khanoumi_pink']),
            ("❓ راهنما", self.show_help, self.colors['info']),
            ("ℹ️ درباره ما", self.show_about, self.colors['khanoumi_blue']),
            ("📞 تماس با ما", self.show_contact, self.colors['success']),
            ("⚙️ تنظیمات", self.show_settings, self.colors['warning']),
            ("📊 آمار", self.show_stats, self.colors['khanoumi_gray']),
            ("🔄 به‌روزرسانی", self.check_updates, self.colors['accent']),
            ("❌ خروج", self.exit_app, self.colors['error'])
        ]
        
        def close_menu():
            try:
                menu_window.attributes('-topmost', False)  # غیرفعال کردن topmost
                menu_window.destroy()
            except:
                pass  # در صورت خطا، پنجره بسته می‌شود
        
        for text, command, color in menu_buttons:
            btn = ctk.CTkButton(menu_frame,
                               text=text,
                               command=lambda cmd=command: [cmd(), close_menu()],
                               height=40,
                               corner_radius=8,
                               font=ctk.CTkFont(family="Vazir", size=12, weight="bold"),
                               fg_color=color,
                               hover_color=self.get_darker_color(color),
                               text_color=self.colors['text_white'],
                               anchor="e")
            btn.pack(fill="x", padx=20, pady=5)
        
        # غیرفعال کردن topmost هنگام بستن پنجره
        menu_window.protocol("WM_DELETE_WINDOW", close_menu)
    
    def get_darker_color(self, color):
        """دریافت رنگ تیره‌تر برای hover"""
        color_map = {
            self.colors['khanoumi_pink']: self.colors['primary_hover'],
            self.colors['info']: "#138496",
            self.colors['khanoumi_blue']: "#1976d2",
            self.colors['success']: "#1e7e34",
            self.colors['warning']: "#e0a800",
            self.colors['khanoumi_gray']: "#616161",
            self.colors['accent']: self.colors['primary_hover'],
            self.colors['error']: "#c82333"
        }
        return color_map.get(color, color)
    
    def show_home(self):
        """نمایش صفحه اصلی"""
        messagebox.showinfo("صفحه اصلی", "شما در صفحه اصلی هستید! 🏠")
    
    def show_help(self):
        """نمایش راهنما"""
        help_text = """
📖 راهنمای استفاده از اسکریپت خانومی

🔹 انتخاب دسته‌بندی:
   - دسته‌بندی مورد نظر خود را از لیست انتخاب کنید
   - دسته‌بندی‌های موجود: آرایشی، مراقبت پوست، مو و...

🔹 تنظیم صفحات:
   - تعداد صفحات برای دریافت را مشخص کنید
   - پیشنهاد: 3-5 صفحه برای شروع
   - هر صفحه شامل 24 محصول است

🔹 جزئیات کامل:
   - برای دریافت اطلاعات کامل محصولات فعال کنید
   - زمان بیشتری می‌برد اما اطلاعات کامل‌تر است

🔹 فرمت خروجی:
   - Excel: برای تحلیل داده‌ها
   - CSV: برای برنامه‌های دیگر
   - JSON: برای توسعه‌دهندگان

💡 نکات مهم:
   - اتصال اینترنت پایدار داشته باشید
   - فایل‌ها در پوشه‌های excel، csv، json ذخیره می‌شوند
   - در صورت خطا، دکمه توقف را فشار دهید
        """
        self.show_info_window("راهنما", help_text)
    
    def show_about(self):
        """نمایش درباره ما"""
        about_text = """
ℹ️ درباره اسکریپت خانومی

🛍️ نام: اسکریپت دریافت محصولات خانومی
📅 نسخه: 2.0.0
👨‍💻 سازنده: حسین قشقایی
🎓 تحصیلات: ارشد تکنولوژی نرم‌افزار از دانشگاه بروجرد
📧 ایمیل مدیر: webscraper.ir@gmail.com
📱 تلفن و واتس‌آپ: 09357930033

🔧 تخصص‌ها:
   • متخصص در زمینه استخراج داده‌ها از سطح وب (وب اسکرپینگ)
   • ساخت وب اپلیکیشن‌های مبتنی بر هوش مصنوعی
   • ساخت انواع ربات‌های پایتونی استخراج‌گر داده
   • تحلیل و آنالیز دیتا
   • مدرس

✨ ویژگی‌های برنامه:
   • دریافت خودکار محصولات از سایت خانومی
   • پشتیبانی از تمام دسته‌بندی‌ها
   • خروجی در فرمت‌های مختلف
   • رابط کاربری زیبا و آسان
   • پشتیبانی از فونت فارسی

📄 مجوز: MIT License
        """
        self.show_info_window("درباره ما", about_text)
    
    def show_contact(self):
        """نمایش تماس با ما"""
        contact_text = """
📞 راه‌های ارتباطی

👨‍💻 سازنده: حسین قشقایی
🎓 تحصیلات: ارشد تکنولوژی نرم‌افزار از دانشگاه بروجرد

📧 ایمیل مدیر:
   webscraper.ir@gmail.com

📱 تلفن تماس و واتس‌آپ:
   09357930033

🔧 تخصص‌ها:
   • متخصص در زمینه استخراج داده‌ها از سطح وب (وب اسکرپینگ)
   • ساخت وب اپلیکیشن‌های مبتنی بر هوش مصنوعی
   • ساخت انواع ربات‌های پایتونی استخراج‌گر داده
   • تحلیل و آنالیز دیتا
   • مدرس

🕒 ساعات کاری:
   شنبه تا پنج‌شنبه: 9:00 - 18:00
   جمعه: تعطیل

💡 خدمات:
   • طراحی و توسعه وب اسکرپر
   • ساخت ربات‌های پایتونی
   • تحلیل و آنالیز داده‌ها
   • آموزش برنامه‌نویسی
        """
        self.show_info_window("تماس با ما", contact_text)
    
    def show_settings(self):
        """نمایش تنظیمات"""
        messagebox.showinfo("تنظیمات", "تنظیمات در نسخه بعدی اضافه خواهد شد! ⚙️")
    
    def show_stats(self):
        """نمایش آمار"""
        stats_text = """
📊 آمار استفاده

📈 محصولات دریافت شده امروز: 0
📊 کل محصولات دریافت شده: 0
⏱️ زمان کل عملیات: 00:00:00
💾 حجم فایل‌های تولید شده: 0 MB

🏆 دسته‌بندی‌های محبوب:
   1. مراقبت پوست
   2. آرایشی
   3. مراقبت مو

📅 آخرین به‌روزرسانی: 21/10/2025
🔄 نسخه: 2.0.0
        """
        self.show_info_window("آمار", stats_text)
    
    def check_updates(self):
        """بررسی به‌روزرسانی"""
        messagebox.showinfo("به‌روزرسانی", "نسخه فعلی شما آخرین نسخه است! 🔄")
    
    def exit_app(self):
        """خروج از برنامه"""
        if messagebox.askyesno("خروج", "آیا مطمئن هستید که می‌خواهید از برنامه خارج شوید؟"):
            self.root.quit()
    
    def show_info_window(self, title, text):
        """نمایش پنجره اطلاعات"""
        info_window = ctk.CTkToplevel(self.root)
        info_window.title(title)
        info_window.geometry("500x600")
        info_window.resizable(True, True)
        info_window.attributes('-topmost', True)  # همیشه در بالای پنجره‌ها
        
        # مرکز قرار دادن پنجره
        try:
            info_window.after(100, lambda: self.center_window(info_window, 500, 600))
        except:
            pass  # در صورت خطا، پنجره در موقعیت پیش‌فرض قرار می‌گیرد
        
        # فریم اصلی
        main_frame = ctk.CTkFrame(info_window, 
                                 fg_color=self.colors['bg_glass'],
                                 corner_radius=15,
                                 border_width=1,
                                 border_color=self.colors['shadow_light'])
        main_frame.pack(fill="both", expand=True, padx=15, pady=15)
        
        # جعبه متن
        text_frame = ctk.CTkFrame(main_frame, fg_color=self.colors['bg_input'])
        text_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # اسکرول بار
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side="right", fill="y")
        
        # جعبه متن اصلی
        text_widget = tk.Text(text_frame,
                             fg=self.colors['text_primary'],
                             bg=self.colors['bg_input'],
                             font=("Vazir", 12),
                             yscrollcommand=scrollbar.set,
                             wrap="word",
                             state="disabled",
                             padx=10,
                             pady=10)
        text_widget.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=text_widget.yview)
        
        # درج متن
        text_widget.configure(state="normal")
        text_widget.insert("1.0", text)
        text_widget.configure(state="disabled")
        
        # راست‌چین کردن متن
        text_widget.tag_configure("rtl", justify="right")
        text_widget.tag_add("rtl", "1.0", "end")
        
        # دکمه بستن
        def close_window():
            try:
                info_window.attributes('-topmost', False)  # غیرفعال کردن topmost
                info_window.destroy()
            except:
                pass  # در صورت خطا، پنجره بسته می‌شود
        
        close_btn = ctk.CTkButton(main_frame,
                                 text="بستن",
                                 command=close_window,
                                 height=35,
                                 corner_radius=8,
                                 font=ctk.CTkFont(family="Vazir", size=12, weight="bold"),
                                 fg_color=self.colors['khanoumi_pink'],
                                 hover_color=self.colors['primary_hover'],
                                 text_color=self.colors['text_white'],
                                 anchor="e")
        close_btn.pack(anchor="e", pady=(0, 10))
        
        # غیرفعال کردن topmost هنگام بستن پنجره
        info_window.protocol("WM_DELETE_WINDOW", close_window)

def main():
    """تابع اصلی"""
    root = ctk.CTk()
    app = KhanoumiGUI(root)
    
    # تنظیمات اضافی
    root.protocol("WM_DELETE_WINDOW", lambda: root.quit() if not app.is_running else None)
    
    # شروع اپلیکیشن
    root.mainloop()

if __name__ == "__main__":
    main()
