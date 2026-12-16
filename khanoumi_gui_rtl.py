import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, filedialog, font
import threading
import os
from datetime import datetime
from khanoumi_excel import KhanoumiScraper

# تنظیمات CustomTkinter
ctk.set_appearance_mode("light")  # حالت روشن
ctk.set_default_color_theme("blue")  # تم آبی

class KhanoumiGUI:
    def __init__(self, root):
        self.root = root
        self.setup_fonts()
        self.setup_window()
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
            self.vazir_font = font.Font(family="Vazir", size=12, file=vazir_path)
            self.vazir_bold_font = font.Font(family="Vazir", size=12, weight="bold", file=vazir_bold_path)
            self.vazir_large_font = font.Font(family="Vazir", size=16, weight="bold", file=vazir_bold_path)
            self.vazir_title_font = font.Font(family="Vazir", size=20, weight="bold", file=vazir_bold_path)
            
            print("✅ فونت وزیر از پوشه محلی با موفقیت بارگذاری شد")
            
        except Exception as e:
            print(f"❌ خطا در بارگذاری فونت وزیر: {e}")
            print("💡 در حال استفاده از فونت پیش‌فرض سیستم...")
            
            # استفاده از فونت پیش‌فرض در صورت خطا
            try:
                self.vazir_font = font.Font(family="Tahoma", size=12)
                self.vazir_bold_font = font.Font(family="Tahoma", size=12, weight="bold")
                self.vazir_large_font = font.Font(family="Tahoma", size=16, weight="bold")
                self.vazir_title_font = font.Font(family="Tahoma", size=20, weight="bold")
                print("✅ فونت Tahoma به عنوان جایگزین استفاده شد")
            except:
                self.vazir_font = None
                self.vazir_bold_font = None
                self.vazir_large_font = None
                self.vazir_title_font = None
                print("❌ خطا در بارگذاری فونت‌های جایگزین")
    
    def setup_window(self):
        """تنظیمات پنجره اصلی"""
        self.root.title("🛍️ اسکریپت دریافت محصولات خانومی")
        self.root.geometry("1000x700")
        self.root.minsize(900, 600)
        
        # مرکز قرار دادن پنجره
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (1000 // 2)
        y = (self.root.winfo_screenheight() // 2) - (700 // 2)
        self.root.geometry(f"1000x700+{x}+{y}")
    
    def create_widgets(self):
        """ایجاد ویجت‌های رابط کاربری"""
        # فریم اصلی
        main_frame = ctk.CTkFrame(self.root, corner_radius=0)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # هدر
        header_frame = ctk.CTkFrame(main_frame, height=100, corner_radius=15)
        header_frame.pack(fill="x", pady=(0, 20))
        header_frame.pack_propagate(False)
        
        # عنوان اصلی
        title_label = ctk.CTkLabel(header_frame,
                                  text="🛍️ اسکریپت دریافت محصولات خانومی",
                                  font=ctk.CTkFont(family="Vazir", size=20, weight="bold"),
                                  text_color=("#1f2937", "#f9fafb"))
        title_label.pack(pady=20)
        
        # زیرعنوان
        subtitle_label = ctk.CTkLabel(header_frame,
                                     text="ابزار حرفه‌ای برای دریافت و ذخیره اطلاعات محصولات",
                                     font=ctk.CTkFont(family="Vazir", size=14),
                                     text_color=("#6b7280", "#d1d5db"))
        subtitle_label.pack()
        
        # فریم تنظیمات
        settings_frame = ctk.CTkFrame(main_frame, corner_radius=15)
        settings_frame.pack(fill="x", pady=(0, 20))
        
        # عنوان تنظیمات
        settings_title = ctk.CTkLabel(settings_frame,
                                     text="⚙️ تنظیمات",
                                     font=ctk.CTkFont(family="Vazir", size=18, weight="bold"),
                                     text_color=("#1f2937", "#f9fafb"))
        settings_title.pack(pady=(20, 10))
        
        # محتوای تنظیمات
        settings_content = ctk.CTkFrame(settings_frame, fg_color="transparent")
        settings_content.pack(fill="x", padx=20, pady=(0, 20))
        
        # ردیف اول - دسته‌بندی
        row1 = ctk.CTkFrame(settings_content, fg_color="transparent")
        row1.pack(fill="x", pady=(0, 15))
        
        # دسته‌بندی
        category_label = ctk.CTkLabel(row1,
                                     text="دسته‌بندی محصولات:",
                                     font=ctk.CTkFont(family="Vazir", size=14, weight="bold"),
                                     text_color=("#374151", "#d1d5db"))
        category_label.pack(side="left", padx=(0, 15))
        
        self.category_var = ctk.StringVar(value="مراقبت پوست")
        self.category_combo = ctk.CTkComboBox(row1,
                                            values=["آرایشی", "مراقبت پوست", "مراقبت و زیبایی مو", 
                                                   "بهداشت شخصی و حمام", "مکمل غذایی و ورزشی",
                                                   "عطر و اسپری", "لوازم برقی شخصی", "مد و پوشاک",
                                                   "کالای دیجیتال", "طلا و نقره", "مادر و کودک"],
                                            variable=self.category_var,
                                            width=200,
                                            height=35,
                                            corner_radius=8,
                                            font=ctk.CTkFont(family="Vazir", size=12))
        self.category_combo.pack(side="left", padx=(0, 30))
        
        # تعداد صفحات
        pages_label = ctk.CTkLabel(row1,
                                  text="تعداد صفحات:",
                                  font=ctk.CTkFont(family="Vazir", size=14, weight="bold"),
                                  text_color=("#374151", "#d1d5db"))
        pages_label.pack(side="left", padx=(0, 15))
        
        self.pages_var = ctk.StringVar(value="3")
        self.pages_spinbox = ctk.CTkEntry(row1,
                                         textvariable=self.pages_var,
                                         width=80,
                                         height=35,
                                         corner_radius=8,
                                         font=ctk.CTkFont(family="Vazir", size=12),
                                         placeholder_text="3")
        self.pages_spinbox.pack(side="left", padx=(0, 30))
        
        # محصولات در هر صفحه
        page_size_label = ctk.CTkLabel(row1,
                                      text="در هر صفحه:",
                                      font=ctk.CTkFont(family="Vazir", size=14, weight="bold"),
                                      text_color=("#374151", "#d1d5db"))
        page_size_label.pack(side="left", padx=(0, 15))
        
        self.page_size_var = ctk.StringVar(value="24")
        self.page_size_combo = ctk.CTkComboBox(row1,
                                              values=["12", "24", "48", "96"],
                                              variable=self.page_size_var,
                                              width=80,
                                              height=35,
                                              corner_radius=8,
                                              font=ctk.CTkFont(family="Vazir", size=12))
        self.page_size_combo.pack(side="left")
        
        # ردیف دوم - گزینه‌های اضافی
        row2 = ctk.CTkFrame(settings_content, fg_color="transparent")
        row2.pack(fill="x", pady=(0, 15))
        
        # دریافت جزئیات کامل
        self.details_var = ctk.BooleanVar(value=True)
        details_check = ctk.CTkCheckBox(row2,
                                       text="دریافت جزئیات کامل محصولات",
                                       variable=self.details_var,
                                       font=ctk.CTkFont(family="Vazir", size=12),
                                       text_color=("#374151", "#d1d5db"))
        details_check.pack(side="left", padx=(0, 30))
        
        # فرمت خروجی
        format_label = ctk.CTkLabel(row2,
                                   text="فرمت خروجی:",
                                   font=ctk.CTkFont(family="Vazir", size=14, weight="bold"),
                                   text_color=("#374151", "#d1d5db"))
        format_label.pack(side="left", padx=(0, 15))
        
        self.output_format_var = ctk.StringVar(value="Excel")
        format_combo = ctk.CTkComboBox(row2,
                                      values=["Excel", "CSV", "JSON"],
                                      variable=self.output_format_var,
                                      width=100,
                                      height=35,
                                      corner_radius=8,
                                      font=ctk.CTkFont(family="Vazir", size=12))
        format_combo.pack(side="left")
        
        # دسته‌بندی ID
        self.category_ids = {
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
        
        # فریم دکمه‌ها
        buttons_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        buttons_frame.pack(fill="x", pady=(0, 20))
        
        # دکمه‌های کنترلی
        controls_frame = ctk.CTkFrame(buttons_frame, fg_color="transparent")
        controls_frame.pack(anchor="center")
        
        # دکمه شروع
        self.start_button = ctk.CTkButton(controls_frame,
                                         text="🚀 شروع دریافت محصولات",
                                         command=self.start_scraping,
                                         width=200,
                                         height=45,
                                         corner_radius=12,
                                         font=ctk.CTkFont(family="Vazir", size=14, weight="bold"),
                                         fg_color=("#3b82f6", "#1d4ed8"),
                                         hover_color=("#2563eb", "#1e40af"))
        self.start_button.pack(side="left", padx=(0, 15))
        
        # دکمه توقف
        self.stop_button = ctk.CTkButton(controls_frame,
                                        text="⏹️ توقف",
                                        command=self.stop_scraping,
                                        width=120,
                                        height=45,
                                        corner_radius=12,
                                        font=ctk.CTkFont(family="Vazir", size=14, weight="bold"),
                                        fg_color=("#ef4444", "#dc2626"),
                                        hover_color=("#dc2626", "#b91c1c"),
                                        state="disabled")
        self.stop_button.pack(side="left", padx=(0, 15))
        
        # دکمه باز کردن پوشه
        open_folder_btn = ctk.CTkButton(controls_frame,
                                       text="📁 پوشه خروجی",
                                       command=self.open_output_folder,
                                       width=150,
                                       height=45,
                                       corner_radius=12,
                                       font=ctk.CTkFont(family="Vazir", size=14, weight="bold"),
                                       fg_color=("#10b981", "#059669"),
                                       hover_color=("#059669", "#047857"))
        open_folder_btn.pack(side="left")
        
        # فریم وضعیت
        status_frame = ctk.CTkFrame(main_frame, corner_radius=15)
        status_frame.pack(fill="x", pady=(0, 20))
        
        # عنوان وضعیت
        status_title = ctk.CTkLabel(status_frame,
                                   text="📊 وضعیت عملیات",
                                   font=ctk.CTkFont(family="Vazir", size=16, weight="bold"),
                                   text_color=("#1f2937", "#f9fafb"))
        status_title.pack(pady=(15, 10))
        
        # محتوای وضعیت
        status_content = ctk.CTkFrame(status_frame, fg_color="transparent")
        status_content.pack(fill="x", padx=20, pady=(0, 15))
        
        # نوار پیشرفت
        self.progress_var = ctk.DoubleVar()
        self.progress_bar = ctk.CTkProgressBar(status_content,
                                             variable=self.progress_var,
                                             width=400,
                                             height=20,
                                             corner_radius=10,
                                             progress_color=("#3b82f6", "#1d4ed8"))
        self.progress_bar.pack(pady=(0, 15))
        
        # برچسب وضعیت
        self.status_label = ctk.CTkLabel(status_content,
                                        text="آماده برای شروع...",
                                        font=ctk.CTkFont(family="Vazir", size=12),
                                        text_color=("#6b7280", "#9ca3af"))
        self.status_label.pack(pady=(0, 5))
        
        # برچسب جزئیات
        self.details_label = ctk.CTkLabel(status_content,
                                         text="",
                                         font=ctk.CTkFont(family="Vazir", size=11),
                                         text_color=("#9ca3af", "#6b7280"))
        self.details_label.pack()
        
        # فریم لاگ
        log_frame = ctk.CTkFrame(main_frame, corner_radius=15)
        log_frame.pack(fill="both", expand=True)
        
        # عنوان لاگ
        log_title = ctk.CTkLabel(log_frame,
                                text="📝 گزارش عملیات",
                                font=ctk.CTkFont(family="Vazir", size=16, weight="bold"),
                                text_color=("#1f2937", "#f9fafb"))
        log_title.pack(pady=(15, 10))
        
        # محتوای لاگ
        log_content = ctk.CTkFrame(log_frame, fg_color="transparent")
        log_content.pack(fill="both", expand=True, padx=20, pady=(0, 15))
        
        # جعبه متن لاگ
        self.log_text = ctk.CTkTextbox(log_content,
                                      height=150,
                                      corner_radius=10,
                                      font=ctk.CTkFont(family="Vazir", size=11),
                                      text_color=("#374151", "#d1d5db"),
                                      fg_color=("#f9fafb", "#1f2937"))
        self.log_text.pack(fill="both", expand=True, pady=(0, 10))
        
        # دکمه پاک کردن لاگ
        clear_log_btn = ctk.CTkButton(log_content,
                                     text="🗑️ پاک کردن لاگ",
                                     command=self.clear_log,
                                     width=120,
                                     height=35,
                                     corner_radius=8,
                                     font=ctk.CTkFont(family="Vazir", size=12, weight="bold"),
                                     fg_color=("#f59e0b", "#d97706"),
                                     hover_color=("#d97706", "#b45309"))
        clear_log_btn.pack(anchor="w")
    
    def log_message(self, message, level="INFO"):
        """اضافه کردن پیام به لاگ"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        if level == "ERROR":
            color = "#ef4444"
            prefix = "❌"
        elif level == "SUCCESS":
            color = "#10b981"
            prefix = "✅"
        elif level == "WARNING":
            color = "#f59e0b"
            prefix = "⚠️"
        else:
            color = "#6b7280"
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
        cat_id = self.category_ids.get(category_name, "27")
        pages = int(self.pages_var.get())
        page_size = self.page_size_var.get()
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
                
                # به‌روزرسانی وضعیت
                progress = (page - 1) / total_pages * 100
                self.update_progress(progress, f"در حال دریافت صفحه {page} از {total_pages}")
                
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
                        
                        # به‌روزرسانی جزئیات
                        self.details_label.configure(text=f"محصول {i} از {len(products_list)} در صفحه {page}")
                        self.root.update_idletasks()
                
                self.log_message(f"صفحه {page} تکمیل شد")
            
            if not self.is_running:
                self.log_message("عملیات توسط کاربر متوقف شد", "WARNING")
                return
            
            if all_products:
                self.update_status("در حال ذخیره فایل‌ها...")
                self.log_message(f"دریافت {len(all_products)} محصول با موفقیت")
                
                # ذخیره بر اساس فرمت انتخابی
                if output_format == "Excel":
                    success = self.scraper.save_to_excel(all_products)
                    if success:
                        self.log_message("فایل Excel با موفقیت ذخیره شد", "SUCCESS")
                    else:
                        self.log_message("خطا در ذخیره فایل Excel", "ERROR")
                        
                elif output_format == "CSV":
                    success = self.scraper.save_to_csv(all_products)
                    if success:
                        self.log_message("فایل CSV با موفقیت ذخیره شد", "SUCCESS")
                    else:
                        self.log_message("خطا در ذخیره فایل CSV", "ERROR")
                        
                elif output_format == "JSON":
                    success = self.scraper.save_to_json(all_products)
                    if success:
                        self.log_message("فایل JSON با موفقیت ذخیره شد", "SUCCESS")
                    else:
                        self.log_message("خطا در ذخیره فایل JSON", "ERROR")
                
                self.update_progress(100, "عملیات با موفقیت تکمیل شد!")
                self.log_message("عملیات با موفقیت تکمیل شد!", "SUCCESS")
                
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
    
    def open_output_folder(self):
        """باز کردن پوشه خروجی"""
        try:
            current_dir = os.getcwd()
            os.startfile(current_dir)
        except Exception as e:
            messagebox.showerror("خطا", f"خطا در باز کردن پوشه:\n{str(e)}")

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
