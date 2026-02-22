<div dir="rtl">

# تحلیل تحول معنایی مفاهیم کلیدی علم اطلاعات

این نوت‌بوک راهنمای کاملی از تحلیل تحول معنایی مفاهیم کلیدی در ادبیات علم اطلاعات در پنج بازه زمانی (2000-2025) با استفاده از word embeddings ارائه می‌دهد.

## انتخاب و توجیه مفاهیم

### مفاهیم انتخاب شده

سه مفهوم کلیدی برای این تحلیل انتخاب شده‌اند:

1. **Information Retrieval** (بازیابی اطلاعات)
2. **Relevance** (ارتباط)
3. **Search Engine** (موتور جستجو)

### توجیه انتخاب مفاهیم

**1. Information Retrieval (بازیابی اطلاعات)**
- **اهمیت نظری**: نمایانگر یک زیرشاخه اصلی و حوزه کاربرد عملی در علم اطلاعات است
- **تاریخچه مفهومی**: از فهرست‌نویسی سنتی کتابخانه به موتورهای جستجوی مدرن و سیستم‌های مبتنی بر هوش مصنوعی تکامل یافته است
- **پتانسیل تحول معنایی**: پتانسیل بالایی برای تغییر معنایی به دلیل پیشرفت‌های فناورانه (جستجوی وب، machine learning، جستجوی معنایی) دارد
- **ارتباط با رشته**: به طور مستقیم تغییرات فناورانه و روش‌شناختی در این رشته را منعکس می‌کند

**2. Relevance (ارتباط)**
- **اهمیت نظری**: مفهوم بنیادی در بازیابی اطلاعات و ارزیابی سیستم‌های جستجو
- **تاریخچه مفهومی**: از مفهوم کلاسیک ارتباط در بازیابی اطلاعات به معیارهای پیشرفته ارزیابی و یادگیری ماشین تکامل یافته است
- **پتانسیل تحول معنایی**: احتمالاً تحول معنایی قابل توجهی نشان می‌دهد با ظهور سیستم‌های جستجوی هوشمند و شخصی‌سازی
- **ارتباط با رشته**: محوری در تحقیقات بازیابی اطلاعات، ارزیابی سیستم‌ها و تجربه کاربری

**3. Search Engine (موتور جستجو)**
- **اهمیت نظری**: نمایانگر تحول فناورانه در بازیابی اطلاعات از سیستم‌های کتابخانه به جستجوی وب و هوش مصنوعی
- **تاریخچه مفهومی**: از موتورهای جستجوی اولیه به سیستم‌های پیشرفته مبتنی بر AI و semantic search تکامل یافته است
- **پتانسیل تحول معنایی**: پتانسیل بالایی برای تغییر معنایی به دلیل پیشرفت‌های سریع در فناوری جستجو
- **ارتباط با رشته**: بازتاب مستقیم تحولات در بازیابی اطلاعات و فناوری‌های جستجو

این سه مفهوم با هم دیدگاه جامعی از تحولات در حوزه بازیابی اطلاعات و جستجو ارائه می‌دهند.

## سوالات تحقیق

1. همسایگی معنایی *information_retrieval*، *relevance* و *search_engine* چگونه در طول زمان تغییر کرده است؟
2. کدام مفاهیم drift معنایی، گسترش معنایی یا تثبیت معنایی نشان می‌دهند؟
3. آیا تغییرات معنایی تدریجی است یا ناگهانی در بازه‌های زمانی مختلف؟

## توضیحات مجموعه داده

### منبع داده
این تحلیل از داده‌های **پایگاه داده OpenAlex** استفاده می‌کند، یک فهرست دسترسی آزاد از خروجی تحقیقات جهانی. OpenAlex متادیتای جامعی برای آثار علمی از جمله عناوین، چکیده‌ها، تاریخ انتشار و طبقه‌بندی‌های رشته‌ای ارائه می‌دهد.

### ویژگی‌های مجموعه داده
- **کل مقالات**: 2,500 مقاله مجله
- **رشته**: علم اطلاعات (Concept ID: C95831776)
- **نوع سند**: فقط مقالات مجله
- **زبان**: انگلیسی
- **چکیده‌ها**: همه مقالات شامل چکیده هستند (الزامی برای گنجاندن)

### بازه‌های زمانی
مجموعه داده به پنج بازه پنج‌ساله غیرهمپوشان تقسیم شده است:

| Period | Years | Articles |
|--------|-------|----------|
| **P1** | 2000-2005 | 500 |
| **P2** | 2005-2010 | 500 |
| **P3** | 2010-2015 | 500 |
| **P4** | 2015-2020 | 500 |
| **P5** | 2020-2025 | 500 |

### معیارهای جمع‌آوری داده
همه مقالات معیارهای زیر را برآورده می‌کنند:
- طبقه‌بندی شده تحت مفهوم "Information Science" در OpenAlex
- منتشر شده به عنوان مقالات مجله (کتاب‌ها، مقالات کنفرانس و غیره را مستثنی می‌کند)
- نوشته شده به زبان انگلیسی
- شامل چکیده کامل
- منتشر شده در بازه‌های زمانی مشخص شده

### فرمت داده
داده‌ها در فرمت CSV با ستون‌های زیر ذخیره شده‌اند:
- `paper_id`: شناسه منحصر به فرد OpenAlex
- `title`: عنوان مقاله
- `abstract`: چکیده متن کامل
- `year`: سال انتشار
- `period`: برچسب بازه زمانی (P1-P5)
- `journal`: نام مجله
- `concepts`: مفاهیم مرتبط OpenAlex

مجموعه داده نمایندگی متعادلی از ادبیات علم اطلاعات در دوره 2000-2025 ارائه می‌دهد و دوره‌های کلیدی تغییرات فناورانه و پارادایمی در این رشته را ثبت می‌کند.

## روش‌شناسی

- **مدل Embedding**: Word2Vec Continuous Bag of Words (CBOW) با 200 بعد
- **روش ترازبندی**: تحلیل Orthogonal Procrustes برای ترازبندی embeddings در بازه‌های زمانی
- **معیارها**: 
  - cosine similarity (شاخص drift معنایی)
  - همپوشانی همسایگی با استفاده از Jaccard similarity
  - جابجایی بردار با استفاده از L2 norm

</div>


<div dir="rtl">

## راه‌اندازی و پیکربندی

ابتدا پیکربندی را بارگذاری کرده و واردات لازم را تنظیم می‌کنیم.

</div>



