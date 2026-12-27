from .build import item, page, section
from .boys import FAQ

SERVICES = page(
    "services", "services", icon="services", color="yellow",
    nav=("Services", "الخدمات"),
    meta_title=("Kids Salon Services in Abu Dhabi | Stories Kids Salon", "خدمات صالون للاطفال في أبوظبي | ستوريز كيدز صالون"),
    meta_desc=("Haircuts, braids, nails and hair care for boys and girls at Stories Kids Salon, My Town Center MBZ. See services, timings and prices, then book online.",
               "قصات شعر اطفال وضفائر وأظافر وعناية بالشعر للأولاد والبنات في ستوريز كيدز صالون، ماي تاون سنتر. شاهد الخدمات والمدد والأسعار واحجز أونلاين."),
    h1=("Kids Salon *Services* for Boys and Girls in Abu Dhabi", "*خدمات* صالون الأطفال للأولاد والبنات في أبوظبي"),
    intro=("At Stories Kids Salon, every service is designed for children. Whether your child needs a quick trim before school, a neat cut for a family event or a simple nail tidy, you'll find it here - with clear timings and prices, so you know exactly what to expect before you book.\n\nWe're a salon for kids at My Town Center, Mohamed Bin Zayed City - a salon kids and parents can visit any day of the week, from {hours_text}.",
           "في ستوريز كيدز صالون، كل خدمة مصممة للأطفال. سواء احتاج طفلك تهذيبًا سريعًا قبل المدرسة، أو قصة مرتبة لمناسبة عائلية، أو ترتيبًا بسيطًا للأظافر، ستجده هنا مع مدد وأسعار واضحة، لتعرف ما الذي تتوقعه قبل الحجز.\n\nنحن صالون للأطفال في ماي تاون سنتر، مدينة محمد بن زايد، يمكن للأطفال والأهالي زيارته أي يوم في الأسبوع من {hours_text}."),
    image="img/salon-chair.jpg", alt=("Haircut chair at Stories Kids Salon", "كرسي القص في ستوريز كيدز صالون"),
    sections=[
        section("services", ("How Our Services *Are Organised*", "كيف *قسمنا خدماتنا*"),
            ("We group our services first by boys and girls, and then into three types - hair, nails and hair treatments. Choose the section that fits your child to see full details, timings and prices.",
             "نقسم خدماتنا أولًا إلى أولاد وبنات، ثم إلى ثلاثة أنواع: الشعر والأظافر وعلاجات الشعر. اختر القسم الذي يناسب طفلك لترى التفاصيل والمدد والأسعار كاملة.")),
        section("cards", ("Boys' *Services*", "خدمات *الأولاد*"),
            ("From a baby's first shave to a sharp school cut, our [boys' services](/services/boys/) cover everyday grooming for young boys.", "من أول حلاقة للرضيع إلى قصة المدرسة المرتبة، تغطي [خدمات الأولاد](/services/boys/) العناية اليومية للأولاد الصغار."), items=[
            item(("Hair", "الشعر"), ("Haircuts, trims, hair lining, washes, blow-dries, Shave for Baby (machine) and hair spray colour. A boys' haircut takes about 20 minutes. See [boys' haircuts and hair services](/services/boys/hair/).", "قص وتهذيب وتحديد وغسيل وتجفيف وحلاقة الرضع بالماكينة وسبراي ألوان الشعر. تستغرق قصة الأولاد حوالي 20 دقيقة. شاهد [قصات وخدمات شعر الأولاد](/services/boys/hair/).")),
            item(("Nails", "الأظافر"), ("A quick nail cut and file, plus manicure and pedicure cleaning to keep hands and feet neat. See [nail care for boys](/services/boys/nails/).", "قص وبرد سريع للأظافر، وتنظيف مانيكير وباديكير للحفاظ على ترتيب اليدين والقدمين. شاهد [العناية بأظافر الأولاد](/services/boys/nails/).")),
            item(("Hair Treatment", "علاج الشعر"), ("A 30-minute hair mask that conditions and cares for your son's hair. See [boys' hair treatment](/services/boys/hair-treatment/).", "ماسك مدته 30 دقيقة يرطب شعر ابنك ويعتني به. شاهد [علاج شعر الأولاد](/services/boys/hair-treatment/).")),
        ]),
        section("cards", ("Girls' *Services*", "خدمات *البنات*"),
            ("Our [girls' services](/services/girls/) range from simple trims to styling for birthdays, Eid and family celebrations.", "تتنوع [خدمات البنات](/services/girls/) من التهذيب البسيط إلى التصفيف لأعياد الميلاد والعيد والاحتفالات العائلية."), items=[
            item(("Hair", "الشعر"), ("Haircuts, trims, fringes, washes, braids, hair wraps, hair tinsel, blow-dries, and curling or straightening. If you're looking for braids for kids or kids hairstyles for girls, this is the place to start. See [girls' hair services](/services/girls/hair/).", "قص وتهذيب وغرة وغسيل وضفائر ولفات وخيوط لامعة وتجفيف وتمويج أو تنعيم. إذا كنت تبحث عن ضفائر بنات أو تسريحات بنات صغار، فابدأ من هنا. شاهد [خدمات شعر البنات](/services/girls/hair/).")),
            item(("Nails", "الأظافر"), ("Manicures and pedicures with or without polish, cut and file, shape with polish, polish changes and nail art stickers. See [nails for girls](/services/girls/nails/).", "مانيكير وباديكير مع طلاء أو بدونه، وقص وبرد، وتشكيل مع طلاء، وتغيير الطلاء وملصقات الأظافر. شاهد [أظافر البنات](/services/girls/nails/).")),
            item(("Hair Treatment", "علاج الشعر"), ("A one-hour conditioning hair mask for girls. See [girls' hair treatment](/services/girls/hair-treatment/).", "ماسك ترطيب مدته ساعة للبنات. شاهد [علاج شعر البنات](/services/girls/hair-treatment/).")),
        ]),
        section("text", ("Services for *Babies and Toddlers*", "خدمات *الرضع والصغار*"),
            ("A first haircut is a big step for your little one. Our Shave for Baby (machine) service takes around 30 minutes, which gives your baby time to settle. For toddlers, a short trim is often an easier first step than a full cut. We welcome newborns too - please call us and we'll help you choose the right service for your baby.",
             "أول قصة شعر خطوة كبيرة لصغيرك. تستغرق حلاقة الرضع بالماكينة حوالي 30 دقيقة، فيأخذ طفلك وقته ليهدأ. وللصغار، غالبًا يكون التهذيب القصير بداية أسهل من القصة الكاملة. نرحب بحديثي الولادة أيضًا، اتصل بنا ونساعدك على اختيار الخدمة المناسبة لطفلك."),
            alt=("Baby's first haircut", "أول قصة شعر للرضيع")),
        section("cards", ("Choosing the Right Service *for Your Child*", "كيف تختار الخدمة المناسبة *لطفلك*"), ("Not sure what to book? These common situations may help.", "لست متأكدًا ماذا تحجز؟ هذه الحالات الشائعة قد تساعدك."), items=[
            item(("Hair Is Getting Into Their Eyes", "الشعر يصل إلى العينين"), ("A trim keeps the current style but tidies the length. For girls, a fringe trim is a quick option between full haircuts.", "التهذيب يحافظ على القصة الحالية ويرتب الطول. وللبنات، قص الغرة خيار سريع بين القصات الكاملة.")),
            item(("You Want a Completely New Look", "تريد إطلالة جديدة تمامًا"), ("Book a haircut. Your stylist will talk through the style with you before starting, so you're both happy with the plan.", "احجز قصة شعر. يشرح لك المصفف القصة قبل البدء، لتكونا راضيين عن الخطة.")),
            item(("There's a Special Occasion Coming Up", "لديكم مناسبة خاصة"), ("A blow-dry, braid, or curling and straightening service can finish a look for a party, photo day or celebration. Book a little earlier than usual on busy holiday weeks.", "التجفيف أو الضفائر أو التمويج والتنعيم يكمل الإطلالة لحفلة أو يوم تصوير أو احتفال. احجز أبكر من المعتاد في أسابيع الأعياد المزدحمة.")),
            item(("Your Child's Nails Need Attention", "أظافر طفلك تحتاج عناية"), ("A cut and file is the quickest option. A manicure or pedicure includes cleaning as well as shaping.", "القص والبرد هو الخيار الأسرع. والمانيكير أو الباديكير يشمل التنظيف مع التشكيل.")),
        ]),
        section("text", ("Packages and *Gift Vouchers*", "الباقات *وقسائم الهدايا*"),
            ("If your child visits regularly, you can buy a package of services through our Fresha page. You can also send a gift voucher for future visits - a thoughtful present for birthdays.",
             "إذا كان طفلك يزورنا بانتظام، يمكنك شراء باقة خدمات من صفحتنا على Fresha. ويمكنك أيضًا إرسال قسيمة هدية لزيارات قادمة، وهي هدية جميلة لأعياد الميلاد.")),
        section("faq", FAQ, items=[
            item(("Can I book services for two children at the same time?", "هل يمكنني حجز خدمات لطفلين في الوقت نفسه؟"), ("Yes - Fresha lets you book a group appointment for more than one person. Please confirm same-time availability, as it depends on the team on duty.", "نعم، يتيح لك Fresha حجز موعد جماعي لأكثر من شخص. يرجى التأكد من توفر الوقت نفسه، لأنه يعتمد على الفريق الموجود.")),
            item(("Are your prices listed online?", "هل أسعاركم موضحة أونلاين؟"), ("Yes. Each service page shows the timing and price, and the same details appear when you book through Fresha.", "نعم. تعرض صفحة كل خدمة المدة والسعر، وتظهر التفاصيل نفسها عند الحجز عبر Fresha.")),
        ]),
        section("cta", ("Ready *to Book?*", "جاهز *للحجز؟*"), ("Pick a service, choose a time and get instant confirmation. If you have a question before booking, our [Contact](/contact/) page has all our details.", "اختر الخدمة والوقت ويصلك تأكيد فوري. وإذا كان لديك سؤال قبل الحجز، تجد كل بياناتنا في صفحة [تواصل معنا](/contact/).")),
    ],
)

