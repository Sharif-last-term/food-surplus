# Phase 1 glossary · واژه‌نامه فاز اول

Use the terms in bold for cards, interface labels and team discussions. Keep API field names and branch names exactly as written. The examples describe expected behavior.

<div dir="rtl" lang="fa">

در کارت‌ها، رابط کاربری و گفت‌وگوهای تیم از واژه‌های پررنگ استفاده کنید. نام فیلدهای برنامه و شاخه‌ها را به همان شکل انگلیسی بنویسید. مثال‌ها رفتار مورد انتظار سامانه را نشان می‌دهند.

</div>

- [Project identifiers · شناسه‌های پروژه](#project-identifiers)
- [People and responsibilities · افراد و مسئولیت‌ها](#people-and-responsibilities)
- [Food and time · غذا و زمان‌بندی](#food-and-time)
- [Review and allocation · بررسی و تخصیص](#review-and-allocation)
- [Requirements and acceptance · نیازمندی‌ها و پذیرش](#requirements-and-acceptance)
- [Lean and Kanban · روش ناب و کانبان](#lean-and-kanban)
- [Application and data · برنامه و داده‌ها](#application-and-data)
- [Testing and evidence · آزمون و شواهد](#testing-and-evidence)
- [Version control and delivery · کنترل نسخه و تحویل نرم‌افزار](#version-control-and-delivery)
- [AI-assisted development · توسعه با کمک هوش مصنوعی](#ai-assisted-development)
- [Worked examples · مثال‌های کاربردی](#worked-examples)

## Project identifiers

| English | شناسه‌های پروژه |
|---|---:|
| **M1–M5**<br>A team member’s stable ID, listed in [team and roles](../process/team.md). M4 is Artin, who builds the food review feature. The reviewer who uses it may be someone else. | <span dir="rtl" lang="fa">**شناسه عضو تیم**<br>شناسه ثابت هر یک از پنج عضو تیم است. M4 همان آرتین است که قابلیت بررسی غذا را می‌سازد. کارشناس استفاده‌کننده از این قابلیت ممکن است شخص دیگری باشد.</span> |
| **P01, P02, …**<br>Work item IDs, listed in [work items](../process/work-items.md). P09 covers allocation. P11 collects the results of all five proof scenarios. | <span dir="rtl" lang="fa">**شناسه قلم کاری**<br>هر شناسه به یک کارت روی برد اشاره دارد. کارت نهم برای تخصیص و کارت یازدهم برای ثبت نتایج پنج سناریوی اثبات معماری است.</span> |
| **A1–A5**<br>Acceptance scenarios for the architecture demonstration. A1 covers the full workflow, A2 access, A3 review status, A4 time and type, and A5 concurrent allocation. | <span dir="rtl" lang="fa">**شناسه سناریوی پذیرش**<br>پنج سناریو به‌ترتیب مسیر کامل، سطح دسترسی، وضعیت بررسی غذا، زمان و نوع غذا و تخصیص هم‌زمان را می‌سنجند.</span> |
| **R1–R3**<br>Proposed business rules awaiting TA confirmation. R1 covers units and splitting, R2 approval and timing, R3 registration and staff roles. | <span dir="rtl" lang="fa">**شناسه قاعده کسب‌وکار**<br>سه پیشنهاد در انتظار تأیید دستیاران درس‌اند. اولی درباره واحد و تقسیم مقدار، دومی درباره تأیید و زمان و سومی درباره ثبت‌نام و نقش‌های کارکنان است.</span> |

## People and responsibilities

| English | افراد و مسئولیت‌ها |
|---|---:|
| **Actor**<br>A role interacting with the system to achieve a goal. One use case may involve several actors. | <span dir="rtl" lang="fa">**کنشگر**<br>نقشی که برای رسیدن به هدفی با سامانه تعامل می‌کند. یک مورد کاربرد می‌تواند چند کنشگر داشته باشد.</span> |
| **Donor**<br>Person or organization offering surplus food and tracking its remaining quantity. | <span dir="rtl" lang="fa">**اهداکننده**<br>فرد یا سازمانی که غذای مازاد را ثبت و موجودی باقی‌مانده را پیگیری می‌کند.</span> |
| **Recipient institution**<br>Organization that records what food it needs, how much and when it can receive it. | <span dir="rtl" lang="fa">**مؤسسه دریافت‌کننده**<br>سازمانی که نوع و مقدار غذای موردنیاز و بازه مناسب دریافت را ثبت می‌کند.</span> |
| **Food reviewer**<br>Human specialist who examines preparation and storage information and approves or rejects the offer. | <span dir="rtl" lang="fa">**کارشناس کنترل سلامت غذا**<br>کارشناسی که اطلاعات آماده‌سازی و نگهداری غذا را بررسی می‌کند و درباره پذیرش یا رد پیشنهاد تصمیم می‌گیرد.</span> |
| **Coordinator**<br>Product user who selects a compatible offer and request and commits a quantity. | <span dir="rtl" lang="fa">**هماهنگ‌کننده توزیع**<br>کاربری که پیشنهاد و درخواست سازگار را انتخاب و مقدار مشخصی را تخصیص می‌دهد.</span> |
| **System administrator**<br>Manages accounts and grants privileged roles under the proposed registration rule. | <span dir="rtl" lang="fa">**مدیر سامانه**<br>حساب‌ها را مدیریت می‌کند و طبق قاعده پیشنهادی ثبت‌نام، نقش‌های دارای دسترسی ویژه را به کاربران می‌دهد.</span> |
| **Driver or volunteer**<br>Person assigned to collect and deliver food after allocation. Physical transport is outside the Phase 1 demo. | <span dir="rtl" lang="fa">**راننده یا داوطلب**<br>فردی که پس از تخصیص، جمع‌آوری و تحویل غذا را بر عهده می‌گیرد. حمل فیزیکی خارج از محدوده نمایش فاز اول است.</span> |
| **Team lead**<br>Soroush coordinates the team, keeps the board and WIP limits and clears blockers. | <span dir="rtl" lang="fa">**سرپرست تیم**<br>سروش کارهای تیم را هماهنگ می‌کند، برد و سقف کارهای در جریان را نگه می‌دارد و موانع را برطرف می‌کند.</span> |
| **Product owner**<br>Alireza sets backlog priority, records decisions with the teaching assistants and accepts finished outcomes. | <span dir="rtl" lang="fa">**مالک محصول**<br>علیرضا اولویت کارهای عقب‌مانده را تعیین می‌کند، تصمیم‌ها را با دستیاران درس ثبت می‌کند و نتایج تحویل‌شده را می‌پذیرد.</span> |
| **Architecture owner**<br>Mohammad Ali guides technical decisions, technical risks and the architecture proof. | <span dir="rtl" lang="fa">**مالک معماری**<br>محمدعلی تصمیم‌های فنی، ریسک‌های فنی و اثبات معماری را هدایت می‌کند.</span> |
| **Card owner**<br>The teammate responsible for delivering one outcome, resolving findings and providing evidence. | <span dir="rtl" lang="fa">**مسئول کارت**<br>عضوی که تحویل نتیجه، رفع ایرادها و ارائه مدرک یک کارت را بر عهده دارد.</span> |
| **Peer reviewer / code reviewer**<br>A teammate other than the author who inspects a change and reproduces the acceptance scenario. | <span dir="rtl" lang="fa">**بازبین هم‌تیمی یا بازبین کد**<br>عضوی غیر از نویسنده که تغییر را بررسی می‌کند و سناریوی پذیرش را دوباره اجرا می‌کند.</span> |
| **Stakeholder**<br>Person or group affected by the product or able to judge its value. | <span dir="rtl" lang="fa">**ذی‌نفع**<br>فرد یا گروهی که محصول بر او اثر می‌گذارد یا می‌تواند ارزش آن را ارزیابی کند.</span> |
| **Teaching assistant (TA)**<br>Course stakeholder who clarifies requirements and reviews the team's work and evidence. | <span dir="rtl" lang="fa">**دستیار آموزشی**<br>ذی‌نفع درس که ابهام نیازمندی‌ها را برطرف و کار تیم و شواهد آن را ارزیابی می‌کند.</span> |

## Food and time

| English | غذا و زمان‌بندی |
|---|---:|
| **Surplus food**<br>Food a donor has left over and offers for redistribution. | <span dir="rtl" lang="fa">**غذای مازاد**<br>غذای اضافه‌ای که اهداکننده برای توزیع مجدد عرضه می‌کند.</span> |
| **Food offer**<br>The donor’s record of available food. Each offer has its own quantity, deadline and review state. | <span dir="rtl" lang="fa">**پیشنهاد اهدا**<br>رکوردی که اهداکننده برای غذای موجود ثبت می‌کند. هر پیشنهاد مقدار، مهلت و وضعیت بررسی جداگانه دارد.</span> |
| **Food request**<br>An institution’s record of a need, including food type, quantity and receiving window. | <span dir="rtl" lang="fa">**درخواست غذا**<br>رکورد نیاز مؤسسه شامل نوع غذا، مقدار و بازه دریافت.</span> |
| **Food type**<br>The category used to compare an offer with a request. R2 proposes matching the same type. | <span dir="rtl" lang="fa">**نوع غذا**<br>دسته‌ای که برای تطبیق پیشنهاد و درخواست به کار می‌رود. طبق پیشنهاد دوم، نوع غذای دو طرف باید یکسان باشد.</span> |
| **Meal portion**<br>Proposed counting unit under R1. Enter a positive whole number, such as 20 portions. | <span dir="rtl" lang="fa">**پرس غذا**<br>واحد پیشنهادی شمارش غذا در قاعده اول. مقدار را به صورت عدد صحیح مثبت، مانند ۲۰ پرس، وارد کنید.</span> |
| **Preparation time**<br>When the food was prepared. The reviewer sees this alongside storage conditions. | <span dir="rtl" lang="fa">**زمان آماده‌سازی**<br>زمانی که غذا آماده شده است. کارشناس این زمان را همراه با شرایط نگهداری بررسی می‌کند.</span> |
| **Storage conditions**<br>The donor’s description of how the food has been kept since preparation. | <span dir="rtl" lang="fa">**شرایط نگهداری**<br>توضیح اهداکننده درباره چگونگی نگهداری غذا از زمان آماده‌سازی.</span> |
| **Handoff location**<br>Place where the donor makes the food available for pickup. | <span dir="rtl" lang="fa">**محل تحویل از اهداکننده**<br>مکانی که اهداکننده غذا را برای جمع‌آوری در اختیار تحویل‌گیرنده می‌گذارد.</span> |
| **Pickup deadline**<br>The donor’s cutoff. Under R2, new allocations are blocked at the exact deadline and afterward. | <span dir="rtl" lang="fa">**آخرین مهلت دریافت از اهداکننده**<br>آخرین زمان تعیین‌شده توسط اهداکننده. طبق پیشنهاد دوم، از همان لحظه به بعد ثبت تخصیص جدید مسدود است.</span> |
| **Receiving window**<br>The interval during which the institution can accept delivery. Its end must follow its start. | <span dir="rtl" lang="fa">**بازه دریافت مؤسسه**<br>فاصله زمانی‌ای که مؤسسه می‌تواند غذا را تحویل بگیرد. پایان بازه باید بعد از آغاز آن باشد.</span> |
| **Time overlap**<br>Some time must remain for receipt before both the receiving window closes and pickup expires. A single shared endpoint gives zero overlap. | <span dir="rtl" lang="fa">**هم‌پوشانی زمانی**<br>باید پیش از پایان بازه مؤسسه و مهلت اهداکننده، زمانی برای دریافت باقی مانده باشد. تماس دو بازه در یک لحظه کافی نیست.</span> |
| **UTC and Tehran time**<br>Compare instants on the server in Coordinated Universal Time (UTC). R2 proposes displaying them in Tehran local time. | <span dir="rtl" lang="fa">**زمان هماهنگ جهانی و ساعت تهران**<br>سرور زمان‌ها را بر مبنای زمان هماهنگ جهانی مقایسه می‌کند. طبق پیشنهاد دوم، کاربر زمان را به ساعت محلی تهران می‌بیند.</span> |

## Review and allocation

| English | بررسی و تخصیص |
|---|---:|
| **Pending review**<br>The food reviewer has yet to decide. The offer is awaiting review before allocation. | <span dir="rtl" lang="fa">**در انتظار بررسی**<br>کارشناس هنوز تصمیمی ثبت نکرده است. پیشنهاد برای تخصیص باید ابتدا بررسی شود.</span> |
| **Approved**<br>The reviewer accepted the offer. Allocation still depends on time, type and both balances. | <span dir="rtl" lang="fa">**تأییدشده**<br>کارشناس پیشنهاد را پذیرفته است. برای تخصیص هنوز باید زمان، نوع غذا و مانده هر دو طرف بررسی شود.</span> |
| **Rejected**<br>The reviewer declined the offer and recorded a reason. The coordinator cannot allocate it. | <span dir="rtl" lang="fa">**ردشده**<br>کارشناس پیشنهاد را رد و علت را ثبت کرده است. هماهنگ‌کننده نمی‌تواند آن را تخصیص دهد.</span> |
| **Expired**<br>The pickup deadline has arrived or passed. An offer may have an approval on record and still be expired. | <span dir="rtl" lang="fa">**منقضی‌شده**<br>مهلت دریافت فرا رسیده یا گذشته است. ممکن است پیشنهاد قبلاً تأیید شده باشد و اکنون منقضی باشد.</span> |
| **Matching**<br>Finding a compatible offer and request. Both balances stay the same while the coordinator compares options. | <span dir="rtl" lang="fa">**تطبیق**<br>یافتن پیشنهاد و درخواست سازگار. هنگام مقایسه گزینه‌ها، مانده هر دو طرف ثابت می‌ماند.</span> |
| **Eligible offer**<br>An approved offer that still has portions available and meets the timing and type conditions for a particular request. | <span dir="rtl" lang="fa">**پیشنهاد قابل تخصیص**<br>پیشنهاد تأییدشده‌ای که هنوز موجودی دارد و از نظر زمان و نوع غذا با درخواست مشخصی سازگار است.</span> |
| **Allocation**<br>A recorded commitment of portions from one offer to one request. It reduces both balances by the same amount. | <span dir="rtl" lang="fa">**تخصیص**<br>ثبت تعهد تأمین تعداد مشخصی پرس از یک پیشنهاد برای یک درخواست. هر دو مانده به یک اندازه کاهش می‌یابند.</span> |
| **Partial allocation**<br>An allocation that leaves some supply or some need outstanding. Always specify which side has a balance. | <span dir="rtl" lang="fa">**تخصیص جزئی**<br>تخصیصی که پس از آن بخشی از موجودی یا نیاز باقی می‌ماند. مشخص کنید مانده مربوط به کدام طرف است.</span> |
| **Remaining supply**<br>Original offer quantity minus all recorded allocations from that offer. API field `remaining_portions`. | <span dir="rtl" lang="fa">**موجودی باقی‌مانده**<br>تعداد اولیه پرس‌های پیشنهاد منهای مجموع پرس‌های تخصیص‌یافته از همان پیشنهاد.</span> |
| **Outstanding need**<br>Original requested quantity minus all allocations to that request. API field `outstanding_portions`. | <span dir="rtl" lang="fa">**نیاز باقی‌مانده**<br>تعداد پرس‌های درخواستی مؤسسه منهای مجموع پرس‌هایی که به همان درخواست تخصیص یافته است.</span> |
| **Fully allocated request**<br>Outstanding need has reached zero. The institution can still be waiting for physical delivery. | <span dir="rtl" lang="fa">**درخواست کاملاً تخصیص‌یافته**<br>نیاز باقی‌مانده به صفر رسیده است. ممکن است مؤسسه همچنان منتظر تحویل فیزیکی غذا باشد.</span> |
| **Over-allocation**<br>Committing more than the remaining supply or outstanding need. Recheck both before saving. | <span dir="rtl" lang="fa">**تخصیص بیش از حد مجاز**<br>تخصیص بیش از موجودی یا نیاز باقی‌مانده. پیش از ثبت، هر دو مانده دوباره بررسی می‌شوند.</span> |
| **Mission**<br>A pickup and delivery task assigned to a driver or volunteer after allocation. | <span dir="rtl" lang="fa">**مأموریت حمل**<br>کاری که پس از تخصیص برای جمع‌آوری و تحویل غذا به راننده یا داوطلب واگذار می‌شود.</span> |
| **Actual delivered quantity**<br>The amount physically handed to the institution. This becomes known when delivery is recorded. | <span dir="rtl" lang="fa">**مقدار واقعی تحویل‌شده**<br>مقداری که مؤسسه واقعاً تحویل گرفته است. این مقدار هنگام ثبت تحویل مشخص می‌شود.</span> |

## Requirements and acceptance

| English | نیازمندی‌ها و پذیرش |
|---|---:|
| **Vision statement**<br>A concise explanation of whose problem the product solves and what success looks like. | <span dir="rtl" lang="fa">**بیانیه چشم‌انداز**<br>شرح کوتاهی از اینکه محصول مشکل چه کسانی را حل می‌کند و موفقیت آن چگونه سنجیده می‌شود.</span> |
| **Scope**<br>The work included in a phase. The chosen Phase 1 workflow ends when both parties can see allocation results. | <span dir="rtl" lang="fa">**محدوده کار**<br>کارهایی که در یک فاز انجام می‌شوند. مسیر منتخب فاز اول با مشاهده نتیجه تخصیص توسط هر دو طرف پایان می‌یابد.</span> |
| **Business rule**<br>A condition governing a product decision, such as the quantity allowed for an allocation. | <span dir="rtl" lang="fa">**قاعده کسب‌وکار**<br>شرطی برای تصمیم‌گیری در سامانه، مانند مقدار مجاز برای تخصیص.</span> |
| **Assumption**<br>A working choice awaiting confirmation. Record who can confirm it and which cards depend on it. | <span dir="rtl" lang="fa">**فرض اولیه**<br>تصمیم موقتی که به تأیید نیاز دارد. مسئول تأیید و کارت‌های وابسته را ثبت کنید.</span> |
| **Use case**<br>A goal an actor achieves through the system, such as allocating an offer to a request. | <span dir="rtl" lang="fa">**مورد کاربرد**<br>هدفی که کنشگر از طریق سامانه به آن می‌رسد، مانند تخصیص یک پیشنهاد به یک درخواست.</span> |
| **Scenario**<br>One concrete path through a use case, with inputs, actions and a result. | <span dir="rtl" lang="fa">**سناریو**<br>یک مسیر مشخص در مورد کاربرد همراه با ورودی‌ها، اقدام‌ها و نتیجه.</span> |
| **Precondition**<br>A fact required before a scenario starts, such as an approved offer for a successful allocation. | <span dir="rtl" lang="fa">**پیش‌شرط**<br>وضعیتی که باید پیش از شروع سناریو برقرار باشد، مانند وجود پیشنهاد تأییدشده برای تخصیص موفق.</span> |
| **Main flow**<br>The usual sequence leading to the actor’s goal. | <span dir="rtl" lang="fa">**جریان اصلی**<br>ترتیب معمول گام‌هایی که کنشگر را به هدف می‌رسانند.</span> |
| **Alternative flow**<br>Another path triggered by a condition, such as the offer expiring while the form is open. | <span dir="rtl" lang="fa">**جریان جایگزین**<br>مسیر دیگری که در شرایط مشخص رخ می‌دهد، مانند تمام شدن مهلت پیشنهاد هنگام باز بودن فرم.</span> |
| **Postcondition**<br>The state after a scenario ends. A failed allocation must preserve both balances. | <span dir="rtl" lang="fa">**پس‌شرط**<br>وضعیت پس از پایان سناریو. در تخصیص ناموفق، هر دو مانده باید ثابت بمانند.</span> |
| **Acceptance criterion**<br>A testable condition specific to one card. P09 must reject any quantity exceeding either balance. | <span dir="rtl" lang="fa">**معیار پذیرش**<br>شرط قابل آزمون برای یک کارت مشخص. کارت نهم باید مقدار بیشتر از هر یک از دو مانده را رد کند.</span> |
| **Definition of Done (DoD)**<br>Shared completion rules. Meet the card criteria, obtain peer review and record the evidence required for its environment. | <span dir="rtl" lang="fa">**تعریف اتمام کار**<br>قواعد مشترک پایان کار شامل تحقق معیارهای کارت، بازبینی هم‌تیمی و ثبت مدرک در محیط موردنیاز.</span> |
| **Deliverable**<br>An output the TAs can inspect, such as the vision statement or board history. | <span dir="rtl" lang="fa">**قلم تحویلی**<br>خروجی قابل بررسی برای دستیاران درس، مانند بیانیه چشم‌انداز یا تاریخچه برد.</span> |
| **Milestone**<br>A result that marks progress. Proven architecture is a Phase 1 milestone. | <span dir="rtl" lang="fa">**نقطه عطف**<br>نتیجه‌ای که رسیدن به مرحله مشخصی از پروژه را نشان می‌دهد، مانند اثبات معماری در فاز اول.</span> |
| **Proven architecture**<br>A working implementation demonstrated through observed results on an identified build. P11 collects the evidence. | <span dir="rtl" lang="fa">**معماری اثبات‌شده**<br>معماری‌ای که کارکرد آن با اجرای واقعی سناریوها روی نسخه مشخص نشان داده شده است. شواهد در کارت یازدهم ثبت می‌شوند.</span> |

## Lean and Kanban

| English | روش ناب و کانبان |
|---|---:|
| **Disciplined Agile Delivery (DAD)**<br>The course framework for choosing a delivery lifecycle and organizing the team’s work. | <span dir="rtl" lang="fa">**تحویل چابک نظام‌مند**<br>چارچوب مورد استفاده درس برای انتخاب چرخه تحویل و سازمان‌دهی کار تیم.</span> |
| **Lean DAD**<br>The Phase 1 lifecycle. Pull work as capacity opens, limit concurrent work and use feedback to adjust priorities. | <span dir="rtl" lang="fa">**چرخه ناب در تحویل چابک نظام‌مند**<br>روش فاز اول که در آن تیم با آزاد شدن ظرفیت کار برمی‌دارد، کار هم‌زمان را محدود می‌کند و با بازخورد اولویت‌ها را تغییر می‌دهد.</span> |
| **Continuous Delivery Lean (CD Lean)**<br>The subsequent course lifecycle. Keep small increments ready for release and use stakeholder feedback to choose the next change. | <span dir="rtl" lang="fa">**چرخه ناب با تحویل مداوم**<br>چرخه بعدی درس که در آن تیم تغییرات کوچک را آماده انتشار نگه می‌دارد و با بازخورد ذی‌نفعان تغییر بعدی را انتخاب می‌کند.</span> |
| **Vertical slice**<br>A user outcome implemented across the interface, server, database and tests by one owner with help from peers. | <span dir="rtl" lang="fa">**برش عمودی**<br>قابلیتی قابل استفاده که یک مسئول با همکاری تیم از رابط کاربری تا سرور، پایگاه داده و آزمون پیاده می‌کند.</span> |
| **Work item / card**<br>One outcome tracked on the board with an ID, owner, reviewer and acceptance criteria. | <span dir="rtl" lang="fa">**قلم کاری یا کارت**<br>یک نتیجه مشخص روی برد که شناسه، مسئول، بازبین و معیار پذیرش دارد.</span> |
| **Issue**<br>A tracked item in a shared service. Retain the original card ID when transferring it. | <span dir="rtl" lang="fa">**ایشو یا مورد ثبت‌شده**<br>کاری که در ابزار مشترک ثبت و پیگیری می‌شود. هنگام انتقال، شناسه اصلی کارت را حفظ کنید.</span> |
| **Dependency**<br>An earlier result needed before another card can start. P11 depends on P04 and P10. | <span dir="rtl" lang="fa">**پیش‌نیاز کاری**<br>نتیجه‌ای که باید پیش از شروع کارت دیگر آماده باشد. کارت یازدهم به تکمیل کارت‌های چهارم و دهم وابسته است.</span> |
| **Kanban board**<br>The shared view of work by stage. Each card appears in one column at a time. | <span dir="rtl" lang="fa">**برد کانبان**<br>نمای مشترک کارها بر اساس مرحله انجام. هر کارت در هر لحظه تنها در یک ستون قرار دارد.</span> |
| **Backlog**<br>Work awaiting selection or completion of prerequisites. | <span dir="rtl" lang="fa">**فهرست کارهای پیش رو**<br>کارهایی که منتظر انتخاب تیم یا تکمیل پیش‌نیازها هستند.</span> |
| **Ready**<br>Selected work with satisfied dependencies and clear criteria. Up to three cards wait here. | <span dir="rtl" lang="fa">**آماده شروع**<br>کار انتخاب‌شده با پیش‌نیازهای تکمیل‌شده و معیارهای روشن. حداکثر سه کارت در این ستون منتظر می‌مانند.</span> |
| **In Progress**<br>The owner is doing the work. Each member owns at most one active card across all active stages. | <span dir="rtl" lang="fa">**در حال انجام**<br>مسئول کارت مشغول اجرای کار است. هر عضو در مجموع مراحل فعال حداکثر مسئول یک کارت است.</span> |
| **Review**<br>A peer checks the change against its criteria. At most two cards can be here. | <span dir="rtl" lang="fa">**در حال بازبینی**<br>هم‌تیمی دیگری تغییر را با معیارهای پذیرش مقایسه می‌کند. ظرفیت این ستون دو کارت است.</span> |
| **Verify**<br>Run the scenario in the required environment and record the actual outcome. One card at a time. | <span dir="rtl" lang="fa">**راستی‌آزمایی**<br>سناریو را در محیط تعیین‌شده اجرا و نتیجه واقعی را ثبت کنید. ظرفیت این ستون یک کارت است.</span> |
| **Done**<br>The card meets the Definition of Done. Reopen it with a reason if a criterion later fails. | <span dir="rtl" lang="fa">**انجام‌شده**<br>کارت شرایط اتمام را دارد. اگر بعداً معیاری نقض شد، کارت را با ذکر دلیل دوباره باز کنید.</span> |
| **Work in progress (WIP)**<br>Total cards in In Progress, Review and Verify. A card under review still counts. | <span dir="rtl" lang="fa">**کار در جریان**<br>مجموع کارت‌های در حال انجام، بازبینی و راستی‌آزمایی. کارت در حال بازبینی نیز شمرده می‌شود.</span> |
| **WIP limit**<br>A cap per column or across stages. The team allows five active cards in total, including blocked cards in active stages. | <span dir="rtl" lang="fa">**سقف کار هم‌زمان**<br>محدودیت تعداد کارت‌ها در یک ستون یا چند مرحله. سقف کل تیم پنج کارت فعال است و کارت‌های مسدود در مراحل فعال هم شمرده می‌شوند.</span> |
| **Blocked**<br>Work cannot proceed. Keep the card in its column and record the reason, follow-up owner and next check time. | <span dir="rtl" lang="fa">**مسدود**<br>ادامه کار به مانعی برخورده است. کارت در ستون فعلی می‌ماند و علت، مسئول پیگیری و زمان بررسی بعدی ثبت می‌شوند.</span> |
| **Pull**<br>Take the highest-priority eligible card when the owner and destination column have capacity. | <span dir="rtl" lang="fa">**برداشتن کار**<br>وقتی مسئول و ستون مقصد ظرفیت دارند، کار واجد شرایط با بالاترین اولویت را انتخاب کنید.</span> |
| **Just-in-time prioritization (JIT)**<br>Choose what comes next when space opens or conditions change. Record the choice, rationale and deferred work. | <span dir="rtl" lang="fa">**اولویت‌بندی به‌هنگام**<br>هنگام آزاد شدن ظرفیت یا تغییر شرایط درباره کار بعدی تصمیم بگیرید. انتخاب، دلیل و کار عقب‌افتاده را ثبت کنید.</span> |
| **Traceability**<br>The ability to follow a card through its owner, decision history, review, tests and deployed revision. | <span dir="rtl" lang="fa">**قابلیت ردیابی**<br>امکان دنبال کردن یک کارت از مسئول و تاریخچه تصمیم‌ها تا بازبینی، آزمون‌ها و نسخه مستقرشده.</span> |

## Application and data

| English | برنامه و داده‌ها |
|---|---:|
| **User interface (UI)**<br>The screens, forms, messages and actions a person uses to interact with the service. | <span dir="rtl" lang="fa">**رابط کاربری**<br>صفحه‌ها، فرم‌ها، پیام‌ها و اقدام‌هایی که کاربر از طریق آن‌ها با سامانه کار می‌کند.</span> |
| **Frontend (Next.js and React)**<br>The web application that displays each role’s screens and requests current data from the API. | <span dir="rtl" lang="fa">**بخش کاربر یا فرانت‌اند**<br>برنامه وبی که صفحه‌های هر نقش را نمایش می‌دهد و داده‌های به‌روز را از رابط برنامه‌نویسی می‌گیرد.</span> |
| **Static export**<br>HTML, CSS and JavaScript generated during the web build. The browser fetches changing balances separately. | <span dir="rtl" lang="fa">**خروجی ایستا**<br>فایل‌هایی که هنگام ساخت برنامه وب تولید می‌شوند. مرورگر مانده‌های متغیر را جداگانه از سرور دریافت می‌کند.</span> |
| **Backend (FastAPI)**<br>The Python service that checks identity, permissions and business rules and reads or writes data. | <span dir="rtl" lang="fa">**بخش سرور یا بک‌اند**<br>سرویس پایتونی که هویت، مجوزها و قواعد کسب‌وکار را بررسی می‌کند و داده‌ها را می‌خواند یا ثبت می‌کند.</span> |
| **Application programming interface (API)**<br>The operations the web app uses to communicate with the server. | <span dir="rtl" lang="fa">**رابط برنامه‌نویسی کاربردی**<br>عملیاتی که برنامه وب از طریق آن‌ها با سرور ارتباط برقرار می‌کند.</span> |
| **API contract**<br>Agreement on operations, inputs, outputs, errors and who may make each call. | <span dir="rtl" lang="fa">**قرارداد رابط برنامه‌نویسی**<br>توافق درباره عملیات، ورودی‌ها، خروجی‌ها، خطاها و نقش‌های مجاز برای هر فراخوانی.</span> |
| **Endpoint**<br>A method and path identifying an operation. `POST /api/allocations` submits an allocation. | <span dir="rtl" lang="fa">**نقطه دسترسی**<br>ترکیب روش و مسیر که یک عملیات را مشخص می‌کند. مسیر ثبت تخصیص یکی از این عملیات است.</span> |
| **HTTP request / response**<br>A client sends a message to the server and receives a result. `GET` reads data. The proposed `POST` operations submit data. | <span dir="rtl" lang="fa">**درخواست و پاسخ وب**<br>برنامه پیام را به سرور می‌فرستد و نتیجه را دریافت می‌کند. هر فراخوانی وب می‌تواند برای خواندن یا ارسال داده باشد، از جمله ثبت درخواست غذا.</span> |
| **Identifier (ID)**<br>A reference to a specific record. `offer_id` identifies an offer and `request_id` identifies the institution’s request. | <span dir="rtl" lang="fa">**شناسه رکورد**<br>مقداری برای اشاره به یک رکورد مشخص. شناسه پیشنهاد و شناسه درخواست مؤسسه به دو رکورد جدا اشاره دارند.</span> |
| **Registration**<br>Creating an account. Under R3, donors and institutions may register themselves. An administrator grants staff roles. | <span dir="rtl" lang="fa">**ثبت‌نام**<br>ایجاد حساب کاربری. طبق پیشنهاد سوم، اهداکننده و مؤسسه خودشان ثبت‌نام می‌کنند و مدیر نقش کارکنان را تعیین می‌کند.</span> |
| **Authentication**<br>Verifying who the user is, for example when signing in. | <span dir="rtl" lang="fa">**احراز هویت**<br>بررسی اینکه کاربر چه کسی است، برای نمونه هنگام ورود به سامانه.</span> |
| **Session**<br>The signed-in state that lets the server recognize the account on later requests. | <span dir="rtl" lang="fa">**نشست کاربری**<br>وضعیت ورود که سرور از طریق آن حساب کاربر را در درخواست‌های بعدی تشخیص می‌دهد.</span> |
| **Authorization**<br>Checking whether the identified user may perform this action on this record. A donor cannot approve an offer. | <span dir="rtl" lang="fa">**بررسی مجوز دسترسی**<br>بررسی اینکه کاربر شناسایی‌شده اجازه انجام این عمل روی این رکورد را دارد یا خیر. اهداکننده مجوز تأیید غذا ندارد.</span> |
| **Record ownership**<br>The relationship between an account and its data. A donor may view their own private offers. | <span dir="rtl" lang="fa">**مالکیت رکورد**<br>رابطه حساب کاربری با داده‌های متعلق به آن. اهداکننده می‌تواند پیشنهادهای خصوصی خود را ببیند.</span> |
| **Validation**<br>Checking that input obeys the required format and rules, such as a positive quantity. | <span dir="rtl" lang="fa">**اعتبارسنجی**<br>بررسی قالب و قواعد ورودی، مانند مثبت بودن تعداد پرس‌ها.</span> |
| **PostgreSQL**<br>The relational database that stores accounts, offers, requests, decisions and allocations. | <span dir="rtl" lang="fa">**پایگاه داده رابطه‌ای پروژه**<br>سامانه نگهداری حساب‌ها، پیشنهادها، درخواست‌ها، تصمیم‌ها و تخصیص‌ها در جدول‌های مرتبط.</span> |
| **Schema**<br>The database structure, including tables, columns, relationships and constraints. | <span dir="rtl" lang="fa">**ساختار پایگاه داده**<br>تعریف جدول‌ها، ستون‌ها، رابطه‌ها و محدودیت‌های داده.</span> |
| **Migration**<br>An ordered change to the database schema. Test it on an empty database and an existing one. | <span dir="rtl" lang="fa">**مهاجرت پایگاه داده**<br>تغییری با ترتیب اجرای مشخص در ساختار پایگاه داده. آن را روی پایگاه خالی و پایگاه دارای داده بیازمایید.</span> |
| **Foreign key**<br>A reference enforcing that a related record exists. An allocation must refer to an existing offer and request. | <span dir="rtl" lang="fa">**کلید خارجی**<br>ارجاعی که وجود رکورد مرتبط را الزامی می‌کند. پیشنهاد و درخواست مربوط به تخصیص باید وجود داشته باشند.</span> |
| **Invariant**<br>A rule that must hold after every operation. Neither remaining balance may fall below zero. | <span dir="rtl" lang="fa">**شرط همواره‌برقرار**<br>قاعده‌ای که باید پس از هر عملیات برقرار باشد. هر دو مانده باید صفر یا بیشتر باشند.</span> |
| **Transaction**<br>Database operations that succeed or roll back together. One failed allocation leaves both balances intact. | <span dir="rtl" lang="fa">**تراکنش**<br>مجموعه عملیات پایگاه داده که با هم ثبت یا لغو می‌شوند. در تخصیص ناموفق هر دو مانده ثابت می‌مانند.</span> |
| **Row lock**<br>A database mechanism that makes competing updates wait. P09 locks the offer first, then the request, and rechecks both balances. | <span dir="rtl" lang="fa">**قفل سطر**<br>سازوکاری که تغییرات هم‌زمان روی یک رکورد را به نوبت اجرا می‌کند. در کارت نهم ابتدا پیشنهاد و سپس درخواست قفل می‌شود و هر دو مانده دوباره بررسی می‌شوند.</span> |

## Testing and evidence

| English | آزمون و شواهد |
|---|---:|
| **Synthetic data**<br>Invented records used for demonstrations and testing without exposing real user details. | <span dir="rtl" lang="fa">**داده ساختگی**<br>اطلاعاتی که برای آزمون و نمایش ساخته می‌شود تا اطلاعات واقعی کاربران افشا نشود.</span> |
| **Fixture**<br>A known starting state for a repeatable scenario, such as a pending offer for P08. | <span dir="rtl" lang="fa">**داده و وضعیت آماده آزمون**<br>شرایط شروع مشخص برای تکرار آزمون، مانند پیشنهاد در انتظار بررسی برای کارت هشتم.</span> |
| **Seed data**<br>Initial records loaded into a database so the team can run a scenario. | <span dir="rtl" lang="fa">**داده اولیه**<br>رکوردهایی که از پیش در پایگاه داده قرار می‌گیرند تا اجرای سناریو ممکن شود.</span> |
| **Mock response**<br>A simulated reply that lets a developer exercise the UI while the real operation is under development. | <span dir="rtl" lang="fa">**پاسخ شبیه‌سازی‌شده**<br>پاسخی ساختگی برای آزمودن رابط کاربری هنگام توسعه عملیات واقعی سرور.</span> |
| **Health check**<br>A request that reports whether a service and its required dependencies respond. Here it checks database connectivity. | <span dir="rtl" lang="fa">**بررسی سلامت سرویس**<br>درخواستی برای بررسی پاسخ‌گویی سرویس و وابستگی‌های آن. در این پروژه اتصال به پایگاه داده را می‌سنجد.</span> |
| **Smoke test**<br>A short check after deployment that the page loads and the API can reach the migrated database. | <span dir="rtl" lang="fa">**آزمون اولیه عملکرد**<br>بررسی کوتاه پس از استقرار برای اطمینان از بارگذاری صفحه و دسترسی سرور به پایگاه داده به‌روز.</span> |
| **End-to-end test (E2E)**<br>Run the full user journey across the real interface, API and database, then check the saved result. | <span dir="rtl" lang="fa">**آزمون سرتاسری**<br>اجرای مسیر کامل کاربر از رابط واقعی تا سرور و پایگاه داده و بررسی نتیجه ذخیره‌شده.</span> |
| **Concurrency test**<br>Submit overlapping operations against the same data and check that all constraints still hold. | <span dir="rtl" lang="fa">**آزمون هم‌زمانی**<br>اجرای هم‌زمان چند عملیات روی داده مشترک و بررسی اینکه همه محدودیت‌ها همچنان برقرارند.</span> |
| **Expected result**<br>The behavior specified before the test runs. A5 expects one successful allocation. | <span dir="rtl" lang="fa">**نتیجه مورد انتظار**<br>رفتاری که پیش از اجرا تعیین شده است. در سناریوی پنجم انتظار داریم یک تخصیص موفق باشد.</span> |
| **Actual result**<br>What the tester observes during a particular run. Record failures as well as successes. | <span dir="rtl" lang="fa">**نتیجه واقعی**<br>آنچه آزمونگر در یک اجرای مشخص مشاهده می‌کند. شکست‌ها و موفقیت‌ها را ثبت کنید.</span> |
| **Verification evidence**<br>A reproducible record of the revision, environment, time, tester and observed result, with a link to the output. | <span dir="rtl" lang="fa">**مدرک راستی‌آزمایی**<br>گزارشی قابل پیگیری شامل نسخه، محیط، زمان، آزمونگر، نتیجه مشاهده‌شده و پیوند خروجی.</span> |
| **Regression**<br>A previously working behavior that fails after a change. Rerun its test after fixing it. | <span dir="rtl" lang="fa">**پس‌رفت نرم‌افزار**<br>از کار افتادن رفتاری که پیش از تغییر درست کار می‌کرد. پس از اصلاح، آزمون آن را تکرار کنید.</span> |

## Version control and delivery

| English | کنترل نسخه و تحویل نرم‌افزار |
|---|---:|
| **Repository**<br>The shared project files and their change history. The team hosts it on GitHub. | <span dir="rtl" lang="fa">**مخزن پروژه**<br>فایل‌های مشترک پروژه و تاریخچه تغییرات آن‌ها. تیم آن را روی گیت‌هاب میزبانی می‌کند.</span> |
| **Branch**<br>An independent line of development within a repository. | <span dir="rtl" lang="fa">**شاخه**<br>مسیر مستقلی برای پیشبرد تغییرات در مخزن.</span> |
| **Feature branch**<br>A fresh branch from `integration` for each feature, such as `feature/p06-food-offer`. | <span dir="rtl" lang="fa">**شاخه قابلیت**<br>برای هر قابلیت، شاخه تازه‌ای از شاخه یکپارچه‌سازی ایجاد می‌شود.</span> |
| **Integration branch**<br>The shared `integration` branch collects reviewed features and supplies staging builds. | <span dir="rtl" lang="fa">**شاخه یکپارچه‌سازی**<br>شاخه مشترک برای ادغام قابلیت‌های بازبینی‌شده و ساخت نسخه محیط آزمایشی.</span> |
| **Protected main branch**<br>Under the planned rules, `main` supplies production. Release changes arrive from `integration` through an approved PR with successful checks. | <span dir="rtl" lang="fa">**شاخه اصلی محافظت‌شده**<br>طبق برنامه، شاخه اصلی ویژه محیط عملیاتی است. تغییرات از شاخه یکپارچه‌سازی با درخواست ادغام تأییدشده و بررسی‌های موفق وارد می‌شوند.</span> |
| **Commit / revision**<br>A commit records project changes. Its identifier lets the team trace a tested revision back to source. | <span dir="rtl" lang="fa">**ثبت تغییرات و شناسه نسخه**<br>هر ثبت، تغییرات پروژه را در تاریخچه نگه می‌دارد. با شناسه آن می‌توان نسخه آزموده‌شده را به کد مربوط پیوند داد.</span> |
| **Pull request (PR)**<br>A proposal to merge changes from a source branch into a target branch, with peer review and checks. | <span dir="rtl" lang="fa">**درخواست ادغام**<br>پیشنهاد انتقال تغییرات از شاخه مبدأ به شاخه مقصد همراه با بازبینی و بررسی‌های خودکار.</span> |
| **Merge**<br>Integrating accepted changes into the target branch. Verification follows on the resulting build. | <span dir="rtl" lang="fa">**ادغام**<br>وارد کردن تغییرات پذیرفته‌شده به شاخه مقصد. تیم سپس نسخه حاصل را راستی‌آزمایی می‌کند.</span> |
| **Pipeline**<br>An automated sequence that builds, tests, packages or deploys a revision. GitHub Actions runs the checks. | <span dir="rtl" lang="fa">**خط لوله خودکار**<br>مراحلی خودکار برای ساخت، آزمون، بسته‌بندی یا استقرار یک نسخه. بررسی‌ها در گیت‌هاب اکشنز اجرا می‌شوند.</span> |
| **Continuous integration (CI)**<br>Integrate small changes frequently and use automated checks to detect failures early. | <span dir="rtl" lang="fa">**یکپارچه‌سازی مداوم**<br>تغییرات کوچک را مرتب ادغام کنید تا بررسی‌های خودکار خطاها را زود آشکار کنند.</span> |
| **Continuous delivery (CD)**<br>Keep tested software ready for release. The team can choose when to release it. | <span dir="rtl" lang="fa">**تحویل مداوم نرم‌افزار**<br>نسخه آزموده‌شده را آماده انتشار نگه دارید تا تیم بتواند زمان انتشار را انتخاب کند.</span> |
| **Continuous deployment**<br>Automatically deploy changes that pass the required checks to the configured environment. | <span dir="rtl" lang="fa">**استقرار مداوم**<br>تغییراتی که بررسی‌های لازم را با موفقیت می‌گذرانند، به‌طور خودکار در محیط تعیین‌شده مستقر می‌شوند.</span> |
| **Build**<br>The process of converting source code into runnable software, or the version produced by that process. | <span dir="rtl" lang="fa">**ساخت یا نسخه ساخته‌شده**<br>فرایند تبدیل کد به نرم‌افزار قابل اجرا یا نسخه حاصل از آن فرایند.</span> |
| **Release artifact**<br>The packaged output selected for deployment and verification. | <span dir="rtl" lang="fa">**بسته انتشار**<br>خروجی بسته‌بندی‌شده‌ای که برای استقرار و راستی‌آزمایی انتخاب می‌شود.</span> |
| **Checksum**<br>A value calculated from the artifact to check that two copies contain the same bytes. | <span dir="rtl" lang="fa">**مقدار وارسی**<br>مقداری محاسبه‌شده از محتوای بسته برای بررسی یکسان بودن دو نسخه از آن.</span> |
| **Local environment**<br>A developer’s own machine and test services used for early checks. | <span dir="rtl" lang="fa">**محیط محلی**<br>رایانه توسعه‌دهنده و سرویس‌های آزمایشی او برای بررسی‌های اولیه.</span> |
| **Staging**<br>A shared test environment where the team and TAs can verify a release candidate. | <span dir="rtl" lang="fa">**محیط پیش‌تولید یا آزمایشی**<br>محیطی مشترک که تیم و دستیاران درس نسخه آماده انتشار را در آن بررسی می‌کنند.</span> |
| **Production**<br>The environment serving real users. | <span dir="rtl" lang="fa">**محیط عملیاتی**<br>محیطی که به کاربران واقعی خدمت می‌دهد.</span> |
| **Deployment**<br>Installing and running a particular build in a target environment. | <span dir="rtl" lang="fa">**استقرار**<br>نصب و اجرای نسخه‌ای مشخص در محیط مقصد.</span> |
| **Release**<br>Making a verified version available to its intended users. | <span dir="rtl" lang="fa">**انتشار**<br>در دسترس قرار دادن نسخه تأییدشده برای کاربران هدف.</span> |
| **Rollback**<br>Restoring a known working version after failure. Check compatibility with the current database schema first. | <span dir="rtl" lang="fa">**بازگشت به نسخه سالم**<br>بازیابی نسخه سالم قبلی پس از خرابی. ابتدا سازگاری آن با ساختار فعلی پایگاه داده را بررسی کنید.</span> |

## AI-assisted development

| English | توسعه با کمک هوش مصنوعی |
|---|---:|
| **Shared AI tool**<br>The single AI tool used by all five team members. The team records its choice and one example per member in P01. | <span dir="rtl" lang="fa">**ابزار هوش مصنوعی مشترک**<br>یک ابزار واحد که هر پنج عضو تیم استفاده می‌کنند. انتخاب تیم و یک نمونه استفاده هر نفر در کارت اول ثبت می‌شود.</span> |
| **AI agent**<br>An assistant that can use tools to carry out an assigned task. The human owner checks the result. | <span dir="rtl" lang="fa">**عامل هوش مصنوعی**<br>دستیاری که برای انجام کار مشخص از ابزارها استفاده می‌کند. مسئول انسانی کارت نتیجه را بررسی می‌کند.</span> |
| **Project instructions**<br>Team conventions and local instructions that guide work on a card. | <span dir="rtl" lang="fa">**دستورالعمل پروژه**<br>توافق‌های تیم و دستورهای محلی که شیوه انجام کار روی کارت را مشخص می‌کنند.</span> |
| **Prompt**<br>The request given to an assistant, including context, constraints and the desired result. | <span dir="rtl" lang="fa">**درخواست از دستیار یا پرامپت**<br>متنی که زمینه، محدودیت‌ها و نتیجه مورد انتظار را برای دستیار توضیح می‌دهد.</span> |
| **Peer review**<br>A teammate independently checks the change against the card criteria and records findings. | <span dir="rtl" lang="fa">**بازبینی هم‌تیمی**<br>عضو دیگری از تیم به‌طور مستقل تغییرات را با معیارهای کارت مقایسه و یافته‌ها را ثبت می‌کند.</span> |

## Worked examples

| English | فارسی |
|---|---:|
| **A1 · Two balances**<br>Offer 30 and request 20. Approval and matching leave 30 and 20. Allocating 20 leaves **10 available and 0 outstanding**. The offer is partly allocated and the request is fully allocated. Physical delivery is still unknown. | <span dir="rtl" lang="fa">**مثال اول · دو مانده**<br>پیشنهاد ۳۰ پرس و درخواست ۲۰ پرس است. پس از تأیید و تطبیق، اعداد همچنان ۳۰ و ۲۰ هستند. با تخصیص ۲۰ پرس، **۱۰ پرس موجودی و صفر پرس نیاز** باقی می‌ماند. بخشی از پیشنهاد و تمام درخواست تخصیص یافته است. مقدار تحویل واقعی هنوز مشخص نیست.</span> |
| **A4 · Exact cutoff**<br>At 10:00 Tehran time, the institution can receive from 11:00 to 12:00. If pickup ends at 11:00, R2 blocks allocation. If pickup ends at 11:30, the time check passes until 11:30, provided other conditions hold. | <span dir="rtl" lang="fa">**مثال چهارم · لحظه پایان مهلت**<br>ساعت ۱۰ به وقت تهران است. مؤسسه از ساعت ۱۱ تا ۱۲ امکان دریافت دارد. اگر مهلت دریافت از اهداکننده ساعت ۱۱ باشد، طبق قاعده دوم تخصیص مجاز نیست. اگر مهلت ساعت ۱۱:۳۰ باشد، با رعایت سایر شروط، تا پیش از ساعت ۱۱:۳۰ امکان تخصیص وجود دارد.</span> |
| **A5 · Concurrent allocation**<br>Two coordinators each try to allocate 20 portions from one offer of 30 to two different requests. One succeeds. The other attempt fails because only 10 portions remain. The system records one allocation of 20. | <span dir="rtl" lang="fa">**مثال پنجم · تخصیص هم‌زمان**<br>دو هماهنگ‌کننده هم‌زمان می‌خواهند از یک پیشنهاد ۳۰ پرسی، هر کدام ۲۰ پرس به یک درخواست جداگانه تخصیص دهند. فقط یکی موفق می‌شود. تلاش دیگر رد می‌شود، زیرا فقط ۱۰ پرس باقی مانده است. سامانه تنها یک تخصیص ۲۰ پرسی ثبت می‌کند.</span> |
| **WIP · Full team capacity**<br>Two cards in progress, two in review and one in verification total five active cards. Finish verification before pulling another card. A blocked card in Review still counts. | <span dir="rtl" lang="fa">**مثال برد · تکمیل ظرفیت تیم**<br>دو کارت در حال انجام، دو کارت در بازبینی و یک کارت در راستی‌آزمایی، یعنی پنج کارت فعال. پیش از برداشتن کار جدید، راستی‌آزمایی را تمام کنید. کارت مسدود در ستون بازبینی هم شمرده می‌شود.</span> |

[Vision and proposed rules · چشم‌انداز و قواعد پیشنهادی](vision.md) · [Team roles · نقش‌های تیم](../process/team.md) · [Work items · اقلام کاری](../process/work-items.md) · [WIP limits · سقف کار هم‌زمان](../process/wip-limits.md) · [Proof scenarios · سناریوهای اثبات معماری](../architecture/proof.md) · [Delivery plan · برنامه تحویل](../operations/ci-cd.md) · [Phase 1 index · فهرست فاز اول](../README.md)