```python
import yaml
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Import our modules
from src.preprocessing import Preprocessor, preprocess_all_periods
from src.embeddings import train_all_embeddings, load_all_embeddings
from src.alignment import align_embeddings_sequential, load_aligned_embeddings
from src.semantic_change import calculate_all_metrics, get_neighbor_evolution
from src.visualization import generate_all_visualizations
from src.validation import run_validation

# Load configuration
with open('config.yaml', 'r') as f:
    config = yaml.safe_load(f)

print("Configuration loaded successfully")
print(f"Target concepts: {config['concepts']}")
print(f"Periods: {list(config['periods'].keys())}")

```

    Configuration loaded successfully
    Target concepts: ['information_retrieval', 'relevance', 'search_engine']
    Periods: ['P1', 'P2', 'P3', 'P4', 'P5']
    

<div dir="rtl">

### توضیح کد

این سلول تمام کتابخانه‌ها و ماژول‌های لازم را وارد می‌کند:
- **کتابخانه‌های استاندارد**: yaml (پیکربندی)، pandas/numpy (پردازش داده)، matplotlib/seaborn (تجسم)
- **ماژول‌های سفارشی**: ماژول‌های پیش‌پردازش، embeddings، ترازبندی، تغییر معنایی، تجسم و اعتبارسنجی ما از دایرکتوری `src/`
- **پیکربندی**: تنظیمات را از `config.yaml` بارگذاری می‌کند که مفاهیم هدف، بازه‌های زمانی و hyperparameters را تعریف می‌کند

فایل پیکربندی تمام تنظیمات را متمرکز می‌کند و تغییر پارامترها را بدون تغییر کد آسان می‌کند.

</div>


<div dir="rtl">

## بخش ۱: اکتشاف داده

بیایید با اکتشاف داده‌های خام شروع کنیم تا بفهمیم با چه چیزی کار می‌کنیم.

</div>



```python
# Load and examine data for each period
preprocessor = Preprocessor(config)

period_stats = []

for period in ['P1', 'P2', 'P3', 'P4', 'P5']:
    period_key = period.lower()
    df = preprocessor.load_corpus(period_key)
    
    stats = {
        'period': period,
        'num_articles': len(df),
        'avg_title_length': df['title'].str.len().mean(),
        'avg_abstract_length': df['abstract'].str.len().mean(),
        'year_range': f"{int(df['year'].min())}-{int(df['year'].max())}"
    }
    period_stats.append(stats)
    
    print(f"\n{period} ({stats['year_range']}):")
    print(f"  Articles: {stats['num_articles']}")
    print(f"  Avg title length: {stats['avg_title_length']:.0f} characters")
    print(f"  Avg abstract length: {stats['avg_abstract_length']:.0f} characters")

stats_df = pd.DataFrame(period_stats)
stats_df


```

    
    P1 (2000-2005):
      Articles: 500
      Avg title length: 79 characters
      Avg abstract length: 1107 characters
    
    P2 (2005-2010):
      Articles: 500
      Avg title length: 81 characters
      Avg abstract length: 1241 characters
    
    P3 (2010-2015):
      Articles: 500
      Avg title length: 90 characters
      Avg abstract length: 1127 characters
    
    P4 (2015-2020):
      Articles: 500
      Avg title length: 90 characters
      Avg abstract length: 1156 characters
    
    P5 (2020-2025):
      Articles: 500
      Avg title length: 99 characters
      Avg abstract length: 1396 characters
    




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>period</th>
      <th>num_articles</th>
      <th>avg_title_length</th>
      <th>avg_abstract_length</th>
      <th>year_range</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>P1</td>
      <td>500</td>
      <td>79.030</td>
      <td>1106.680258</td>
      <td>2000-2005</td>
    </tr>
    <tr>
      <th>1</th>
      <td>P2</td>
      <td>500</td>
      <td>80.580</td>
      <td>1241.477223</td>
      <td>2005-2010</td>
    </tr>
    <tr>
      <th>2</th>
      <td>P3</td>
      <td>500</td>
      <td>90.112</td>
      <td>1126.881960</td>
      <td>2010-2015</td>
    </tr>
    <tr>
      <th>3</th>
      <td>P4</td>
      <td>500</td>
      <td>89.830</td>
      <td>1155.674107</td>
      <td>2015-2020</td>
    </tr>
    <tr>
      <th>4</th>
      <td>P5</td>
      <td>500</td>
      <td>98.858</td>
      <td>1395.519149</td>
      <td>2020-2025</td>
    </tr>
  </tbody>
</table>
</div>



<div dir="rtl">

### توضیح کد

این سلول فایل‌های داده CSV را برای هر بازه بارگذاری می‌کند و آمارهای پایه را محاسبه می‌کند:
- **بارگذاری داده**: از کلاس Preprocessor برای بارگذاری فایل‌های CSV از دایرکتوری data استفاده می‌کند
- **آمارهای محاسبه شده**: تعداد مقالات، میانگین طول عنوان، میانگین طول چکیده و محدوده سال
- **خروجی**: یک جدول خلاصه ایجاد می‌کند که توزیع مقالات در بازه‌ها را نشان می‌دهد

این آمارها به ما کمک می‌کند تا اندازه corpus و تغییرات طول متن را درک کنیم که می‌تواند بر کیفیت embedding تأثیر بگذارد.

</div>



```python
# Look at a sample article from P1
df_p1 = preprocessor.load_corpus('p1')
sample = df_p1.iloc[0]

print("Sample article from P1:")
print(f"\nTitle: {sample['title']}")
print(f"\nAbstract (first 300 chars): {sample['abstract'][:300]}...")
print(f"\nYear: {sample['year']}")
print(f"\nJournal: {sample['journal']}")

```

    Sample article from P1:
    
    Title: Design science in information systems research
    
    Abstract (first 300 chars): Two paradigms characterize much of the research in the Information Systems discipline: behavioral science and design science. The behavioral-science paradigm seeks to develop and verify theories that explain or predict human or organizational behavior. The design-science paradigm seeks to extend the...
    
    Year: 2004
    
    Journal: MIS Quarterly
    

<div dir="rtl">

### توضیح کد

این سلول یک نمونه مقاله از اولین بازه (P1) را نمایش می‌دهد:
- **هدف**: یک مثال ملموس از ظاهر داده ارائه می‌دهد
- **فیلدهای نمایش داده شده**: عنوان، پیش‌نمایش چکیده، سال انتشار و نام مجله
- **کاربرد**: به تأیید کیفیت داده و درک ساختار محتوا قبل از پردازش کمک می‌کند