about = page(
    "about", "about-us", icon="story", color="pink",
    nav=("About Us", "من نحن"),
    meta_title=("About Stories Kids Salon | Kids Salon in Abu Dhabi", "من نحن | ستوريز كيدز صالون، صالون اطفال في أبوظبي"),
    meta_desc=("Stories Kids Salon has cared for children's hair in Abu Dhabi since 2022. Meet our team at My Town Center, MBZ City, and see what a visit is like.",
               "يعتني ستوريز كيدز صالون بشعر الأطفال في أبوظبي منذ 2022. تعرف على فريقنا في ماي تاون سنتر، مدينة محمد بن زايد، وكيف تكون الزيارة."),
    h1=("About *Stories Kids Salon*, a Kids Salon in Abu Dhabi", "عن *ستوريز كيدز صالون*، صالون أطفال في أبوظبي"),
    intro=("Stories Kids Salon has been looking after children's hair in Abu Dhabi since 2022. Today you'll find us at My Town Center in Mohamed Bin Zayed City, where our team cares for babies, toddlers and school-age boys and girls every day of the week.",
           "يعتني ستوريز كيدز صالون بشعر الأطفال في أبوظبي منذ عام 2022. تجدنا اليوم في ماي تاون سنتر بمدينة محمد بن زايد، حيث يعتني فريقنا بالرضع والصغار والأولاد والبنات في سن المدرسة كل أيام الأسبوع."),
    image="img/salon-arch.jpg", alt=("Colourful arches at Stories Kids Salon", "الأقواس الملونة في ستوريز كيدز صالون"),
    sections=[
        section("text", ("Our *Story*", "*قصتنا*"),
            ("Stories began with a simple idea: a haircut should be something children look forward to, not something they dread. The Stories Kids Salon name has welcomed families in Abu Dhabi since 2022, and our home is now My Town Center, MBZ City.\n\nEvery child who sits in our chairs has their own story - a first haircut, a new school year, a birthday, a wedding or simply a tidy-up after the holidays. We wanted a place where each of those moments feels calm, friendly and a little bit special.",
             "بدأت ستوريز بفكرة بسيطة: أن تكون قصة الشعر شيئًا ينتظره الأطفال، لا شيئًا يخافونه. يستقبل اسم ستوريز كيدز صالون العائلات في أبوظبي منذ 2022، ومقرنا الآن في ماي تاون سنتر، مدينة محمد بن زايد.\n\nكل طفل يجلس على كراسينا لديه قصته: أول قصة شعر، سنة دراسية جديدة، عيد ميلاد، عرس، أو مجرد ترتيب بعد الإجازة. أردنا مكانًا تكون فيه كل لحظة من هذه هادئة وودودة ومميزة قليلًا.")),
        section("why", ("What *We Believe*", "بماذا *نؤمن*"), ("We want to build each child's confidence through stylish hairstyles, a welcoming space and a knowledgeable team. In practice, that means:", "نريد أن نبني ثقة كل طفل من خلال تسريحات أنيقة ومكان مرحّب وفريق يعرف عمله. وهذا يعني عمليًا:"), items=[
            item(("Children first", "الأطفال أولًا"), ("Our services, timings and approach are planned around how young children feel and how long they can sit.", "خدماتنا ومددنا وأسلوبنا مخططة حسب شعور الأطفال الصغار وقدرتهم على الجلوس."), icon="story"),
            item(("Their pace, not ours", "على راحتهم لا راحتنا"), ("We work around wriggles and pause for breaks. If a child is too tired or upset, we may suggest finishing another day rather than rushing.", "نتعامل مع الحركة ونتوقف للاستراحة. وإذا كان الطفل متعبًا أو منزعجًا جدًا، قد نقترح الإكمال في يوم آخر بدل الاستعجال."), icon="timings"),
            item(("Parents close by", "الأهل قريبون"), ("You're welcome to stand near your child during the service.", "يمكنك الوقوف قريبًا من طفلك خلال الخدمة."), icon="customers"),
            item(("Clear, upfront prices", "أسعار واضحة مسبقًا"), ("Every service, duration and price is listed online before you book.", "كل خدمة ومدتها وسعرها موضحة أونلاين قبل الحجز."), icon="prices"),
            item(("Listening first", "نستمع أولًا"), ("We agree the style with you and your child before we start.", "نتفق على القصة معك ومع طفلك قبل أن نبدأ."), icon="contact"),
        ]),
        section("text", ("A Space *Designed for Children*", "مكان *مصمم للأطفال*"),
            ("Our salon is bright and cheerful, decorated in butter yellow, seafoam green, dusty pink and cobalt blue. We have four haircut chairs and a separate hair-washing station. Children can watch something on an iPad during their service, with ad-free viewing, and parents can relax in the seating area at reception.\n\nAn air purifier runs in the reception area, and a compact hair vacuum clears loose hair after a cut, so children leave without itchy bits down their collar. When available, younger children can enjoy a little supervised bath-time play at the wash station.",
             "صالوننا مشرق ومبهج بألوان الأصفر الزبدي والأخضر البحري والوردي الهادئ والأزرق. لدينا أربعة كراسي للقص وركن منفصل لغسيل الشعر. يمكن للأطفال مشاهدة ما يحبون على iPad بدون إعلانات خلال الخدمة، ويرتاح الأهالي في منطقة الجلوس عند الاستقبال.\n\nيعمل جهاز تنقية هواء في منطقة الاستقبال، وتزيل مكنسة شعر صغيرة الشعر المتساقط بعد القص، فيخرج الأطفال بدون شعر مزعج داخل الياقة. وعند توفره، يستمتع الصغار بلعب مائي بسيط تحت إشرافنا عند ركن الغسيل."),
            image="img/salon.jpg", alt=("Inside Stories Kids Salon", "داخل ستوريز كيدز صالون")),
        section("gallery", ("Inside the *Salon*", "داخل *الصالون*"), items=[
            item(("Haircut chair", "كرسي القص"), image="img/salon-chair.jpg"), item(("Styling area", "منطقة التصفيف"), image="img/salon.jpg"), item(("Colourful arches", "الأقواس الملونة"), image="img/salon-arch.jpg")]),
        section("text", ("Meet *Our Team*", "تعرف على *فريقنا*"),
            ("Our team of five stylists and a receptionist works only with children. Between them, they look after everything from a newborn's first haircut to braids, princess hairstyles and nail care.",
             "يعمل فريقنا المكون من خمسة مصففين وموظفة استقبال مع الأطفال فقط. ويعتنون معًا بكل شيء، من أول قصة شعر للمولود إلى الضفائر وتسريحات الأميرات والعناية بالأظافر."),
            alt=("The Stories Kids Salon team", "فريق ستوريز كيدز صالون")),
        section("reviews", ("What *Parents Say*", "ماذا يقول *الأهالي*"), ("Parents' reviews on Fresha and Google often mention neat, well-shaped results and a patient, gentle approach with babies and toddlers.", "يذكر الأهالي في تقييماتهم على Fresha وGoogle النتائج المرتبة والأسلوب الصبور واللطيف مع الرضع والصغار.")),
        section("cards", ("Our *Services*", "*خدماتنا*"), ("We offer haircuts, trims, styling, nail care and hair treatments, grouped for boys and girls. See every service and price on our [kids salon services](/services/) page.", "نقدم القص والتهذيب والتصفيف والعناية بالأظافر وعلاجات الشعر، مقسمة للأولاد والبنات. شاهد كل خدمة وسعرها في صفحة [خدمات صالون الأطفال](/services/)."), items=[
            item(("Boys' services", "خدمات الأولاد"), ("Haircuts, trims, hair lining, baby machine haircuts, nail care and a hair mask treatment. See [boys' services](/services/boys/).", "قص وتهذيب وتحديد وحلاقة الرضع بالماكينة وعناية بالأظافر وماسك للشعر. شاهد [خدمات الأولاد](/services/boys/).")),
            item(("Girls' services", "خدمات البنات"), ("Haircuts, fringes, braids, princess hairstyles, manicures, pedicures, polish and nail art. See [girls' services](/services/girls/).", "قص وغرة وضفائر وتسريحات أميرات ومانيكير وباديكير وطلاء ورسم أظافر. شاهد [خدمات البنات](/services/girls/).")),
        ]),
        section("visit", ("*Visit* Us", "*زورونا*"), ("For directions and a map, visit our [Contact](/contact/) page.", "لمعرفة الطريق والخريطة، تفضل بزيارة صفحة [تواصل معنا](/contact/).")),
    ],
)

