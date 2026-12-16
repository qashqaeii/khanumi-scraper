import requests
import json
import pandas as pd
import time
import re
from datetime import datetime

class KhanoumiScraper:
    """
    کلاس جامع برای دریافت اطلاعات محصولات خانومی و تولید فایل اکسل
    """
    
    def __init__(self):
        self.base_url = "https://www.khanoumi.com/api/ntl/v1"
        self.session = requests.Session()
        self.setup_headers()
    
    def setup_headers(self):
        """تنظیم هدرهای درخواست"""
        self.headers = {
            'accept': '*/*',
            'accept-language': 'en-US,en;q=0.9,fa;q=0.8',
            'baggage': 'sentry-environment=production,sentry-release=toad%404.128.2,sentry-public_key=dcc23665cd2c7570508b32c4cc92bd51,sentry-trace_id=e17425f625b9472c933d7e590e171a16,sentry-sample_rate=0.001,sentry-sampled=false',
            'cache-control': 'max-age=0',
            'priority': 'u=1, i',
            'sec-ch-ua': '"Google Chrome";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            'sentry-trace': 'e17425f625b9472c933d7e590e171a16-ac09dc6efc227538-0',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
        }
    
    def clean_html(self, html_text):
        """
        حذف تگ‌های HTML از متن
        """
        if not html_text:
            return ''
        
        # حذف تگ‌های HTML
        clean_text = re.sub(r'<[^>]+>', '', html_text)
        
        # حذف کاراکترهای اضافی
        clean_text = clean_text.replace('&nbsp;', ' ')
        clean_text = clean_text.replace('&zwnj;', '')
        clean_text = clean_text.replace('&amp;', '&')
        clean_text = clean_text.replace('&lt;', '<')
        clean_text = clean_text.replace('&gt;', '>')
        clean_text = clean_text.replace('&quot;', '"')
        
        # حذف فاصله‌های اضافی
        clean_text = re.sub(r'\s+', ' ', clean_text)
        clean_text = clean_text.strip()
        
        return clean_text
    
    def get_products_list(self, page_number=1, cat_id='27', page_size='24'):
        """
        دریافت لیست محصولات از یک صفحه
        """
        params = {
            'page_number': str(page_number),
            'cat_id': str(cat_id),
            'analytics_tag': 'CategoryPLP',
            'ut': '1cbaf37b-f189-46f6-b9d8-f12a64e29bae',
            'page_size': str(page_size),
        }
        
        headers = self.headers.copy()
        headers['referer'] = f'https://www.khanoumi.com/categories/skincare?page_number={page_number}'
        
        try:
            print(f"📄 در حال دریافت صفحه {page_number}...")
            response = self.session.get(
                f'{self.base_url}/products',
                params=params,
                headers=headers,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                products = data.get('data', {})
                products_data = products.get('products', {})
                if isinstance(products_data, dict):
                    items_count = len(products_data.get('items', []))
                else:
                    items_count = len(products_data)
                print(f"✅ {items_count} محصول از صفحه {page_number} دریافت شد")
                return products
            else:
                print(f"❌ خطا در دریافت صفحه {page_number}: {response.status_code}")
                return []
                
        except Exception as e:
            print(f"❌ خطا در دریافت صفحه {page_number}: {e}")
            return []
    
    def get_product_details(self, product_slug):
        """
        دریافت جزئیات یک محصول خاص
        """
        headers = self.headers.copy()
        headers['referer'] = f'https://www.khanoumi.com/products/{product_slug}'
        
        try:
            response = self.session.get(
                f'{self.base_url}/products/slug/{product_slug}',
                headers=headers,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                # بازگرداندن کل data به جای فقط product
                return data.get('data', {})
            else:
                print(f"❌ خطا در دریافت جزئیات محصول {product_slug}: {response.status_code}")
                return {}
                
        except Exception as e:
            print(f"❌ خطا در دریافت جزئیات محصول {product_slug}: {e}")
            return {}
    
    def extract_product_info(self, product):
        """
        استخراج اطلاعات کامل از محصول
        """
        try:
            # اطلاعات اصلی
            name_fa = product.get('nameFa', 'نامشخص')
            name_en = product.get('nameEn', 'نامشخص')
            slug = product.get('slug', 'نامشخص')
            product_id = product.get('id', 'نامشخص')
            
            # قیمت (ساختار جدید)
            effective_price = product.get('effectivePrice', 0)
            base_price = product.get('basePrice', 0)
            discount_price = product.get('discountPrice', 0)
            discount_percent = product.get('discountPercent', 0)
            sales_price = product.get('salesPrice', 0)
            
            # موجودی و وضعیت
            has_stock = product.get('hasStock', False)
            is_salable = product.get('isSalable', False)
            is_published = product.get('isPublished', False)
            is_discontinued = product.get('isDiscontinued', False)
            stock_status = 'موجود' if has_stock and is_salable else 'ناموجود'
            
            # امتیاز و نظرات
            rate = product.get('rate', 0)
            rates_count = product.get('ratesCount', 0)
            comments_count = product.get('commentsCount', 0)
            wishlist_count = product.get('addedToWishListCount', 0)
            
            # برند
            brand_info = product.get('brand', {})
            brand_name = brand_info.get('nameFa', 'نامشخص')
            brand_name_en = brand_info.get('nameEn', 'نامشخص')
            brand_slug = brand_info.get('slug', 'نامشخص')
            brand_id = brand_info.get('id', 'نامشخص')
            brand_consideration = brand_info.get('consideration', '')
            
            # دسته‌بندی (breadcrumb)
            breadcrumb = product.get('breadcrumb', [])
            category_name = breadcrumb[-1].get('nameFa', 'نامشخص') if breadcrumb else 'نامشخص'
            category_id = breadcrumb[-1].get('id', 'نامشخص') if breadcrumb else 'نامشخص'
            full_category_path = ' > '.join([cat.get('nameFa', '') for cat in breadcrumb])
            
            # تصاویر
            main_image = product.get('imageUrl', '') or product.get('mainImageUrl', '')
            images = product.get('images', []) or []
            image_count = len(images)
            all_images = [img.get('imageUrl', '') for img in images if img]
            images_text = ' | '.join(all_images[:5])  # 5 تصویر اول
            
            # ویدیوها
            videos = product.get('videos', []) or []
            video_count = len(videos)
            
            # وزن و ابعاد
            weight_info = product.get('weight', {})
            weight_value = weight_info.get('value', 'نامشخص')
            weight_unit = weight_info.get('unit', '')
            package_weight = weight_info.get('packageWeight', 'نامشخص')
            weight_text = f"{weight_value} {weight_unit}" if weight_value != 'نامشخص' else 'نامشخص'
            
            # واریانت‌ها
            variants = product.get('variants', [])
            variant_count = len(variants)
            variant_colors = []
            variant_prices = []
            for variant in variants:
                color_info = variant.get('color', {})
                if color_info:
                    variant_colors.append(color_info.get('name', ''))
                variant_prices.append(variant.get('salesPrice', 0))
            
            colors_text = ' | '.join(variant_colors)
            min_price = min(variant_prices) if variant_prices else effective_price
            max_price = max(variant_prices) if variant_prices else effective_price
            
            # فلگ‌ها
            flags = product.get('flags', '')
            
            # اطلاعات اضافی
            colors_count = product.get('colorsCount', 0)
            
            # آگهی
            ad = product.get('ad', {})
            has_ad = 'بله' if ad else 'خیر'
            ad_bid_id = ad.get('bidId', '') if ad else ''
            ad_vendor_id = ad.get('vendorId', '') if ad else ''
            ad_index = ad.get('index', '') if ad else ''
            
            # صفحات
            page_title = product.get('pageTitle', '')
            page_h1 = product.get('pageH1', '')
            
            # توضیحات - استخراج از سطح صحیح
            description_meta = product.get('descriptionMeta', '')
            description_html = product.get('descriptionHtmlFa', '')
            how_to_use = product.get('howToUseHtml', '')
            
            # اگر در سطح اول یافت نشد، از descriptionMarkdown و howToUseMarkdown استفاده کن
            if not description_meta:
                description_meta = product.get('descriptionMarkdown', '')
            if not how_to_use:
                how_to_use = product.get('howToUseMarkdown', '')
            
            # تمیز کردن HTML و تبدیل به متن ساده
            clean_description_html = self.clean_html(description_html)
            clean_how_to_use = self.clean_html(how_to_use)
            
            # کوتاه کردن توضیحات برای نمایش بهتر در اکسل
            short_description = description_meta[:200] + '...' if len(description_meta) > 200 else description_meta
            short_clean_html = clean_description_html[:300] + '...' if len(clean_description_html) > 300 else clean_description_html
            short_clean_how_to_use = clean_how_to_use[:200] + '...' if len(clean_how_to_use) > 200 else clean_how_to_use
            
            return {
                'شناسه محصول': product_id,
                'نام فارسی': name_fa,
                'نام انگلیسی': name_en,
                'اسلاگ': slug,
                'قیمت موثر': effective_price,
                'قیمت فروش': sales_price,
                'قیمت پایه': base_price,
                'مبلغ تخفیف': discount_price,
                'درصد تخفیف': discount_percent,
                'حداقل قیمت واریانت': min_price,
                'حداکثر قیمت واریانت': max_price,
                'وضعیت موجودی': stock_status,
                'قابل فروش': 'بله' if is_salable else 'خیر',
                'منتشر شده': 'بله' if is_published else 'خیر',
                'متوقف شده': 'بله' if is_discontinued else 'خیر',
                'امتیاز': rate,
                'تعداد امتیازات': rates_count,
                'تعداد نظرات': comments_count,
                'تعداد علاقه‌مندی': wishlist_count,
                'تعداد رنگ‌ها': colors_count,
                'رنگ‌های موجود': colors_text,
                'برند فارسی': brand_name,
                'برند انگلیسی': brand_name_en,
                'برند اسلاگ': brand_slug,
                'شناسه برند': brand_id,
                'توضیحات برند': brand_consideration,
                'دسته‌بندی': category_name,
                'شناسه دسته‌بندی': category_id,
                'مسیر دسته‌بندی': full_category_path,
                'تصویر اصلی': main_image,
                'تعداد تصاویر': image_count,
                'تصاویر اضافی': images_text,
                'تعداد ویدیو': video_count,
                'وزن محصول': weight_text,
                'وزن بسته‌بندی': package_weight,
                'تعداد واریانت': variant_count,
                'فلگ‌ها': flags,
                'دارای آگهی': has_ad,
                'توضیحات متا': short_description,
                'توضیحات محصول': short_clean_html,
                'نحوه استفاده': short_clean_how_to_use,
                'توضیحات کامل متا': description_meta,
                'توضیحات کامل محصول': clean_description_html,
                'نحوه استفاده کامل': clean_how_to_use,
                'تاریخ دریافت': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
        except Exception as e:
            print(f"❌ خطا در استخراج اطلاعات محصول: {e}")
            return {}
    
    def scrape_products(self, start_page=1, end_page=3, cat_id='27', page_size='24', get_details=True):
        """
        دریافت محصولات از چندین صفحه و جزئیات آنها
        """
        all_products = []
        
        print(f"🚀 شروع دریافت محصولات از صفحه {start_page} تا {end_page}")
        print(f"📊 دسته‌بندی: {cat_id}, تعداد در هر صفحه: {page_size}")
        print(f"🔍 دریافت جزئیات: {'بله' if get_details else 'خیر'}")
        print("-" * 60)
        
        for page in range(start_page, end_page + 1):
            # دریافت لیست محصولات
            products = self.get_products_list(page, cat_id, page_size)
            
            if not products:
                print(f"⚠️  هیچ محصولی در صفحه {page} یافت نشد")
                continue
            
            # بررسی ساختار داده‌ها
            print(f"🔍 ساختار داده‌ها در صفحه {page}:")
            print(f"   نوع products: {type(products)}")
            print(f"   کلیدهای موجود: {list(products.keys()) if isinstance(products, dict) else 'N/A'}")
            
            # استخراج لیست محصولات از دیکشنری
            if isinstance(products, dict):
                products_data = products.get('products', {})
                if isinstance(products_data, dict):
                    products_list = products_data.get('items', [])
                else:
                    products_list = products_data
                print(f"   تعداد محصولات در لیست: {len(products_list)}")
            else:
                products_list = products
            
            for i, product in enumerate(products_list, 1):
                print(f"📦 پردازش محصول {i}/{len(products_list)} از صفحه {page}")
                
                # بررسی نوع داده
                if isinstance(product, str):
                    print(f"   ⚠️  محصول {i} یک رشته است: {product}")
                    continue
                elif not isinstance(product, dict):
                    print(f"   ⚠️  محصول {i} نوع نامعتبر است: {type(product)}")
                    continue
                
                # دریافت جزئیات کامل اگر درخواست شده باشد
                if get_details and isinstance(product, dict) and product.get('slug'):
                    print(f"   🔍 دریافت جزئیات: {product.get('nameFa', 'نامشخص')}")
                    detailed_data = self.get_product_details(product['slug'])
                    
                    if detailed_data:
                        # استخراج اطلاعات از جزئیات کامل
                        product_info = self.extract_product_info(detailed_data)
                    else:
                        # اگر جزئیات دریافت نشد، از اطلاعات اولیه استفاده کن
                        product_info = self.extract_product_info(product)
                    
                    # تاخیر کوتاه برای جلوگیری از محدودیت API
                    time.sleep(0.5)
                else:
                    # استخراج اطلاعات اولیه
                    product_info = self.extract_product_info(product)
                
                all_products.append(product_info)
                print(f"   ✅ محصول {i} پردازش شد")
            
            print(f"✅ صفحه {page} تکمیل شد")
            print("-" * 40)
        
        return all_products
    
    def save_to_excel(self, products, filename=None, output_folder=None):
        """
        ذخیره محصولات در فایل اکسل
        """
        if not products:
            print("❌ هیچ محصولی برای ذخیره وجود ندارد")
            return False
        
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'khanoumi_products_{timestamp}.xlsx'
        
        # تعیین مسیر فایل
        if output_folder:
            import os
            if not os.path.exists(output_folder):
                os.makedirs(output_folder)
            filepath = os.path.join(output_folder, filename)
        else:
            filepath = filename
        
        try:
            # ایجاد DataFrame
            df = pd.DataFrame(products)
            
            # تنظیمات فایل اکسل
            with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='محصولات خانومی', index=False)
                
                # تنظیم عرض ستون‌ها
                worksheet = writer.sheets['محصولات خانومی']
                
                # تنظیمات خاص برای ستون‌های توضیحات
                description_columns = ['توضیحات متا', 'توضیحات محصول', 'نحوه استفاده', 
                                    'توضیحات کامل متا', 'توضیحات کامل محصول', 'نحوه استفاده کامل']
                
                for column in worksheet.columns:
                    max_length = 0
                    column_letter = column[0].column_letter
                    column_name = column[0].value
                    
                    for cell in column:
                        try:
                            if len(str(cell.value)) > max_length:
                                max_length = len(str(cell.value))
                        except:
                            pass
                    
                    # تنظیم عرض بر اساس نوع ستون
                    if column_name in description_columns:
                        adjusted_width = min(max_length + 2, 100)  # عرض بیشتر برای ستون‌های توضیحات
                    else:
                        adjusted_width = min(max_length + 2, 50)
                    
                    worksheet.column_dimensions[column_letter].width = adjusted_width
            
            print(f"✅ فایل اکسل با موفقیت ذخیره شد: {filepath}")
            print(f"📊 تعداد محصولات: {len(products)}")
            return True
            
        except Exception as e:
            print(f"❌ خطا در ذخیره فایل اکسل: {e}")
            return False
    
    def save_to_csv(self, products, filename=None, output_folder=None):
        """
        ذخیره محصولات در فایل CSV
        """
        if not products:
            print("❌ هیچ محصولی برای ذخیره وجود ندارد")
            return False
        
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'khanoumi_products_{timestamp}.csv'
        
        # تعیین مسیر فایل
        if output_folder:
            import os
            if not os.path.exists(output_folder):
                os.makedirs(output_folder)
            filepath = os.path.join(output_folder, filename)
        else:
            filepath = filename
        
        try:
            # ایجاد DataFrame
            df = pd.DataFrame(products)
            
            # ذخیره در CSV
            df.to_csv(filepath, index=False, encoding='utf-8-sig')
            
            print(f"✅ فایل CSV با موفقیت ذخیره شد: {filepath}")
            print(f"📊 تعداد محصولات: {len(products)}")
            return True
            
        except Exception as e:
            print(f"❌ خطا در ذخیره فایل CSV: {e}")
            return False
    
    def save_to_json(self, products, filename=None, output_folder=None):
        """
        ذخیره محصولات در فایل JSON
        """
        if not products:
            print("❌ هیچ محصولی برای ذخیره وجود ندارد")
            return False
        
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'khanoumi_products_{timestamp}.json'
        
        # تعیین مسیر فایل
        if output_folder:
            import os
            if not os.path.exists(output_folder):
                os.makedirs(output_folder)
            filepath = os.path.join(output_folder, filename)
        else:
            filepath = filename
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(products, f, indent=2, ensure_ascii=False)
            
            print(f"✅ فایل JSON با موفقیت ذخیره شد: {filepath}")
            return True
            
        except Exception as e:
            print(f"❌ خطا در ذخیره فایل JSON: {e}")
            return False

def main():
    """
    تابع اصلی برنامه
    """
    print("=" * 60)
    print("🛍️  اسکریپت جامع دریافت محصولات خانومی")
    print("=" * 60)
    
    # ایجاد نمونه از کلاس
    scraper = KhanoumiScraper()
    
    # تنظیمات
    start_page = 1
    end_page = 1  # دریافت فقط 1 صفحه
    cat_id = '27'  # مراقبت پوست
    page_size = '24'  # 24 محصول در هر صفحه
    get_details = True  # دریافت جزئیات کامل
    
    print(f"⚙️  تنظیمات:")
    print(f"   📄 صفحات: {start_page} تا {end_page}")
    print(f"   📂 دسته‌بندی: {cat_id}")
    print(f"   📊 تعداد در هر صفحه: {page_size}")
    print(f"   🔍 جزئیات کامل: {'بله' if get_details else 'خیر'}")
    print()
    
    # دریافت محصولات
    products = scraper.scrape_products(
        start_page=start_page,
        end_page=end_page,
        cat_id=cat_id,
        page_size=page_size,
        get_details=get_details
    )
    
    if products:
        print(f"\n🎉 دریافت {len(products)} محصول با موفقیت تکمیل شد!")
        
        # ذخیره در اکسل
        excel_success = scraper.save_to_excel(products)
        
        # ذخیره در JSON
        json_success = scraper.save_to_json(products)
        
        if excel_success or json_success:
            print("\n✅ عملیات با موفقیت تکمیل شد!")
        else:
            print("\n❌ خطا در ذخیره فایل‌ها")
    else:
        print("\n❌ هیچ محصولی دریافت نشد")

if __name__ == "__main__":
    main()