</div>


<div dir="rtl">

## بخش ۲: پیش‌پردازش

اکنون داده‌های متنی را پیش‌پردازش می‌کنیم: پاکسازی، tokenization، نرمال‌سازی و تشخیص عبارت.

</div>



```python
# Preprocess all periods
print("Preprocessing all periods...")
tokenized_periods = preprocess_all_periods(config)

# Show statistics
print("\nPreprocessing Statistics:")
for period, docs in tokenized_periods.items():
    total_tokens = sum(len(doc) for doc in docs)
    avg_tokens_per_doc = total_tokens / len(docs)
    unique_tokens = len(set(token for doc in docs for token in doc))
    
    print(f"\n{period}:")
    print(f"  Documents: {len(docs)}")
    print(f"  Total tokens: {total_tokens:,}")
    print(f"  Avg tokens per document: {avg_tokens_per_doc:.0f}")
    print(f"  Unique tokens: {unique_tokens:,}")

```

    Preprocessing all periods...
    
    Processing period P1...
    Preprocessing 500 documents...
      Processed 0/500 documents

      Processed 100/500 documents

      Processed 200/500 documents

      Processed 300/500 documents

      Processed 400/500 documents  Processed 500/500 documents
    Detecting common phrases...
    

      Found 100 common phrases
    Merging detected phrases...
      Processed 0/500 documents  Processed 100/500 documents  Processed 200/500 documents  Processed 300/500 documents  Processed 400/500 documents  Processed 500/500 documents
    
    Processing period P2...
    Preprocessing 500 documents...
      Processed 0/500 documents

      Processed 100/500 documents

      Processed 200/500 documents

      Processed 300/500 documents

      Processed 400/500 documents

      Processed 500/500 documents
    Detecting common phrases...
      Found 100 common phrases
    Merging detected phrases...
      Processed 0/500 documents  Processed 100/500 documents  Processed 200/500 documents  Processed 300/500 documents  Processed 400/500 documents  Processed 500/500 documents
    
    Processing period P3...
    Preprocessing 500 documents...
      Processed 0/500 documents

      Processed 100/500 documents  Processed 200/500 documents

      Processed 300/500 documents

      Processed 400/500 documents  Processed 500/500 documents
    Detecting common phrases...
    

      Found 100 common phrases
    Merging detected phrases...
      Processed 0/500 documents  Processed 100/500 documents  Processed 200/500 documents  Processed 300/500 documents  Processed 400/500 documents  Processed 500/500 documents
    
    Processing period P4...
    Preprocessing 500 documents...
      Processed 0/500 documents

      Processed 100/500 documents

      Processed 200/500 documents  Processed 300/500 documents

      Processed 400/500 documents

      Processed 500/500 documents
    Detecting common phrases...
      Found 100 common phrases
    Merging detected phrases...
      Processed 0/500 documents  Processed 100/500 documents  Processed 200/500 documents  Processed 300/500 documents  Processed 400/500 documents  Processed 500/500 documents
    
    Processing period P5...
    Preprocessing 500 documents...
      Processed 0/500 documents

      Processed 100/500 documents

      Processed 200/500 documents

      Processed 300/500 documents

      Processed 400/500 documents

      Processed 500/500 documents
    Detecting common phrases...
      Found 100 common phrases
    Merging detected phrases...
      Processed 0/500 documents  Processed 100/500 documents  Processed 200/500 documents  Processed 300/500 documents  Processed 400/500 documents  Processed 500/500 documents
    
    Preprocessing Statistics:
    
    P1:
      Documents: 500
      Total tokens: 44,304
      Avg tokens per document: 89
      Unique tokens: 4,967
    
    P2:
      Documents: 500
      Total tokens: 48,222
      Avg tokens per document: 96
      Unique tokens: 5,109
    
    P3:
      Documents: 500
      Total tokens: 43,521
      Avg tokens per document: 87
      Unique tokens: 4,498
    
    P4:
      Documents: 500
      Total tokens: 44,636
      Avg tokens per document: 89
      Unique tokens: 4,463
    
    P5:
      Documents: 500
      Total tokens: 55,993
      Avg tokens per document: 112
      Unique tokens: 5,426
    

<div dir="rtl">

### توضیح کد

این سلول خط لوله کامل پیش‌پردازش را برای تمام بازه‌ها اجرا می‌کند:
- **مراحل**: پاکسازی متن، tokenization، حذف stop words، lemmatization، نرمال‌سازی خاص دامنه
- **تشخیص عبارت**: به طور خودکار عبارات چندکلمه‌ای رایج (مثلاً "information_retrieval") را با استفاده از PMI شناسایی می‌کند
- **خروجی**: هر سند به لیستی از tokens پیش‌پردازش شده آماده برای آموزش embedding تبدیل می‌شود

پیش‌پردازش در تمام بازه‌ها یکسان است تا مقایسه عادلانه‌ای تضمین شود. این از نظر روش‌شناختی برای تحلیل تحول معنایی بسیار مهم است.

</div>



```python
# Show example of preprocessing transformation
df_p1 = preprocessor.load_corpus('p1')
sample_text = preprocessor.combine_text_fields(df_p1.head(1), config['text_fields'])[0]

print("Original text (first 200 chars):")
print(sample_text[:200])
print("\n" + "-"*60)

tokens = preprocessor.preprocess_text(sample_text)
print(f"\nPreprocessed tokens (first 50):")
print(tokens[:50])
print(f"\nTotal tokens: {len(tokens)}")

```

    Original text (first 200 chars):
    Design science in information systems research Two paradigms characterize much of the research in the Information Systems discipline: behavioral science and design science. The behavioral-science para
    
    ------------------------------------------------------------
    
    Preprocessed tokens (first 50):
    ['design', 'science', 'information', 'system', 'two', 'paradigm', 'characterize', 'much', 'information', 'system', 'discipline', 'behavioral', 'science', 'design', 'science', 'paradigm', 'seek', 'develop', 'verify', 'theory', 'explain', 'predict', 'human', 'organizational', 'behavior', 'paradigm', 'seek', 'extend', 'boundary', 'human', 'organizational', 'capability', 'create', 'new', 'innovative', 'artifact', 'paradigm', 'foundational', 'discipline', 'position', 'confluence', 'people', 'organization', 'technology', 'objective', 'describe', 'performance', 'information', 'system', 'via']
    
    Total tokens: 84
    

<div dir="rtl">

### توضیح کد