contact = page(
    "contact", "contact", icon="contact", color="mint",
    nav=("Contact", "تواصل معنا"),
    meta_title=("Contact Stories Kids Salon | My Town Center, MBZ City", "تواصل معنا | ستوريز كيدز صالون، مدينة محمد بن زايد"),
    meta_desc=("Find Stories Kids Salon at My Town Center, Mohamed Bin Zayed City, Abu Dhabi. Address, map, phone, opening hours and online booking.",
               "تجد ستوريز كيدز صالون في ماي تاون سنتر، مدينة محمد بن زايد، أبوظبي. العنوان والخريطة والهاتف وأوقات العمل والحجز أونلاين."),
    h1=("*Contact* Stories Kids Salon in Abu Dhabi", "*تواصل* مع ستوريز كيدز صالون في أبوظبي"),
    intro=("Have a question before booking, or planning a newborn haircut? Call us, send a message or visit us at My Town Center. We're open every day from {hours_text}, and walk-ins are welcome when a team member is free.",
           "لديك سؤال قبل الحجز، أو تخطط لحلاقة شعر المولود؟ اتصل بنا أو أرسل رسالة أو زرنا في ماي تاون سنتر. نفتح يوميًا من {hours_text}، ونرحب بكم بدون موعد عند توفر أحد أفراد الفريق."),
    alt=("Stories Kids Salon entrance", "مدخل ستوريز كيدز صالون"),
    sections=[
        section("visit", ("Find Us in *Mohamed Bin Zayed City*", "زورونا في *مدينة محمد بن زايد*")),
        section("contact", ("Send Us a *Message*", "أرسل لنا *رسالة*"), ("For appointments, booking on Fresha is faster and confirmed instantly.", "للمواعيد، الحجز على Fresha أسرع ويتم تأكيده فورًا.")),
    ],
)

