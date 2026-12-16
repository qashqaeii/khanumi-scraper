import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import os
from datetime import datetime
from khanoumi_excel import KhanoumiScraper

class KhanoumiGUI:
    def __init__(self, root):
        self.root = root
        self.setup_window()
        self.setup_styles()
        self.create_widgets()
        self.scraper = KhanoumiScraper()
        self.is_running = False
        
    def setup_window(self):
        """تنظیمات پنجره اصلی"""
        self.root.title("🛍️ اسکریپت دریافت محصولات خانومی")
        self.root.geometry("900x600")
        self.root.minsize(800, 550)
        self.root.configure(bg='#f8fafc')
        
        # مرکز قرار دادن پنجره
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (900 // 2)
        y = (self.root.winfo_screenheight() // 2) - (600 // 2)
        self.root.geometry(f"900x600+{x}+{y}")
        
        # آیکون پنجره
        try:
            self.root.iconbitmap('icon.ico')
        except:
            pass
    
    def setup_styles(self):
        """تنظیم استایل‌های رابط کاربری"""
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # رنگ‌های مینیمال و تمیز
        self.colors = {
            'primary': '#3b82f6',      # Blue
            'primary_dark': '#2563eb', # Blue Dark
            'secondary': '#6b7280',    # Gray
            'success': '#10b981',      # Green
            'danger': '#ef4444',       # Red
            'warning': '#f59e0b',      # Orange
            'info': '#06b6d4',         # Cyan
            'light': '#f8fafc',        # Light Gray
            'dark': '#1f2937',         # Dark Gray
            'white': '#ffffff',
            'gray_50': '#f9fafb',
            'gray_100': '#f3f4f6',
            'gray_200': '#e5e7eb',
            'gray_300': '#d1d5db',
            'gray_400': '#9ca3af',
            'gray_500': '#6b7280',
            'gray_600': '#4b5563',
            'gray_700': '#374151',
            'gray_800': '#1f2937',
            'gray_900': '#111827'
        }
        
        # تنظیم استایل‌های اصلی
        self.style.configure('Title.TLabel', 
                           font=('Segoe UI', 20, 'bold'),
                           foreground=self.colors['primary'],
                           background='white')
        
        self.style.configure('Subtitle.TLabel',
                           font=('Segoe UI', 12),
                           foreground=self.colors['gray_600'],
                           background='white')
        
        self.style.configure('Heading.TLabel',
                           font=('Segoe UI', 11, 'bold'),
                           foreground=self.colors['gray_700'],
                           background='white')
        
        self.style.configure('Info.TLabel',
                           font=('Segoe UI', 10),
                           foreground=self.colors['gray_600'],
                           background='white')
        
        self.style.configure('Success.TLabel',
                           font=('Segoe UI', 10, 'bold'),
                           foreground=self.colors['success'],
                           background='white')
        
        self.style.configure('Error.TLabel',
                           font=('Segoe UI', 10, 'bold'),
                           foreground=self.colors['danger'],
                           background='white')
        
        # استایل دکمه‌های مدرن
        self.style.configure('Primary.TButton',
                           font=('Segoe UI', 11, 'bold'),
                           padding=(25, 12),
                           relief='flat',
                           borderwidth=0)
        
        self.style.configure('Success.TButton',
                           font=('Segoe UI', 10, 'bold'),
                           padding=(20, 10),
                           relief='flat',
                           borderwidth=0)
        
        self.style.configure('Danger.TButton',
                           font=('Segoe UI', 10, 'bold'),
                           padding=(20, 10),
                           relief='flat',
                           borderwidth=0)
        
        self.style.configure('Secondary.TButton',
                           font=('Segoe UI', 10, 'bold'),
                           padding=(20, 10),
                           relief='flat',
                           borderwidth=0)
        
        # استایل فریم‌ها
        self.style.configure('Card.TFrame',
                           relief='flat',
                           borderwidth=1)
        
        self.style.configure('Card.TLabelFrame',
                           relief='flat',
                           borderwidth=1,
                           background='white')
        
        self.style.configure('Card.TLabelFrame.Label',
                           font=('Segoe UI', 12, 'bold'),
                           foreground=self.colors['gray_700'],
                           background='white')
        
        # استایل ورودی‌ها
        self.style.configure('Modern.TCombobox',
                           font=('Segoe UI', 10),
                           padding=(10, 8),
                           relief='flat',
                           borderwidth=1)
        
        self.style.configure('Modern.TSpinbox',
                           font=('Segoe UI', 10),
                           padding=(10, 8),
                           relief='flat',
                           borderwidth=1)
        
        self.style.configure('Modern.TCheckbutton',
                           font=('Segoe UI', 10),
                           background='white')
        
        # استایل نوار پیشرفت
        self.style.configure('Modern.Horizontal.TProgressbar',
                           background=self.colors['primary'],
                           troughcolor=self.colors['gray_200'],
                           borderwidth=0,
                           lightcolor=self.colors['primary'],
                           darkcolor=self.colors['primary'])
    
    def create_widgets(self):
        """ایجاد ویجت‌های رابط کاربری"""
        # فریم اصلی
        main_frame = tk.Frame(self.root, bg=self.colors['light'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # عنوان اصلی
        title_label = tk.Label(main_frame, 
                              text="🛍️ اسکریپت دریافت محصولات خانومی",
                              font=('Segoe UI', 18, 'bold'),
                              fg=self.colors['primary'],
                              bg=self.colors['light'])
        title_label.pack(pady=(0, 0))
        tk.Frame(main_frame, height=20, bg=self.colors['light']).pack()
        
        # فریم تنظیمات
        settings_frame = tk.Frame(main_frame, bg=self.colors['white'], relief='flat', bd=1)
        settings_frame.pack(fill=tk.X, pady=(0, 0))
        tk.Frame(main_frame, height=15, bg=self.colors['light']).pack()
        
        # عنوان تنظیمات
        settings_title = tk.Label(settings_frame,
                                 text="تنظیمات",
                                 font=('Segoe UI', 14, 'bold'),
                                 fg=self.colors['gray_700'],
                                 bg=self.colors['white'])
        settings_title.pack(anchor=tk.W, padx=15, pady=(15, 0))
        tk.Frame(settings_frame, height=10, bg=self.colors['white']).pack()
        
        # محتوای تنظیمات
        settings_content = tk.Frame(settings_frame, bg=self.colors['white'], padx=15)
        settings_content.pack(fill=tk.X, pady=(0, 0))
        tk.Frame(settings_frame, height=15, bg=self.colors['white']).pack()
        
        # ردیف اول - دسته‌بندی
        row1 = tk.Frame(settings_content, bg=self.colors['white'])
        row1.pack(fill=tk.X, pady=(0, 0))
        tk.Frame(settings_content, height=10, bg=self.colors['white']).pack()
        
        tk.Label(row1, 
                text="دسته‌بندی:",
                font=('Segoe UI', 10, 'bold'),
                fg=self.colors['gray_700'],
                bg=self.colors['white']).pack(side=tk.LEFT, padx=(0, 10))
        
        self.category_var = tk.StringVar(value="مراقبت پوست")
        self.category_combo = ttk.Combobox(row1, 
                                         textvariable=self.category_var,
                                         values=["آرایشی", "مراقبت پوست", "مراقبت و زیبایی مو", 
                                                "بهداشت شخصی و حمام", "مکمل غذایی و ورزشی",
                                                "عطر و اسپری", "لوازم برقی شخصی", "مد و پوشاک",
                                                "کالای دیجیتال", "طلا و نقره", "مادر و کودک"],
                                         state="readonly",
                                         width=25)
        self.category_combo.pack(side=tk.LEFT, padx=(0, 30))
        
        # تعداد صفحات
        tk.Label(row1,
                text="صفحات:",
                font=('Segoe UI', 10, 'bold'),
                fg=self.colors['gray_700'],
                bg=self.colors['white']).pack(side=tk.LEFT, padx=(0, 10))
        
        self.pages_var = tk.StringVar(value="3")
        ttk.Spinbox(row1, 
                   from_=1, to=50, 
                   textvariable=self.pages_var,
                   width=8).pack(side=tk.LEFT, padx=(0, 20))
        
        # محصولات در هر صفحه
        tk.Label(row1,
                text="در هر صفحه:",
                font=('Segoe UI', 10, 'bold'),
                fg=self.colors['gray_700'],
                bg=self.colors['white']).pack(side=tk.LEFT, padx=(0, 10))
        
        self.page_size_var = tk.StringVar(value="24")
        ttk.Combobox(row1,
                    textvariable=self.page_size_var,
                    values=["12", "24", "48", "96"],
                    state="readonly",
                    width=8).pack(side=tk.LEFT)
        
        # ردیف دوم - گزینه‌های اضافی
        row2 = tk.Frame(settings_content, bg=self.colors['white'])
        row2.pack(fill=tk.X, pady=(0, 0))
        tk.Frame(settings_content, height=10, bg=self.colors['white']).pack()
        
        # دریافت جزئیات کامل
        self.details_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(row2,
                       text="دریافت جزئیات کامل",
                       variable=self.details_var).pack(side=tk.LEFT, padx=(0, 30))
        
        # فرمت خروجی
        tk.Label(row2,
                text="فرمت خروجی:",
                font=('Segoe UI', 10, 'bold'),
                fg=self.colors['gray_700'],
                bg=self.colors['white']).pack(side=tk.LEFT, padx=(0, 10))
        
        self.output_format_var = tk.StringVar(value="Excel")
        format_combo = ttk.Combobox(row2,
                                   textvariable=self.output_format_var,
                                   values=["Excel", "CSV", "JSON"],
                                   state="readonly",
                                   width=10)
        format_combo.pack(side=tk.LEFT)
        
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
        buttons_frame = tk.Frame(main_frame, bg=self.colors['light'])
        buttons_frame.pack(fill=tk.X, pady=(0, 0))
        tk.Frame(main_frame, height=15, bg=self.colors['light']).pack()
        
        # دکمه‌های کنترلی
        controls_frame = tk.Frame(buttons_frame, bg=self.colors['light'])
        controls_frame.pack(anchor=tk.CENTER)
        
        # دکمه شروع
        self.start_button = tk.Button(controls_frame,
                                     text="🚀 شروع دریافت",
                                     command=self.start_scraping,
                                     font=('Segoe UI', 11, 'bold'),
                                     fg='white',
                                     bg=self.colors['primary'],
                                     relief='flat',
                                     bd=0,
                                     padx=25,
                                     pady=10,
                                     cursor='hand2')
        self.start_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # دکمه توقف
        self.stop_button = tk.Button(controls_frame,
                                    text="⏹️ توقف",
                                    command=self.stop_scraping,
                                    font=('Segoe UI', 11, 'bold'),
                                    fg='white',
                                    bg=self.colors['danger'],
                                    relief='flat',
                                    bd=0,
                                    padx=25,
                                    pady=10,
                                    state='disabled',
                                    cursor='hand2')
        self.stop_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # دکمه باز کردن پوشه
        open_folder_btn = tk.Button(controls_frame,
                                   text="📁 پوشه خروجی",
                                   command=self.open_output_folder,
                                   font=('Segoe UI', 11, 'bold'),
                                   fg='white',
                                   bg=self.colors['success'],
                                   relief='flat',
                                   bd=0,
                                   padx=25,
                                   pady=10,
                                   cursor='hand2')
        open_folder_btn.pack(side=tk.LEFT)
        
        # فریم وضعیت
        status_frame = tk.Frame(main_frame, bg=self.colors['white'], relief='flat', bd=1)
        status_frame.pack(fill=tk.X, pady=(0, 0))
        tk.Frame(main_frame, height=15, bg=self.colors['light']).pack()
        
        # محتوای وضعیت
        status_content = tk.Frame(status_frame, bg=self.colors['white'], padx=15, pady=10)
        status_content.pack(fill=tk.X)
        
        # نوار پیشرفت
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(status_content,
                                          variable=self.progress_var,
                                          maximum=100,
                                          style='Modern.Horizontal.TProgressbar')
        self.progress_bar.pack(fill=tk.X, pady=(0, 0))
        tk.Frame(status_content, height=8, bg=self.colors['white']).pack()
        
        # برچسب وضعیت
        self.status_label = tk.Label(status_content,
                                    text="آماده برای شروع...",
                                    font=('Segoe UI', 10),
                                    fg=self.colors['gray_600'],
                                    bg=self.colors['white'])
        self.status_label.pack(anchor=tk.W, pady=(0, 0))
        tk.Frame(status_content, height=3, bg=self.colors['white']).pack()
        
        # برچسب جزئیات
        self.details_label = tk.Label(status_content,
                                     text="",
                                     font=('Segoe UI', 9),
                                     fg=self.colors['gray_500'],
                                     bg=self.colors['white'])
        self.details_label.pack(anchor=tk.W)
        
        # فریم لاگ
        log_frame = tk.Frame(main_frame, bg=self.colors['white'], relief='flat', bd=1)
        log_frame.pack(fill=tk.BOTH, expand=True)
        
        # عنوان لاگ
        log_title = tk.Label(log_frame,
                            text="گزارش عملیات",
                            font=('Segoe UI', 12, 'bold'),
                            fg=self.colors['gray_700'],
                            bg=self.colors['white'])
        log_title.pack(anchor=tk.W, padx=15, pady=(10, 0))
        tk.Frame(log_frame, height=5, bg=self.colors['white']).pack()
        
        # محتوای لاگ
        log_content = tk.Frame(log_frame, bg=self.colors['white'])
        log_content.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 0))
        tk.Frame(log_frame, height=10, bg=self.colors['white']).pack()
        
        # جعبه متن لاگ
        self.log_text = tk.Text(log_content,
                               height=6,
                               wrap=tk.WORD,
                               font=('Consolas', 9),
                               bg=self.colors['gray_50'],
                               fg=self.colors['gray_700'],
                               relief='flat',
                               bd=1,
                               padx=8,
                               pady=8)
        
        # اسکرول بار برای لاگ
        log_scrollbar = ttk.Scrollbar(log_content,
                                     orient=tk.VERTICAL,
                                     command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=log_scrollbar.set)
        
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        log_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # دکمه پاک کردن لاگ
        clear_log_btn = tk.Button(log_content,
                                 text="🗑️ پاک کردن",
                                 command=self.clear_log,
                                 font=('Segoe UI', 9, 'bold'),
                                 fg='white',
                                 bg=self.colors['warning'],
                                 relief='flat',
                                 bd=0,
                                 padx=12,
                                 pady=6,
                                 cursor='hand2')
        clear_log_btn.pack(anchor=tk.W, pady=(8, 0))
    
    def log_message(self, message, level="INFO"):
        """اضافه کردن پیام به لاگ"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        if level == "ERROR":
            color = self.colors['danger']
            prefix = "❌"
        elif level == "SUCCESS":
            color = self.colors['success']
            prefix = "✅"
        elif level == "WARNING":
            color = self.colors['warning']
            prefix = "⚠️"
        else:
            color = self.colors['gray_600']
            prefix = "ℹ️"
        
        log_entry = f"[{timestamp}] {prefix} {message}\n"
        
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)
        
        # رنگ‌بندی متن
        start_index = self.log_text.index(tk.END + "-2l")
        end_index = self.log_text.index(tk.END + "-1l")
        self.log_text.tag_add(level, start_index, end_index)
        self.log_text.tag_config(level, foreground=color)
        
        self.root.update_idletasks()
    
    def clear_log(self):
        """پاک کردن لاگ"""
        self.log_text.delete(1.0, tk.END)
    
    def update_status(self, message, details=""):
        """به‌روزرسانی وضعیت"""
        self.status_label.config(text=message)
        if details:
            self.details_label.config(text=details)
        else:
            self.details_label.config(text="")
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
        self.start_button.config(state='disabled')
        self.stop_button.config(state='normal')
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
                        self.details_label.config(text=f"محصول {i} از {len(products_list)} در صفحه {page}")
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
            self.start_button.config(state='normal')
            self.stop_button.config(state='disabled')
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
    root = tk.Tk()
    app = KhanoumiGUI(root)
    
    # تنظیمات اضافی
    root.protocol("WM_DELETE_WINDOW", lambda: root.quit() if not app.is_running else None)
    
    # شروع اپلیکیشن
    root.mainloop()

if __name__ == "__main__":
    main()