این سلول تبدیل پیش‌پردازش را روی یک متن واحد نشان می‌دهد:
- **ورودی**: متن مقاله خام (عنوان + چکیده)
- **مراحل پردازش**: کوچک‌سازی، tokenization، حذف علائم نگارشی، فیلتر stop words، گسترش اختصارات، نرمال‌سازی اصطلاحات
- **خروجی**: لیست تمیز tokens که سند را نشان می‌دهد

این نشان می‌دهد که چگونه متن خام به فرمت tokenized مورد نیاز برای آموزش embedding تبدیل می‌شود.

</div>


<div dir="rtl">

## بخش ۳: آموزش Embedding

مدل‌های Word2Vec جداگانه را برای هر بازه زمانی با hyperparameters یکسان آموزش دهید.

</div>



```python
# Train embeddings for all periods
models = train_all_embeddings(tokenized_periods, config)

```

    
    ============================================================
    Period: P1
    ============================================================
    Training embeddings for P1...
      Corpus size: 500 documents
      Total tokens: 44304
    

      Epoch 2 completed
      Epoch 4 completed
    

      Epoch 6 completed
    

      Epoch 8 completed
      Epoch 10 completed
      Training completed
      Vocabulary size: 1442
    
    Concept validation for P1:
      Found: ['information_retrieval', 'relevance']
      Missing: ['search_engine']
      Model saved to outputs\embeddings\period_p1.model
    
    ============================================================
    Period: P2
    ============================================================
    Training embeddings for P2...
      Corpus size: 500 documents
      Total tokens: 48222
    

      Epoch 2 completed
    

      Epoch 4 completed
      Epoch 6 completed
    

      Epoch 8 completed
    

      Epoch 10 completed
      Training completed
      Vocabulary size: 1487
    
    Concept validation for P2:
      Found: ['information_retrieval', 'relevance']
      Missing: ['search_engine']
      Model saved to outputs\embeddings\period_p2.model
    
    ============================================================
    Period: P3
    ============================================================
    Training embeddings for P3...
      Corpus size: 500 documents
      Total tokens: 43521
      Epoch 2 completed
      Epoch 4 completed
    

      Epoch 6 completed
      Epoch 8 completed
      Epoch 10 completed
      Training completed
      Vocabulary size: 1383
    
    Concept validation for P3:
      Found: ['information_retrieval', 'relevance', 'search_engine']
      Model saved to outputs\embeddings\period_p3.model
    
    ============================================================
    Period: P4
    ============================================================
    Training embeddings for P4...
      Corpus size: 500 documents
      Total tokens: 44636
    

      Epoch 2 completed
      Epoch 4 completed
      Epoch 6 completed
      Epoch 8 completed
    

      Epoch 10 completed
      Training completed
      Vocabulary size: 1406
    
    Concept validation for P4:
      Found: ['information_retrieval', 'relevance']
      Missing: ['search_engine']
      Model saved to outputs\embeddings\period_p4.model
    
    ============================================================
    Period: P5
    ============================================================
    Training embeddings for P5...
      Corpus size: 500 documents
      Total tokens: 55993
      Epoch 2 completed
      Epoch 4 completed
    

      Epoch 6 completed
      Epoch 8 completed
      Epoch 10 completed
      Training completed
      Vocabulary size: 1690
    
    Concept validation for P5:
      Found: ['information_retrieval', 'relevance']
      Missing: ['search_engine']
      Model saved to outputs\embeddings\period_p5.model
    

<div dir="rtl">

### توضیح کد

این سلول مدل‌های Word2Vec جداگانه را برای هر بازه زمانی آموزش می‌دهد:
- **نوع مدل**: CBOW (Continuous Bag of Words) با بردارهای 200 بعدی
- **Hyperparameters**: اندازه پنجره 5، حداقل تعداد 5، 10 epoch آموزش
- **مهم**: hyperparameters یکسان در تمام بازه‌ها استفاده می‌شود تا مقایسه معتبری امکان‌پذیر شود
- **خروجی**: چهار مدل embedding آموزش دیده، یکی برای هر بازه

هر مدل روابط کلمه خاص به بازه زمانی خود را یاد می‌گیرد و ارتباطات معنایی خاص بازه را ثبت می‌کند.

</div>



```python
# Verify concept presence and check vocabulary
for concept in config['concepts']:
    print(f"\nConcept: {concept}")
    for period, model in models.items():
        if concept in model.wv:
            print(f"  {period}: Found (vocab size: {len(model.wv.index_to_key):,})")
            # Show a few similar words
            try:
                similar = model.wv.most_similar(concept, topn=5)
                print(f"    Similar words: {[w for w, _ in similar]}")
            except:
                pass
        else:
            print(f"  {period}: Not found")

```

    
    Concept: information_retrieval
      P1: Found (vocab size: 1,442)
        Similar words: ['structure', 'mean', 'variety', 'term', 'use']
      P2: Found (vocab size: 1,487)
        Similar words: ['retrieval', 'conceptual', 'technique', 'kuhlthau', 'tool']
      P3: Found (vocab size: 1,383)
        Similar words: ['tool', 'term', 'introduce', 'propose', 'point']
      P4: Found (vocab size: 1,406)
        Similar words: ['idea', 'explain', 'thus', 'dimension', 'paradigm']
      P5: Found (vocab size: 1,690)
        Similar words: ['modern', 'methodological', 'key', 'century', 'space']
    
    Concept: relevance
      P1: Found (vocab size: 1,442)
        Similar words: ['effort', 'part', 'conclude', 'conduct', 'suggest']
      P2: Found (vocab size: 1,487)
        Similar words: ['consider', 'background', 'order', 'overall', 'regard']
      P3: Found (vocab size: 1,383)
        Similar words: ['key', 'concern', 'view', 'value', 'become']
      P4: Found (vocab size: 1,406)
        Similar words: ['statistical', 'deal', 'intelligence', 'argue', 'call']
      P5: Found (vocab size: 1,690)
        Similar words: ['evaluate', 'place', 'policy', 'section', 'phenomenon']
    
    Concept: search_engine
      P1: Not found
      P2: Not found
      P3: Found (vocab size: 1,383)
        Similar words: ['term', 'individual', 'particular', 'demonstrate', 'represent']
      P4: Not found
      P5: Not found
    

<div dir="rtl">

### توضیح کد

این سلول تأیید می‌کند که مفاهیم هدف ما در مدل‌های آموزش دیده وجود دارند:
- **بررسی**: برای هر مفهوم، وجود در vocabulary هر بازه را تأیید می‌کند
- **کلمات مشابه**: همسایه‌های نزدیک را به عنوان بررسی کیفیت نشان می‌دهد
- **هدف**: اطمینان حاصل می‌کند که می‌توانیم با تحلیل تغییر معنایی ادامه دهیم