blog = page(
    "blog", "blog", icon="school", color="yellow", published=False,
    nav=("Blog", "المدونة"),
    meta_title=("Tips for Parents | Stories Kids Salon Blog", "نصائح للأهل | مدونة ستوريز كيدز صالون"),
    meta_desc=("Simple advice for parents on children's haircuts, hair care and first salon visits, from Stories Kids Salon in Abu Dhabi.", "نصائح بسيطة للأهل عن قصات شعر الأطفال والعناية بالشعر وأول زيارة للصالون، من ستوريز كيدز صالون في أبوظبي."),
    h1=("Tips for *Parents*", "نصائح *للأهل*"),
    intro=("Simple advice on children's haircuts, hair care and first salon visits.", "نصائح بسيطة عن قصات شعر الأطفال والعناية بالشعر وأول زيارة للصالون."),
    sections=[section("blog")],
)

# Hidden drafts. The salon's legal adviser should approve them before publishing.
privacy = page(
    "privacy", "privacy-policy", published=False,
    nav=("Privacy Policy", "سياسة الخصوصية"),
    meta_title=("Privacy Policy | Stories Kids Salon", "سياسة الخصوصية | ستوريز كيدز صالون"),
    meta_desc=("How Stories Kids Salon handles the information you share on this website.", "كيف يتعامل ستوريز كيدز صالون مع المعلومات التي تشاركها في هذا الموقع."),
    h1=("Privacy Policy", "سياسة الخصوصية"),
    intro=("This page explains what information this website collects and how we use it.", "توضح هذه الصفحة المعلومات التي يجمعها هذا الموقع وكيف نستخدمها."),
    sections=[
        section("text", ("Information we collect", "المعلومات التي نجمعها"), ("When you send the form on our Contact page, we receive your name, phone number and message. Please do not include medical or other sensitive details about your child.", "عند إرسال النموذج في صفحة التواصل، نستلم اسمك ورقم هاتفك ورسالتك. يرجى عدم كتابة تفاصيل طبية أو حساسة عن طفلك.")),
        section("text", ("How we use it", "كيف نستخدمها"), ("We use these details only to answer you.", "نستخدم هذه البيانات للرد عليك فقط.")),
        section("text", ("Booking and other services", "الحجز والخدمات الأخرى"), ("Appointments and online payments are handled by Fresha under its own privacy policy. Our map is provided by Google and our fonts are loaded from Google.", "تتم المواعيد والدفع أونلاين عبر Fresha وفق سياسة الخصوصية الخاصة بها. الخريطة مقدمة من Google، ويتم تحميل الخطوط من Google.")),
        section("text", ("Your questions", "أسئلتك"), ("To ask about your details or have them deleted, call us on {phone}.", "للسؤال عن بياناتك أو طلب حذفها، اتصل بنا على {phone}.")),
    ],
)

terms = page(
    "terms", "terms-conditions", published=False,
    nav=("Terms and Conditions", "الشروط والأحكام"),
    meta_title=("Terms and Conditions | Stories Kids Salon", "الشروط والأحكام | ستوريز كيدز صالون"),
    meta_desc=("Terms for using the Stories Kids Salon website and booking a visit.", "شروط استخدام موقع ستوريز كيدز صالون وحجز الزيارة."),
    h1=("Terms and Conditions", "الشروط والأحكام"),
    intro=("Terms for using this website and booking a visit.", "شروط استخدام هذا الموقع وحجز الزيارة."),
    sections=[
        section("text", ("Bookings and payments", "الحجوزات والدفع"), ("Appointments are booked and confirmed through Fresha. {payment}", "يتم حجز المواعيد وتأكيدها عبر Fresha. {payment}")),
        section("text", ("Contact", "التواصل"), ("Questions about these terms? Call us on {phone}.", "لديك سؤال عن هذه الشروط؟ اتصل بنا على {phone}.")),
    ],
)

OTHER = [about, contact, blog, privacy, terms]
