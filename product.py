import requests
import json

def get_product_details(product_slug):
    """
    دریافت جزئیات یک محصول خاص از API خانومی
    """
    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9,fa;q=0.8',
        'baggage': 'sentry-environment=production,sentry-release=toad%404.128.2,sentry-public_key=dcc23665cd2c7570508b32c4cc92bd51,sentry-trace_id=d3f4cb3c1fbe42bbbbd367075596d540,sentry-sample_rate=0.001,sentry-sampled=false',
        'cache-control': 'max-age=0',
        'priority': 'u=1, i',
        'referer': f'https://www.khanoumi.com/products/{product_slug}',
        'sec-ch-ua': '"Google Chrome";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'sentry-trace': 'd3f4cb3c1fbe42bbbbd367075596d540-8147156b7ea0d641-0',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
    }

    try:
        print(f"در حال دریافت جزئیات محصول: {product_slug}")
        response = requests.get(
            f'https://www.khanoumi.com/api/ntl/v1/products/slug/{product_slug}',
            headers=headers,
            timeout=30
        )
        
        print(f"کد وضعیت: {response.status_code}")
        
        if response.status_code == 200:
            try:
                data = response.json()
                print("✅ درخواست موفق بود!")
                return data
            except json.JSONDecodeError as e:
                print(f"❌ خطا در تجزیه JSON: {e}")
                print(f"محتوای پاسخ: {response.text[:500]}...")
                return None
        else:
            print(f"❌ خطا در درخواست: {response.status_code}")
            print(f"پیام خطا: {response.text}")
            return None
            
    except requests.exceptions.Timeout:
        print("❌ درخواست زمان‌بر شد")
        return None
    except requests.exceptions.ConnectionError:
        print("❌ خطا در اتصال به اینترنت")
        return None
    except Exception as e:
        print(f"❌ خطای غیرمنتظره: {e}")
        return None

def display_product_info(product_data):
    """
    نمایش اطلاعات محصول به صورت خوانا
    """
    if not product_data:
        print("❌ اطلاعات محصول در دسترس نیست")
        return
    
    try:
        product = product_data.get('data', {}).get('product', {})
        
        print("\n" + "="*60)
        print("📦 اطلاعات محصول")
        print("="*60)
        
        # اطلاعات اصلی
        print(f"🏷️  نام: {product.get('nameFa', 'نامشخص')}")
        print(f"🏷️  نام انگلیسی: {product.get('nameEn', 'نامشخص')}")
        print(f"💰 قیمت: {product.get('price', {}).get('finalPrice', 'نامشخص')} تومان")
        print(f"🏪 موجودی: {'موجود' if product.get('isAvailable', False) else 'ناموجود'}")
        print(f"⭐ امتیاز: {product.get('rating', {}).get('average', 'نامشخص')}")
        
        # برند
        brand = product.get('brand', {})
        if brand:
            print(f"🏭 برند: {brand.get('nameFa', 'نامشخص')}")
        
        # دسته‌بندی
        categories = product.get('categories', [])
        if categories:
            print(f"📂 دسته‌بندی: {categories[0].get('nameFa', 'نامشخص')}")
        
        # توضیحات
        description = product.get('description', '')
        if description:
            print(f"\n📝 توضیحات:")
            print(f"{description[:200]}{'...' if len(description) > 200 else ''}")
        
        # تصاویر
        images = product.get('images', [])
        if images:
            print(f"\n🖼️  تعداد تصاویر: {len(images)}")
        
        # ویژگی‌ها
        features = product.get('features', [])
        if features:
            print(f"\n✨ ویژگی‌ها:")
            for feature in features[:5]:  # نمایش 5 ویژگی اول
                print(f"  • {feature.get('nameFa', 'نامشخص')}")
        
        print("="*60)
        
    except Exception as e:
        print(f"❌ خطا در نمایش اطلاعات: {e}")

def main():
    """
    تابع اصلی برنامه
    """
    print("=== اسکریپت دریافت جزئیات محصول خانومی ===\n")
    
    # دریافت جزئیات محصول
    product_slug = "revival-spf50-sun-fluid-for-oily-skin-50-ml-86819"
    product_data = get_product_details(product_slug)
    
    if product_data:
        display_product_info(product_data)
        
        # ذخیره اطلاعات کامل در فایل
        try:
            with open(f'product_{product_slug}.json', 'w', encoding='utf-8') as f:
                json.dump(product_data, f, indent=2, ensure_ascii=False)
            print(f"\n💾 اطلاعات کامل در فایل product_{product_slug}.json ذخیره شد")
        except Exception as e:
            print(f"❌ خطا در ذخیره فایل: {e}")
    else:
        print("\n❌ دریافت جزئیات محصول ناموفق بود")

if __name__ == "__main__":
    main()