اگر مفهومی گم شده باشد، باید پیش‌پردازش را بررسی کنیم یا اصطلاحات جستجوی خود را تنظیم کنیم.

</div>


<div dir="rtl">

## بخش ۴: ترازبندی

اکنون embeddings از بازه‌های مختلف را در همان فضای بردار تراز می‌کنیم.

</div>



```python
# Align embeddings sequentially
aligned_models = align_embeddings_sequential(models, config)

# Save aligned embeddings
from src.alignment import save_aligned_embeddings
save_aligned_embeddings(aligned_models, config['paths']['aligned_embeddings_dir'])

```

    
    Aligning embeddings sequentially...
    Reference period: P1 (no alignment needed)
    
    Aligning P2 to P1...
    Warning: Only 0 anchor words found. Alignment may be unreliable.
    Using all available common words...
      Using 1000 anchor words
      Using 1000 common anchor vectors
    

      Alignment completed for P2
    
    Aligning P3 to P2...
    Warning: Only 0 anchor words found. Alignment may be unreliable.
    Using all available common words...
      Using 1000 anchor words
      Using 1000 common anchor vectors
    

      Alignment completed for P3
    
    Aligning P4 to P3...
    Warning: Only 0 anchor words found. Alignment may be unreliable.
    Using all available common words...
      Using 1000 anchor words
      Using 1000 common anchor vectors
    

      Alignment completed for P4
    
    Aligning P5 to P4...
    Warning: Only 0 anchor words found. Alignment may be unreliable.
    Using all available common words...
      Using 1000 anchor words
      Using 1000 common anchor vectors
    

      Alignment completed for P5
      Saved aligned model for P1 to outputs\aligned_embeddings\aligned_period_p1.model
      Saved aligned model for P2 to outputs\aligned_embeddings\aligned_period_p2.model
      Saved aligned model for P3 to outputs\aligned_embeddings\aligned_period_p3.model
      Saved aligned model for P4 to outputs\aligned_embeddings\aligned_period_p4.model
      Saved aligned model for P5 to outputs\aligned_embeddings\aligned_period_p5.model
    

<div dir="rtl">

### توضیح کد

این سلول embeddings از بازه‌های مختلف را در همان فضای بردار تراز می‌کند:
- **روش**: تحلیل Orthogonal Procrustes با استفاده از کلمات anchor
- **فرآیند**: هر بازه به بازه قبلی تراز می‌شود (P2→P1، P3→P2، P4→P3)
- **چرا لازم است**: بدون ترازبندی، embeddings از بازه‌های مختلف در فضاهای مختلف هستند و نمی‌توانند مقایسه شوند

ترازبندی اندازه‌گیری معنی‌دار تغییر معنایی را با اطمینان از اینکه تمام embeddings سیستم مختصات یکسانی دارند، امکان‌پذیر می‌کند.

</div>


<div dir="rtl">

## بخش ۵: تغییر معنایی

اکنون معیارهای تغییر معنایی را برای تمام مفاهیم در تمام بازه‌ها محاسبه می‌کنیم.

</div>



```python
# Calculate all semantic change metrics
concepts = config['concepts']
top_n = config.get('semantic_change', {}).get('top_n_neighbors', 20)

metrics = calculate_all_metrics(concepts, aligned_models, top_n_neighbors=top_n)

# Display results
print("Semantic Change Metrics:")
print("="*60)
print(metrics[['concept', 'period', 'similarity_to_base', 'neighborhood_overlap', 'displacement']].to_string(index=False))

```

    
    Calculating metrics for concept: information_retrieval
    
    Calculating metrics for concept: relevance
    
    Calculating metrics for concept: search_engine
      Warning: Concept 'search_engine' not found in base period
    Semantic Change Metrics:
    ============================================================
                  concept period  similarity_to_base  neighborhood_overlap  displacement
    information_retrieval     P1            1.000000              1.000000      0.000000
    information_retrieval     P2            0.996910              0.081081      0.211392
    information_retrieval     P3            0.994934              0.081081      0.262398
    information_retrieval     P4            0.994324              0.000000      0.279362
    information_retrieval     P5            0.992461              0.025641      0.324949
                relevance     P1            1.000000              1.000000      0.000000
                relevance     P2            0.998957              0.025641      0.334071
                relevance     P3            0.999078              0.025641      0.383747
                relevance     P4            0.998809              0.025641      0.106971
                relevance     P5            0.998642              0.025641      0.198192
    

<div dir="rtl">

### توضیح کد

این سلول معیارهای تغییر معنایی را برای تمام مفاهیم در تمام بازه‌ها محاسبه می‌کند:
- **cosine similarity**: اندازه‌گیری می‌کند که معانی مفهوم در بازه‌ها چقدر مشابه هستند (1.0 = یکسان، پایین‌تر = drift بیشتر)
- **همپوشانی همسایگی**: Jaccard similarity از top-N همسایه‌های نزدیک (چقدر ارتباطات معنایی تغییر کرده است)
- **جابجایی بردار**: فاصله L2 norm بین بردارها (مقدار حرکت معنایی)

این معیارها اندازه‌گیری‌های کمی از تحول معنایی در طول زمان ارائه می‌دهند.

</div>



```python
# Save metrics
from src.semantic_change import save_metrics
metrics_path = Path(config['paths']['metrics_dir']) / "semantic_change_metrics.csv"
save_metrics(metrics, str(metrics_path))

# Summary statistics
print("\nSummary Statistics by Concept:")
print("="*60)
summary = metrics.groupby('concept').agg({
    'similarity_to_base': ['mean', 'min', 'std'],
    'displacement': ['mean', 'max', 'std']
})
print(summary)

```

    Metrics saved to outputs\metrics\semantic_change_metrics.csv
    Full metrics with neighbors saved to outputs\metrics\semantic_change_metrics.json
    
    Summary Statistics by Concept:
    ============================================================
                          similarity_to_base                     displacement  \
                                        mean       min       std         mean   
    concept                                                                     
    information_retrieval           0.995726  0.992461  0.002869     0.215620   
    relevance                       0.999097  0.998642  0.000530     0.204596   
    
                                               
                                max       std  
    concept                                    
    information_retrieval  0.324949  0.127195  
    relevance              0.383747  0.158343  
    

<div dir="rtl">

### توضیح کد

این سلول معیارهای محاسبه شده را در فایل‌ها ذخیره می‌کند:
- **فایل CSV**: فرمت جدولی برای تحلیل آسان در Excel یا ابزارهای دیگر
- **فایل JSON**: شامل لیست‌های کامل همسایه برای بررسی دقیق
- **آمار خلاصه**: میانگین similarity و displacement را بر اساس مفهوم نمایش می‌دهد

فایل‌های ذخیره شده به عنوان خروجی اصلی برای تحلیل و گزارش بیشتر عمل می‌کنند.

</div>



```python
# Examine neighbor evolution for each concept
for concept in concepts:
    print(f"\n{concept.upper().replace('_', ' ')} - Neighbor Evolution:")
    print("-"*60)
    
    neighbor_evolution = get_neighbor_evolution(concept, aligned_models, k=10)
    
    # Show top neighbors per period
    for period in sorted(aligned_models.keys()):
        period_neighbors = neighbor_evolution[neighbor_evolution['period'] == period].head(10)
        print(f"\n{period} (top 10):")
        print(", ".join(period_neighbors['neighbor'].tolist()))

```

    
    INFORMATION RETRIEVAL - Neighbor Evolution:
    ------------------------------------------------------------
    
    P1 (top 10):
    structure, mean, variety, term, use, way, scientific, however, point, problem
    
    P2 (top 10):
    retrieval, conceptual, technique, kuhlthau, tool, relationship, derive, organization, form, domain
    
    P3 (top 10):
    tool, term, introduce, propose, point, rather, draw, phenomenon, extend, structure
    
    P4 (top 10):
    idea, explain, thus, dimension, paradigm, control, due, tool, would, improve
    
    P5 (top 10):
    modern, methodological, key, century, space, share, scientist, sphere, organization, innovation
    
    RELEVANCE - Neighbor Evolution:
    ------------------------------------------------------------
    
    P1 (top 10):
    effort, part, conclude, conduct, suggest, involve, common, create, represent, report
    
    P2 (top 10):
    consider, background, order, overall, regard, position, case, face, outline, integrate
    
    P3 (top 10):
    key, concern, view, value, become, improve, context, order, goal, suggest
    
    P4 (top 10):
    statistical, deal, intelligence, argue, call, goal, philosophical, overall, become, requirement
    
    P5 (top 10):
    evaluate, place, policy, section, phenomenon, advantage, expert, connection, central, often
    
    SEARCH ENGINE - Neighbor Evolution:
    ------------------------------------------------------------
    
    P1 (top 10):
    
    
    P2 (top 10):
    
    
    P3 (top 10):
    term, individual, particular, demonstrate, represent, give, objective, consider, several, less
    
    P4 (top 10):
    
    
    P5 (top 10):
    
    

<div dir="rtl">

### جدول اندازه‌گیری تغییر معنایی

جدول زیر شباهت‌ها و تفاوت‌های معنایی بین بازه‌ها را برای هر مفهوم نشان می‌دهد.

</div>



```python
# Create comprehensive semantic change comparison table

print("="*80)
print("SEMANTIC CHANGE MEASUREMENT: Similarities and Differences Between Periods")
print("="*80)

# Load full metrics with neighbors
import json
with open('outputs/metrics/semantic_change_metrics.json', 'r') as f:
    full_metrics = json.load(f)

# Create comparison table
comparison_data = []

for concept in config['concepts']:
    concept_metrics = [m for m in full_metrics if m['concept'] == concept]
    
    # Get base period (P1) neighbors
    p1_data = next((m for m in concept_metrics if m['period'] == 'P1'), None)
    if not p1_data:
        continue
    
    base_neighbors = set(p1_data.get('neighbors', []))
    
    # Compare each period to base
    for period in ['P2', 'P3', 'P4', 'P5']:
        period_data = next((m for m in concept_metrics if m['period'] == period), None)
        if not period_data:
            continue
        
        period_neighbors = set(period_data.get('neighbors', []))
        
        # Calculate similarities and differences
        common_neighbors = base_neighbors.intersection(period_neighbors)
        new_neighbors = period_neighbors - base_neighbors
        lost_neighbors = base_neighbors - period_neighbors
        
        comparison_data.append({
            'Concept': concept.replace('_', ' ').title(),
            'Period': period,
            'Similarity to P1': f"{period_data['similarity_to_base']:.4f}",
            'Common Neighbors': len(common_neighbors),
            'New Neighbors': len(new_neighbors),
            'Lost Neighbors': len(lost_neighbors),
            'Neighborhood Overlap': f"{period_data['neighborhood_overlap']:.4f}",
            'Vector Displacement': f"{period_data['displacement']:.4f}"
        })

comparison_df = pd.DataFrame(comparison_data)
print("\nTable: Semantic Change Comparison Between Periods")
print(comparison_df.to_string(index=False))

# Also show neighbor changes
print("\n\n" + "="*80)
print("DETAILED NEIGHBOR CHANGES")
print("="*80)

for concept in config['concepts']:
    concept_metrics = [m for m in full_metrics if m['concept'] == concept]
    p1_data = next((m for m in concept_metrics if m['period'] == 'P1'), None)
    if not p1_data:
        continue
    
    base_neighbors = set(p1_data.get('neighbors', []))
    
    print(f"\n{concept.upper().replace('_', ' ')}:")
    print("-" * 80)
    
    for period in ['P2', 'P3', 'P4', 'P5']:
        period_data = next((m for m in concept_metrics if m['period'] == period), None)
        if not period_data:
            continue
        
        period_neighbors = set(period_data.get('neighbors', []))
        
        common = base_neighbors.intersection(period_neighbors)
        new = period_neighbors - base_neighbors
        lost = base_neighbors - period_neighbors
        
        print(f"\n{period} vs P1:")
        print(f"  Common neighbors: {', '.join(sorted(common)) if common else 'None'}")
        print(f"  New neighbors: {', '.join(sorted(new)) if new else 'None'}")
        print(f"  Lost neighbors: {', '.join(sorted(lost)) if lost else 'None'}")



```

    ================================================================================
    SEMANTIC CHANGE MEASUREMENT: Similarities and Differences Between Periods
    ================================================================================
    
    Table: Semantic Change Comparison Between Periods
                  Concept Period Similarity to P1  Common Neighbors  New Neighbors  Lost Neighbors Neighborhood Overlap Vector Displacement
    Information Retrieval     P2           0.9969                 0             10              10               0.0811              0.2114
    Information Retrieval     P3           0.9949                 3              7               7               0.0811              0.2624
    Information Retrieval     P4           0.9943                 0             10              10               0.0000              0.2794
    Information Retrieval     P5           0.9925                 0             10              10               0.0256              0.3249
                Relevance     P2           0.9990                 0             10              10               0.0256              0.3341
                Relevance     P3           0.9991                 1              9               9               0.0256              0.3837
                Relevance     P4           0.9988                 0             10              10               0.0256              0.1070
                Relevance     P5           0.9986                 0             10              10               0.0256              0.1982
    
    
    ================================================================================
    DETAILED NEIGHBOR CHANGES
    ================================================================================
    
    INFORMATION RETRIEVAL:
    --------------------------------------------------------------------------------
    
    P2 vs P1:
      Common neighbors: None
      New neighbors: conceptual, derive, domain, form, kuhlthau, organization, relationship, retrieval, technique, tool
      Lost neighbors: however, mean, point, problem, scientific, structure, term, use, variety, way
    
    P3 vs P1:
      Common neighbors: point, structure, term
      New neighbors: draw, extend, introduce, phenomenon, propose, rather, tool
      Lost neighbors: however, mean, problem, scientific, use, variety, way
    
    P4 vs P1:
      Common neighbors: None
      New neighbors: control, dimension, due, explain, idea, improve, paradigm, thus, tool, would
      Lost neighbors: however, mean, point, problem, scientific, structure, term, use, variety, way
    
    P5 vs P1:
      Common neighbors: None
      New neighbors: century, innovation, key, methodological, modern, organization, scientist, share, space, sphere
      Lost neighbors: however, mean, point, problem, scientific, structure, term, use, variety, way
    
    RELEVANCE:
    --------------------------------------------------------------------------------
    
    P2 vs P1:
      Common neighbors: None
      New neighbors: background, case, consider, face, integrate, order, outline, overall, position, regard
      Lost neighbors: common, conclude, conduct, create, effort, involve, part, report, represent, suggest
    
    P3 vs P1:
      Common neighbors: suggest
      New neighbors: become, concern, context, goal, improve, key, order, value, view
      Lost neighbors: common, conclude, conduct, create, effort, involve, part, report, represent
    
    P4 vs P1:
      Common neighbors: None
      New neighbors: argue, become, call, deal, goal, intelligence, overall, philosophical, requirement, statistical
      Lost neighbors: common, conclude, conduct, create, effort, involve, part, report, represent, suggest
    
    P5 vs P1:
      Common neighbors: None
      New neighbors: advantage, central, connection, evaluate, expert, often, phenomenon, place, policy, section
      Lost neighbors: common, conclude, conduct, create, effort, involve, part, report, represent, suggest
    


```python
# Create detailed table with 10 similar words and cosine similarity for each concept

from src.semantic_change import nearest_neighbors
from src.visualization import create_neighborhood_table

print("="*80)
print("SEMANTIC NEIGHBORHOOD ANALYSIS")
print("="*80)
print("\nTables showing top 10 similar words with cosine similarity for each concept in each period:\n")

for concept in config['concepts']:
    print(f"\n{'='*80}")
    print(f"CONCEPT: {concept.upper().replace('_', ' ')}")
    print('='*80)
    
    # Create table with neighbors and similarities
    neighbor_data = []
    for period in sorted(aligned_models.keys()):
        model = aligned_models[period]
        neighbors = nearest_neighbors(model, concept, k=10)
        
        for rank, (word, similarity) in enumerate(neighbors, 1):
            neighbor_data.append({
                'Period': period,
                'Rank': rank,
                'Similar Word': word,
                'Cosine Similarity': f"{similarity:.4f}"
            })
    
    # Create DataFrame and display as table
    neighbor_df = pd.DataFrame(neighbor_data)
    
    # Pivot to show periods as columns
    pivot_df = neighbor_df.pivot_table(
        index=['Rank', 'Similar Word'],
        columns='Period',
        values='Cosine Similarity',
        aggfunc='first'
    ).reset_index()
    
    # Reorder columns - only include periods that exist
    available_periods = sorted([col for col in pivot_df.columns if col in ['P1', 'P2', 'P3', 'P4', 'P5']])
    column_order = ['Rank', 'Similar Word'] + available_periods
    pivot_df = pivot_df[column_order]
    
    print(f"\nTable: Top 10 Similar Words with Cosine Similarity")
    print(pivot_df.to_string(index=False))
    print()




```

    ================================================================================
    SEMANTIC NEIGHBORHOOD ANALYSIS
    ================================================================================
    
    Tables showing top 10 similar words with cosine similarity for each concept in each period:
    
    
    ================================================================================
    CONCEPT: INFORMATION RETRIEVAL
    ================================================================================
    
    Table: Top 10 Similar Words with Cosine Similarity
     Rank   Similar Word     P1     P2     P3     P4     P5
        1           idea    NaN    NaN    NaN 0.9996    NaN
        1         modern    NaN    NaN    NaN    NaN 0.9990
        1      retrieval    NaN 0.9986    NaN    NaN    NaN
        1      structure 0.9987    NaN    NaN    NaN    NaN
        1           tool    NaN    NaN 0.9995    NaN    NaN
        2     conceptual    NaN 0.9985    NaN    NaN    NaN
        2        explain    NaN    NaN    NaN 0.9995    NaN
        2           mean 0.9986    NaN    NaN    NaN    NaN
        2 methodological    NaN    NaN    NaN    NaN 0.9989
        2           term    NaN    NaN 0.9995    NaN    NaN
        3      introduce    NaN    NaN 0.9994    NaN    NaN
        3            key    NaN    NaN    NaN    NaN 0.9988
        3      technique    NaN 0.9985    NaN    NaN    NaN
        3           thus    NaN    NaN    NaN 0.9994    NaN
        3        variety 0.9986    NaN    NaN    NaN    NaN
        4        century    NaN    NaN    NaN    NaN 0.9987
        4      dimension    NaN    NaN    NaN 0.9994    NaN
        4       kuhlthau    NaN 0.9982    NaN    NaN    NaN
        4        propose    NaN    NaN 0.9994    NaN    NaN
        4           term 0.9986    NaN    NaN    NaN    NaN
        5       paradigm    NaN    NaN    NaN 0.9994    NaN
        5          point    NaN    NaN 0.9994    NaN    NaN
        5          space    NaN    NaN    NaN    NaN 0.9986
        5           tool    NaN 0.9982    NaN    NaN    NaN
        5            use 0.9986    NaN    NaN    NaN    NaN
        6        control    NaN    NaN    NaN 0.9994    NaN
        6         rather    NaN    NaN 0.9994    NaN    NaN
        6   relationship    NaN 0.9981    NaN    NaN    NaN
        6          share    NaN    NaN    NaN    NaN 0.9986
        6            way 0.9985    NaN    NaN    NaN    NaN
        7         derive    NaN 0.9981    NaN    NaN    NaN
        7           draw    NaN    NaN 0.9994    NaN    NaN
        7            due    NaN    NaN    NaN 0.9994    NaN
        7     scientific 0.9983    NaN    NaN    NaN    NaN
        7      scientist    NaN    NaN    NaN    NaN 0.9986
        8        however 0.9983    NaN    NaN    NaN    NaN
        8   organization    NaN 0.9980    NaN    NaN    NaN
        8     phenomenon    NaN    NaN 0.9994    NaN    NaN
        8         sphere    NaN    NaN    NaN    NaN 0.9986
        8           tool    NaN    NaN    NaN 0.9994    NaN
        9         extend    NaN    NaN 0.9993    NaN    NaN
        9           form    NaN 0.9980    NaN    NaN    NaN
        9   organization    NaN    NaN    NaN    NaN 0.9986
        9          point 0.9983    NaN    NaN    NaN    NaN
        9          would    NaN    NaN    NaN 0.9994    NaN
       10         domain    NaN 0.9980    NaN    NaN    NaN
       10        improve    NaN    NaN    NaN 0.9993    NaN
       10     innovation    NaN    NaN    NaN    NaN 0.9986
       10        problem 0.9983    NaN    NaN    NaN    NaN
       10      structure    NaN    NaN 0.9993    NaN    NaN
    
    
    ================================================================================
    CONCEPT: RELEVANCE
    ================================================================================
    
    Table: Top 10 Similar Words with Cosine Similarity
     Rank  Similar Word     P1     P2     P3     P4     P5
        1      consider    NaN 0.9993    NaN    NaN    NaN
        1        effort 0.9995    NaN    NaN    NaN    NaN
        1      evaluate    NaN    NaN    NaN    NaN 0.9993
        1           key    NaN    NaN 0.9996    NaN    NaN
        1   statistical    NaN    NaN    NaN 0.9994    NaN
        2    background    NaN 0.9993    NaN    NaN    NaN
        2       concern    NaN    NaN 0.9996    NaN    NaN
        2          deal    NaN    NaN    NaN 0.9993    NaN
        2          part 0.9995    NaN    NaN    NaN    NaN
        2         place    NaN    NaN    NaN    NaN 0.9993
        3      conclude 0.9994    NaN    NaN    NaN    NaN
        3  intelligence    NaN    NaN    NaN 0.9993    NaN
        3         order    NaN 0.9993    NaN    NaN    NaN
        3        policy    NaN    NaN    NaN    NaN 0.9993
        3          view    NaN    NaN 0.9995    NaN    NaN
        4         argue    NaN    NaN    NaN 0.9993    NaN
        4       conduct 0.9994    NaN    NaN    NaN    NaN
        4       overall    NaN 0.9993    NaN    NaN    NaN
        4       section    NaN    NaN    NaN    NaN 0.9993
        4         value    NaN    NaN 0.9995    NaN    NaN
        5        become    NaN    NaN 0.9995    NaN    NaN
        5          call    NaN    NaN    NaN 0.9993    NaN
        5    phenomenon    NaN    NaN    NaN    NaN 0.9993
        5        regard    NaN 0.9993    NaN    NaN    NaN
        5       suggest 0.9994    NaN    NaN    NaN    NaN
        6     advantage    NaN    NaN    NaN    NaN 0.9993
        6          goal    NaN    NaN    NaN 0.9993    NaN
        6       improve    NaN    NaN 0.9995    NaN    NaN
        6       involve 0.9994    NaN    NaN    NaN    NaN
        6      position    NaN 0.9993    NaN    NaN    NaN
        7          case    NaN 0.9992    NaN    NaN    NaN
        7        common 0.9994    NaN    NaN    NaN    NaN
        7       context    NaN    NaN 0.9995    NaN    NaN
        7        expert    NaN    NaN    NaN    NaN 0.9993
        7 philosophical    NaN    NaN    NaN 0.9993    NaN
        8    connection    NaN    NaN    NaN    NaN 0.9992
        8        create 0.9994    NaN    NaN    NaN    NaN
        8          face    NaN 0.9992    NaN    NaN    NaN
        8         order    NaN    NaN 0.9995    NaN    NaN
        8       overall    NaN    NaN    NaN 0.9993    NaN
        9        become    NaN    NaN    NaN 0.9993    NaN
        9       central    NaN    NaN    NaN    NaN 0.9992
        9          goal    NaN    NaN 0.9995    NaN    NaN
        9       outline    NaN 0.9992    NaN    NaN    NaN
        9     represent 0.9994    NaN    NaN    NaN    NaN
       10     integrate    NaN 0.9992    NaN    NaN    NaN
       10         often    NaN    NaN    NaN    NaN 0.9992
       10        report 0.9994    NaN    NaN    NaN    NaN
       10   requirement    NaN    NaN    NaN 0.9993    NaN
       10       suggest    NaN    NaN 0.9995    NaN    NaN
    
    
    ================================================================================
    CONCEPT: SEARCH ENGINE
    ================================================================================
    
    Table: Top 10 Similar Words with Cosine Similarity
     Rank Similar Word     P3
        1         term 0.9988
        2   individual 0.9988
        3   particular 0.9988
        4  demonstrate 0.9988
        5    represent 0.9987
        6         give 0.9987
        7    objective 0.9987
        8     consider 0.9987
        9      several 0.9987
       10         less 0.9987
    
    

<div dir="rtl">

### توضیح کد

این سلول نحوه تکامل همسایگی‌های مفهوم را بررسی می‌کند:
- **همسایه‌های نزدیک**: top-N مشابه‌ترین کلمات به هر مفهوم در هر بازه
- **ردیابی تکامل**: نشان می‌دهد کدام کلمات در همسایگی‌ها ظاهر می‌شوند/ناپدید می‌شوند
- **تفسیر**: تغییرات در همسایه‌ها تغییرات در نحوه استفاده و ارتباط مفاهیم با اصطلاحات دیگر را منعکس می‌کند

این تحلیل کیفی معیارهای کمی را با نشان دادن ارتباطات معنایی خاص تکمیل می‌کند.

</div>

