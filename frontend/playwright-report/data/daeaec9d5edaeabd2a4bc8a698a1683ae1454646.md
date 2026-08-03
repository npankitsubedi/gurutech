# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: accessibility.spec.ts >> Accessibility - WCAG AA Compliance >> homepage passes axe-core WCAG AA checks
- Location: e2e/accessibility.spec.ts:5:7

# Error details

```
Error: expect(received).toEqual(expected) // deep equality

- Expected  -   1
+ Received  + 185

- Array []
+ Array [
+   Object {
+     "description": "Ensure aria-hidden elements are not focusable nor contain focusable elements",
+     "help": "ARIA hidden element must not be focusable or contain focusable elements",
+     "helpUrl": "https://dequeuniversity.com/rules/axe/4.12/aria-hidden-focus?application=playwright",
+     "id": "aria-hidden-focus",
+     "impact": "serious",
+     "nodes": Array [
+       Object {
+         "all": Array [
+           Object {
+             "data": null,
+             "id": "focusable-disabled",
+             "impact": "serious",
+             "message": "Focusable content should be disabled or be removed from the DOM",
+             "relatedNodes": Array [
+               Object {
+                 "html": "<button type=\"button\" class=\"absolute top-4 right-4 w-[44px] h-[44px] flex items-center justify-center\" aria-label=\"Close navigation menu\">",
+                 "target": Array [
+                   ".top-4",
+                 ],
+               },
+             ],
+           },
+           Object {
+             "data": null,
+             "id": "focusable-not-tabbable",
+             "impact": "serious",
+             "message": "Focusable content should have tabindex=\"-1\" or be removed from the DOM",
+             "relatedNodes": Array [
+               Object {
+                 "html": "<a href=\"#services\" class=\"font-[var(--font-jetbrains-mono)] text-[24px] py-[12px] px-[16px] min-h-[44px] flex items-center transition-colors duration-200 outline-none focus-visible:ring-2 rounded\" style=\"color:var(--color-text-primary)\">Services</a>",
+                 "target": Array [
+                   ".font-\\[var\\(--font-jetbrains-mono\\)\\].text-\\[24px\\][href$=\"#services\"]",
+                 ],
+               },
+               Object {
+                 "html": "<a href=\"#sectors\" class=\"font-[var(--font-jetbrains-mono)] text-[24px] py-[12px] px-[16px] min-h-[44px] flex items-center transition-colors duration-200 outline-none focus-visible:ring-2 rounded\" style=\"color:var(--color-text-primary)\">Sectors</a>",
+                 "target": Array [
+                   ".font-\\[var\\(--font-jetbrains-mono\\)\\].text-\\[24px\\][href$=\"#sectors\"]",
+                 ],
+               },
+               Object {
+                 "html": "<a href=\"#case-studies\" class=\"font-[var(--font-jetbrains-mono)] text-[24px] py-[12px] px-[16px] min-h-[44px] flex items-center transition-colors duration-200 outline-none focus-visible:ring-2 rounded\" style=\"color:var(--color-text-primary)\">Case Studies</a>",
+                 "target": Array [
+                   ".font-\\[var\\(--font-jetbrains-mono\\)\\].text-\\[24px\\].py-\\[12px\\]:nth-child(3)",
+                 ],
+               },
+               Object {
+                 "html": "<a href=\"#about\" class=\"font-[var(--font-jetbrains-mono)] text-[24px] py-[12px] px-[16px] min-h-[44px] flex items-center transition-colors duration-200 outline-none focus-visible:ring-2 rounded\" style=\"color:var(--color-text-primary)\">About</a>",
+                 "target": Array [
+                   ".font-\\[var\\(--font-jetbrains-mono\\)\\].text-\\[24px\\][href$=\"#about\"]",
+                 ],
+               },
+               Object {
+                 "html": "<a href=\"#contact\" class=\"font-[var(--font-jetbrains-mono)] text-[24px] py-[12px] px-[16px] min-h-[44px] flex items-center transition-colors duration-200 outline-none focus-visible:ring-2 rounded\" style=\"color:var(--color-text-primary)\">Contact</a>",
+                 "target": Array [
+                   ".font-\\[var\\(--font-jetbrains-mono\\)\\].text-\\[24px\\].py-\\[12px\\]:nth-child(5)",
+                 ],
+               },
+               Object {
+                 "html": "<a href=\"#contact\" class=\"mt-10 inline-flex it...\" style=\"font-family:var(--fo...\">",
+                 "target": Array [
+                   ".mt-10",
+                 ],
+               },
+             ],
+           },
+         ],
+         "any": Array [],
+         "failureSummary": "Fix all of the following:
+   Focusable content should be disabled or be removed from the DOM
+   Focusable content should have tabindex=\"-1\" or be removed from the DOM",
+         "html": "<div id=\"mobile-menu\" class=\"fixed inset-0 z-[55] transition-opacity duration-300 lg:hidden opacity-0 pointer-events-none\" style=\"background:rgba(3,5,12,0.97)\" aria-hidden=\"true\" role=\"dialog\" aria-modal=\"true\" aria-label=\"Mobile navigation menu\">",
+         "impact": "serious",
+         "none": Array [],
+         "target": Array [
+           "#mobile-menu",
+         ],
+       },
+     ],
+     "tags": Array [
+       "cat.name-role-value",
+       "wcag2a",
+       "wcag412",
+       "TTv5",
+       "TT6.a",
+       "EN-301-549",
+       "EN-9.4.1.2",
+       "RGAAv4",
+       "RGAA-10.8.1",
+     ],
+   },
+   Object {
+     "description": "Ensure the contrast between foreground and background colors meets WCAG 2 AA minimum contrast ratio thresholds",
+     "help": "Elements must meet minimum color contrast ratio thresholds",
+     "helpUrl": "https://dequeuniversity.com/rules/axe/4.12/color-contrast?application=playwright",
+     "id": "color-contrast",
+     "impact": "serious",
+     "nodes": Array [
+       Object {
+         "all": Array [],
+         "any": Array [
+           Object {
+             "data": Object {
+               "bgColor": "#023d52",
+               "contrastRatio": 1.23,
+               "expectedContrastRatio": "4.5:1",
+               "fgColor": "#022d3e",
+               "fontSize": "10.5pt (14px)",
+               "fontWeight": "normal",
+               "messageKey": null,
+             },
+             "id": "color-contrast",
+             "impact": "serious",
+             "message": "Element has insufficient color contrast of 1.23 (foreground color: #022d3e, background color: #023d52, font size: 10.5pt (14px), font weight: normal). Expected contrast ratio of 4.5:1",
+             "relatedNodes": Array [
+               Object {
+                 "html": "<a href=\"#services\" class=\"inline-flex items-center justify-center px-6 py-3 rounded-lg font-semibold text-sm transition-all\" style=\"background-color:var(--color-cyan);color:var(--color-bg-deep);min-height:44px;min-width:44px\">Explore Our Services</a>",
+                 "target": Array [
+                   ".px-6.py-3[href$=\"#services\"]",
+                 ],
+               },
+             ],
+           },
+         ],
+         "failureSummary": "Fix any of the following:
+   Element has insufficient color contrast of 1.23 (foreground color: #022d3e, background color: #023d52, font size: 10.5pt (14px), font weight: normal). Expected contrast ratio of 4.5:1",
+         "html": "<a href=\"#services\" class=\"inline-flex items-center justify-center px-6 py-3 rounded-lg font-semibold text-sm transition-all\" style=\"background-color:var(--color-cyan);color:var(--color-bg-deep);min-height:44px;min-width:44px\">Explore Our Services</a>",
+         "impact": "serious",
+         "none": Array [],
+         "target": Array [
+           ".px-6.py-3[href$=\"#services\"]",
+         ],
+       },
+       Object {
+         "all": Array [],
+         "any": Array [
+           Object {
+             "data": Object {
+               "bgColor": "#03050c",
+               "contrastRatio": 3.63,
+               "expectedContrastRatio": "4.5:1",
+               "fgColor": "#4d6a8a",
+               "fontSize": "9.0pt (12px)",
+               "fontWeight": "normal",
+               "messageKey": null,
+             },
+             "id": "color-contrast",
+             "impact": "serious",
+             "message": "Element has insufficient color contrast of 3.63 (foreground color: #4d6a8a, background color: #03050c, font size: 9.0pt (12px), font weight: normal). Expected contrast ratio of 4.5:1",
+             "relatedNodes": Array [
+               Object {
+                 "html": "<footer class=\"w-full\" style=\"background:var(--color-bg-deep);border-top:1px solid var(--color-border)\">",
+                 "target": Array [
+                   "body > footer",
+                 ],
+               },
+             ],
+           },
+         ],
+         "failureSummary": "Fix any of the following:
+   Element has insufficient color contrast of 3.63 (foreground color: #4d6a8a, background color: #03050c, font size: 9.0pt (12px), font weight: normal). Expected contrast ratio of 4.5:1",
+         "html": "<p class=\"text-center text-[12px] text-[var(--color-text-muted)]\" style=\"font-family:var(--font-inter)\">© <!-- -->2026<!-- --> <!-- -->Guru Technology Pvt. Ltd.<!-- --> · Reg. No. <!-- -->192424/74/075<!-- --> · All Rights Reserved</p>",
+         "impact": "serious",
+         "none": Array [],
+         "target": Array [
+           ".text-\\[12px\\].text-\\[var\\(--color-text-muted\\)\\].text-center",
+         ],
+       },
+     ],
+     "tags": Array [
+       "cat.color",
+       "wcag2aa",
+       "wcag143",
+       "TTv5",
+       "TT13.c",
+       "EN-301-549",
+       "EN-9.1.4.3",
+       "ACT",
+       "RGAAv4",
+       "RGAA-3.2.1",
+     ],
+   },
+ ]
```

# Page snapshot

```yaml
- generic [active] [ref=e1]:
  - link "Skip to main content" [ref=e2] [cursor=pointer]:
    - /url: "#main-content"
  - navigation "Main navigation" [ref=e3]:
    - generic [ref=e4]:
      - link "Guru Technology — go to top of page" [ref=e5] [cursor=pointer]:
        - /url: "#"
        - generic [ref=e7]: GURU
        - generic [ref=e8]: TECHNOLOGY
      - button "Open navigation menu" [ref=e10]
    - progressbar "Page scroll progress"
  - dialog:
    - generic:
      - button
      - navigation:
        - link:
          - /url: "#services"
          - text: Services
        - link:
          - /url: "#sectors"
          - text: Sectors
        - link:
          - /url: "#case-studies"
          - text: Case Studies
        - link:
          - /url: "#about"
          - text: About
        - link:
          - /url: "#contact"
          - text: Contact
      - link:
        - /url: "#contact"
        - text: Get in Touch
  - main [ref=e14]:
    - region "Hero — Value Proposition" [ref=e15]:
      - generic [ref=e17]:
        - generic [ref=e18]:
          - heading "Guru Technology — Intelligent AI Solutions for Every Sector" [level=1] [ref=e19]
          - paragraph [ref=e20]: We deliver end-to-end AI consulting, custom development, computer vision, and training solutions that empower organizations across government, agriculture, healthcare, and education to achieve measurable outcomes.
          - generic [ref=e21]:
            - link "Explore Our Services" [ref=e22] [cursor=pointer]:
              - /url: "#services"
            - link "View Our Results" [ref=e23] [cursor=pointer]:
              - /url: "#case-studies"
        - generic [ref=e25]:
          - generic [ref=e26]:
            - generic [ref=e27]: 6+
            - generic [ref=e28]: Sectors Served
          - generic [ref=e29]:
            - generic [ref=e30]: 8+
            - generic [ref=e31]: Years of Experience
          - generic [ref=e32]:
            - generic [ref=e33]: "9"
            - generic [ref=e34]: AI Deployments
    - region "Services" [ref=e35]:
      - generic [ref=e36]:
        - generic [ref=e37]:
          - generic [ref=e38]: What We Deliver
          - heading "End-to-End AI Solutions" [level=2] [ref=e39]
          - paragraph [ref=e40]: From strategic consulting to production deployment, our team delivers the full range of AI services your organization needs.
        - generic [ref=e41]:
          - article "AI Strategy & Consulting" [ref=e42]:
            - heading "AI Strategy & Consulting" [level=3] [ref=e46]
            - paragraph [ref=e47]: We guide organizations through AI adoption with tailored roadmaps aligned to business goals and sector needs.
            - list "Deliverables" [ref=e48]:
              - listitem [ref=e49]: AI readiness assessment
              - listitem [ref=e51]: Implementation roadmap
              - listitem [ref=e53]: Technology stack recommendations
              - listitem [ref=e55]: ROI projection and risk analysis
            - generic [ref=e58]:
              - generic [ref=e59]:
                - heading "Methodology" [level=4] [ref=e60]
                - paragraph [ref=e61]: Our team conducts stakeholder interviews, audits existing systems, and delivers phased adoption plans with measurable milestones.
              - generic [ref=e62]:
                - heading "What Sets Us Apart" [level=4] [ref=e63]
                - list [ref=e64]:
                  - listitem [ref=e65]: Domain expertise across 6 sectors in Nepal
                  - listitem [ref=e67]: Research-backed recommendations from PhD-level leadership
                  - listitem [ref=e69]: End-to-end support from strategy through deployment
          - article "Custom AI Development" [ref=e71]:
            - heading "Custom AI Development" [level=3] [ref=e76]
            - paragraph [ref=e77]: We build bespoke AI systems tailored to your operational challenges, from prototype to production deployment.
            - list "Deliverables" [ref=e78]:
              - listitem [ref=e79]: Custom trained ML models
              - listitem [ref=e81]: API integration layer
              - listitem [ref=e83]: Deployment pipeline setup
              - listitem [ref=e85]: Performance monitoring dashboard
              - listitem [ref=e87]: Technical documentation
            - generic [ref=e90]:
              - generic [ref=e91]:
                - heading "Methodology" [level=4] [ref=e92]
                - paragraph [ref=e93]: "We follow an iterative development cycle: data audit, model prototyping, validation with domain experts, and staged rollout with continuous monitoring — ensuring each deployment delivers reliable results from day one."
              - generic [ref=e94]:
                - heading "What Sets Us Apart" [level=4] [ref=e95]
                - list [ref=e96]:
                  - listitem [ref=e97]: Proven deployment track record across municipalities and enterprises
                  - listitem [ref=e99]: Full-stack capability from data engineering to mobile delivery
          - article "Computer Vision Solutions" [ref=e101]:
            - heading "Computer Vision Solutions" [level=3] [ref=e106]
            - paragraph [ref=e107]: We deliver image and video analysis systems for detection, classification, and monitoring across industries.
            - list "Deliverables" [ref=e108]:
              - listitem [ref=e109]: Object detection models
              - listitem [ref=e111]: Image classification pipelines
              - listitem [ref=e113]: Video analytics dashboards
              - listitem [ref=e115]: Edge-optimized inference modules
            - generic [ref=e118]:
              - generic [ref=e119]:
                - heading "Methodology" [level=4] [ref=e120]
                - paragraph [ref=e121]: We annotate domain-specific datasets, train state-of-the-art architectures, validate in field conditions, and optimize for target hardware — delivering accurate visual intelligence ready for real-world use.
              - generic [ref=e122]:
                - heading "What Sets Us Apart" [level=4] [ref=e123]
                - list [ref=e124]:
                  - listitem [ref=e125]: Published research in crop disease detection and wildlife monitoring
                  - listitem [ref=e127]: Field-validated systems deployed in real-world conditions across Nepal
                  - listitem [ref=e129]: Expertise in edge deployment for low-connectivity environments
          - article "AI Training & Education" [ref=e131]:
            - heading "AI Training & Education" [level=3] [ref=e136]
            - paragraph [ref=e137]: We equip engineers and professionals with practical AI skills through structured programs and hands-on projects.
            - list "Deliverables" [ref=e138]:
              - listitem [ref=e139]: Structured curriculum design
              - listitem [ref=e141]: Hands-on workshop delivery
              - listitem [ref=e143]: Capstone project mentorship
              - listitem [ref=e145]: Certification and assessment
            - generic [ref=e148]:
              - generic [ref=e149]:
                - heading "Methodology" [level=4] [ref=e150]
                - paragraph [ref=e151]: Our programs progress from fundamentals to advanced deep learning, with each participant building an AI project addressing a real community challenge.
              - generic [ref=e152]:
                - heading "What Sets Us Apart" [level=4] [ref=e153]
                - list [ref=e154]:
                  - listitem [ref=e155]: Training delivered to FAO Nepal, municipalities, and university partners
                  - listitem [ref=e157]: Programs designed by PhD researchers with international experience
          - article "Smart Systems & IoT" [ref=e159]:
            - heading "Smart Systems & IoT" [level=3] [ref=e164]
            - paragraph [ref=e165]: We design connected intelligent systems that automate monitoring, detection, and response for organizations.
            - list "Deliverables" [ref=e166]:
              - listitem [ref=e167]: CCTV analytics integration
              - listitem [ref=e169]: IoT sensor network design
              - listitem [ref=e171]: Real-time alert systems
              - listitem [ref=e173]: Infrastructure modernization plans
              - listitem [ref=e175]: Cybersecurity configuration
            - generic [ref=e178]:
              - generic [ref=e179]:
                - heading "Methodology" [level=4] [ref=e180]
                - paragraph [ref=e181]: We assess existing infrastructure, design sensor and camera networks, integrate AI analytics layers, and establish monitoring protocols with human-in-the-loop oversight — creating connected systems that improve safety and operational awareness.
              - generic [ref=e182]:
                - heading "What Sets Us Apart" [level=4] [ref=e183]
                - list [ref=e184]:
                  - listitem [ref=e185]: Active deployments in municipal security and wildlife monitoring
                  - listitem [ref=e187]: Combined hardware and software expertise for complete system delivery
          - article "Data Analytics" [ref=e189]:
            - heading "Data Analytics" [level=3] [ref=e193]
            - paragraph [ref=e194]: We transform raw data into actionable insights through ETL pipelines, predictive models, and visual dashboards.
            - list "Deliverables" [ref=e195]:
              - listitem [ref=e196]: Data pipeline architecture
              - listitem [ref=e198]: Predictive analytics models
              - listitem [ref=e200]: Interactive dashboards
              - listitem [ref=e202]: Data quality assessment reports
            - generic [ref=e205]:
              - generic [ref=e206]:
                - heading "Methodology" [level=4] [ref=e207]
                - paragraph [ref=e208]: We ingest multi-source data, clean and structure it through automated pipelines, apply statistical and ML models, and deliver insights via accessible visualizations — turning raw information into clear, actionable decisions.
              - generic [ref=e209]:
                - heading "What Sets Us Apart" [level=4] [ref=e210]
                - list [ref=e211]:
                  - listitem [ref=e212]: Experience with national-scale datasets across 52 municipalities
                  - listitem [ref=e214]: Integration of satellite data, GPS, and ground-truth collection
    - region "Sectors — Industry Verticals" [ref=e216]:
      - generic [ref=e217]:
        - generic [ref=e218]:
          - text: Industry Verticals
          - heading "Multi-Sector AI Expertise" [level=2] [ref=e219]
          - paragraph [ref=e220]: We bring proven AI capabilities across diverse industries, adapting our methodologies to each sector's unique challenges and regulatory requirements.
        - generic [ref=e221]:
          - generic [ref=e223]:
            - button [ref=e224] [cursor=pointer]:
              - generic [ref=e225]: Active
              - heading "Government & Public Sector" [level=3] [ref=e230]
              - paragraph [ref=e231]: AI-driven citizen service delivery and digital governance solutions
              - paragraph [ref=e232]: ● Analytical Digital Profile Solution (ADPS)
            - region "Government & Public Sector projects":
              - list [ref=e234]:
                - listitem [ref=e235]:
                  - generic [ref=e236]: Analytical Digital Profile Solution (ADPS)
                  - generic [ref=e237]: "2019"
                - listitem [ref=e238]:
                  - generic [ref=e239]: IT and Smart System Enhancement for Bedkot Municipality
                  - generic [ref=e240]: 2024-2026
          - generic [ref=e242]:
            - button [ref=e243] [cursor=pointer]:
              - generic [ref=e244]: Active
              - heading "Agriculture & Food Security" [level=3] [ref=e249]
              - paragraph [ref=e250]: Yield forecasting and crop disease detection with AI
              - paragraph [ref=e251]: ● Late-Blight Forecasting System with ICIMOD
            - region "Agriculture & Food Security projects":
              - list [ref=e253]:
                - listitem [ref=e254]:
                  - generic [ref=e255]: Late-Blight Forecasting System with ICIMOD
                  - generic [ref=e256]: "2023"
                - listitem [ref=e257]:
                  - generic [ref=e258]: Deep Learning Vegetable Disease Detection
                  - generic [ref=e259]: "2022"
          - generic [ref=e261]:
            - button [ref=e262] [cursor=pointer]:
              - generic [ref=e263]: Emerging
              - heading "Healthcare" [level=3] [ref=e268]
              - paragraph [ref=e269]: Clinical decision support and diagnostic AI research
              - paragraph [ref=e270]: Research & exploration phase
            - region "Healthcare projects":
              - paragraph [ref=e272]: No completed projects yet — actively exploring opportunities in this sector.
          - generic [ref=e274]:
            - button [ref=e275] [cursor=pointer]:
              - generic [ref=e276]: Active
              - heading "Education" [level=3] [ref=e281]
              - paragraph [ref=e282]: Professional AI training and workforce development programs
              - paragraph [ref=e283]: ● Bedkot Municipality AI Education Program
            - region "Education projects":
              - list [ref=e285]:
                - listitem [ref=e286]:
                  - generic [ref=e287]: Bedkot Municipality AI Education Program
                  - generic [ref=e288]: "2024"
                - listitem [ref=e289]:
                  - generic [ref=e290]: AI Training for FAO Nepal
                  - generic [ref=e291]: "2026"
          - generic [ref=e293]:
            - button [ref=e294] [cursor=pointer]:
              - generic [ref=e295]: Active
              - heading "Enterprise & Manufacturing" [level=3] [ref=e300]
              - paragraph [ref=e301]: Operational efficiency through automation and smart systems
              - paragraph [ref=e302]: ● Fire Detection and Management System
            - region "Enterprise & Manufacturing projects":
              - list [ref=e304]:
                - listitem [ref=e305]:
                  - generic [ref=e306]: Fire Detection and Management System
                  - generic [ref=e307]: "2023"
          - generic [ref=e309]:
            - button [ref=e310] [cursor=pointer]:
              - generic [ref=e311]: Active
              - heading "Environment & Wildlife" [level=3] [ref=e316]
              - paragraph [ref=e317]: AI-powered wildlife monitoring and conflict mitigation
              - paragraph [ref=e318]: ● Human-Wildlife Conflict Management System
            - region "Environment & Wildlife projects":
              - list [ref=e320]:
                - listitem [ref=e321]:
                  - generic [ref=e322]: Human-Wildlife Conflict Management System
                  - generic [ref=e323]: "2023"
    - region "Case Studies — Proven Results" [ref=e324]:
      - generic [ref=e325]:
        - generic [ref=e326]:
          - text: Case Studies
          - heading "Proven Results Across Sectors" [level=2] [ref=e327]
          - paragraph [ref=e328]: Each project follows our problem → solution → outcome methodology, delivering measurable impact for clients across government, agriculture, education, and beyond.
        - generic [ref=e329]:
          - article [ref=e331]:
            - generic [ref=e332]:
              - heading "Food and Agriculture Organization (FAO) Nepal" [level=3] [ref=e333]
              - generic [ref=e334]: Education
            - generic [ref=e335]:
              - paragraph [ref=e336]: Challenge
              - paragraph [ref=e337]: FAO Nepal staff needed practical AI skills to enhance productivity in communication and data management workflows, including techniques like LLMs, RAG, and prompt engineering.
            - generic [ref=e338]:
              - paragraph [ref=e339]: Solution
              - paragraph [ref=e340]: We designed and delivered a structured AI training program covering foundational concepts through advanced techniques — enabling staff to leverage LLMs, RAG systems, and prompt engineering for daily productivity.
            - generic [ref=e341]:
              - paragraph [ref=e342]: Outcome
              - paragraph [ref=e343]: 30 professionals trained in advanced AI techniques
          - article [ref=e345]:
            - generic [ref=e346]:
              - heading "Bedkot Municipality" [level=3] [ref=e347]
              - generic [ref=e348]: Education
            - generic [ref=e349]:
              - paragraph [ref=e350]: Challenge
              - paragraph [ref=e351]: Local youth in Kanchanpur lacked access to structured AI education, limiting their ability to apply technology to community challenges.
            - generic [ref=e352]:
              - paragraph [ref=e353]: Solution
              - paragraph [ref=e354]: We built a three-month online program progressing from Python fundamentals to advanced deep learning, with each student developing an AI project addressing local issues.
            - generic [ref=e355]:
              - paragraph [ref=e356]: Outcome
              - paragraph [ref=e357]: 30 students trained with real-world AI projects
          - article [ref=e359]:
            - generic [ref=e360]:
              - heading "Bedkot Municipality" [level=3] [ref=e361]
              - generic [ref=e362]: Government & Public Sector
            - generic [ref=e363]:
              - paragraph [ref=e364]: Challenge
              - paragraph [ref=e365]: Municipal ICT infrastructure was outdated, lacking modern security protocols and digital service capabilities for citizen-facing operations.
            - generic [ref=e366]:
              - paragraph [ref=e367]: Solution
              - paragraph [ref=e368]: We modernized the ICT infrastructure with hardware configuration, cybersecurity hardening, and capacity building through staff training — ensuring secure and efficient citizen-facing digital services.
            - generic [ref=e369]:
              - paragraph [ref=e370]: Outcome
              - paragraph [ref=e371]: Full municipal ICT system modernized (2024-2026)
          - article [ref=e373]:
            - generic [ref=e374]:
              - heading "ICIMOD" [level=3] [ref=e375]
              - generic [ref=e376]: Agriculture & Food Security
            - generic [ref=e377]:
              - paragraph [ref=e378]: Challenge
              - paragraph [ref=e379]: Nepali farmers faced unpredictable late blight outbreaks threatening tomato and potato crops, with no accessible early-warning system available.
            - generic [ref=e380]:
              - paragraph [ref=e381]: Solution
              - paragraph [ref=e382]: We developed a GNN-powered mobile app trained on 43 years of NASA satellite data, generating 5-day localized blight risk forecasts for 320 weather stations — giving farmers early warnings to protect their crops.
            - generic [ref=e383]:
              - paragraph [ref=e384]: Outcome
              - paragraph [ref=e385]: 320 weather stations covered across 2 provinces
            - link "Read publication for ICIMOD (opens in new tab)" [ref=e386] [cursor=pointer]:
              - /url: http://ijictdc.kasdc.or.kr/journal/article.php?code=92101&vol=9
              - text: View Publication
          - article [ref=e390]:
            - generic [ref=e391]:
              - heading "Kanchanpur District Administration" [level=3] [ref=e392]
              - generic [ref=e393]: Environment & Wildlife
            - generic [ref=e394]:
              - paragraph [ref=e395]: Challenge
              - paragraph [ref=e396]: Communities in Kanchanpur faced safety risks from wild and stray animals entering populated areas, with no automated early-detection system in place.
            - generic [ref=e397]:
              - paragraph [ref=e398]: Solution
              - paragraph [ref=e399]: We integrated AI-powered object detection with existing CCTV infrastructure to monitor and identify vulnerable animals in real-time, triggering alerts for authorities.
            - generic [ref=e400]:
              - paragraph [ref=e401]: Outcome
              - paragraph [ref=e402]: Real-time detection system deployed across district
          - article [ref=e404]:
            - generic [ref=e405]:
              - heading "Nepal Fire Safety Program" [level=3] [ref=e406]
              - generic [ref=e407]: Enterprise & Manufacturing
            - generic [ref=e408]:
              - paragraph [ref=e409]: Challenge
              - paragraph [ref=e410]: Urban fire incidents caused significant loss of life and property due to delayed detection and uncoordinated emergency response across agencies.
            - generic [ref=e411]:
              - paragraph [ref=e412]: Solution
              - paragraph [ref=e413]: We built a comprehensive fire detection system using computer vision on CCTV feeds, with dedicated apps for citizens, authorities, and firefighters enabling coordinated response.
            - generic [ref=e414]:
              - paragraph [ref=e415]: Outcome
              - paragraph [ref=e416]: Multi-channel detection and response system deployed
          - article [ref=e418]:
            - generic [ref=e419]:
              - heading "Kathmandu University" [level=3] [ref=e420]
              - generic [ref=e421]: Agriculture & Food Security
            - generic [ref=e422]:
              - paragraph [ref=e423]: Challenge
              - paragraph [ref=e424]: Millions of Nepali farmers lacked the expertise to identify crop diseases early, resulting in preventable yield losses across vegetable cultivation.
            - generic [ref=e425]:
              - paragraph [ref=e426]: Solution
              - paragraph [ref=e427]: We developed a deep learning image recognition system enabling farmers to photograph crops and receive instant disease identification with treatment recommendations.
            - generic [ref=e428]:
              - paragraph [ref=e429]: Outcome
              - paragraph [ref=e430]: Automated identification across multiple disease categories
            - link "Read publication for Kathmandu University (opens in new tab)" [ref=e431] [cursor=pointer]:
              - /url: https://arxiv.org/abs/2310.05929
              - text: View Publication
          - article [ref=e435]:
            - generic [ref=e436]:
              - heading "Government of Nepal — 52 Municipalities" [level=3] [ref=e437]
              - generic [ref=e438]: Government & Public Sector
            - generic [ref=e439]:
              - paragraph [ref=e440]: Challenge
              - paragraph [ref=e441]: Municipalities relied on paper-based planning with no centralized data system, preventing evidence-based development decisions at the local level.
            - generic [ref=e442]:
              - paragraph [ref=e443]: Solution
              - paragraph [ref=e444]: We designed and deployed the Analytical Digital Profile Solution with GPS-integrated Android data collection, central server sync, and real-time dashboards — enabling evidence-based development planning at scale.
            - generic [ref=e445]:
              - paragraph [ref=e446]: Outcome
              - paragraph [ref=e447]: 52 municipalities served with digital governance tools
    - region "About Guru Technology" [ref=e448]:
      - generic [ref=e450]:
        - heading "About Us" [level=2] [ref=e451]
        - generic [ref=e452]:
          - generic [ref=e453]:
            - generic [ref=e454]:
              - paragraph [ref=e455]: Founded in 2018, Guru Technology is a Kathmandu-based AI services company delivering intelligent systems across government, agriculture, education, and environmental sectors in Nepal. Our team combines doctoral-level research expertise with hands-on engineering to solve real-world challenges through custom AI solutions. We partner with international organizations and local municipalities to bring data-driven decision-making to communities that need it most.
              - paragraph [ref=e456]:
                - text: Founded in 2018 —
                - generic [ref=e457]: 8 years
                - text: of AI expertise.
            - generic [ref=e459]:
              - generic [ref=e460]:
                - heading "Dr. Yagya Raj Pandeya" [level=3] [ref=e461]
                - paragraph [ref=e462]: Founder & CEO • PhD
              - generic [ref=e463]:
                - generic [ref=e464]: Computer Vision
                - generic [ref=e465]: Deep Learning
                - generic [ref=e466]: Music Emotion Analysis
                - generic [ref=e467]: Applied AI for Social Impact
          - generic [ref=e469]:
            - heading "Our Partners" [level=3] [ref=e470]
            - generic [ref=e471]:
              - img "ICIMOD logo" [ref=e473]
              - img "FAO Nepal logo" [ref=e475]
              - img "Bedkot Municipality logo" [ref=e477]
              - img "Kathmandu University logo" [ref=e479]
        - generic [ref=e480]:
          - generic [ref=e481]:
            - generic [ref=e482]: "52"
            - generic [ref=e483]: Municipalities Served
          - generic [ref=e484]:
            - generic [ref=e485]: "6"
            - generic [ref=e486]: Sectors of Expertise
          - generic [ref=e487]:
            - generic [ref=e488]: "30"
            - generic [ref=e489]: Engineers Trained
          - generic [ref=e490]:
            - generic [ref=e491]: "9"
            - generic [ref=e492]: AI Systems Deployed
          - generic [ref=e493]:
            - generic [ref=e494]: "4"
            - generic [ref=e495]: Research Publications
    - region "Technology" [ref=e496]:
      - generic [ref=e497]:
        - generic [ref=e498]:
          - generic [ref=e499]: Our Technology Stack
          - heading "Technical Capabilities & AI Pipeline" [level=2] [ref=e500]
          - paragraph [ref=e501]: We combine deep expertise across frameworks, methodologies, and deployment strategies to deliver production-ready AI systems — from data collection through continuous monitoring.
        - generic [ref=e502]:
          - generic [ref=e503]:
            - heading "Deep Learning Frameworks" [level=3] [ref=e504]
            - list [ref=e505]:
              - listitem [ref=e506]: PyTorch model training for faster iteration and reduced development costs
              - listitem [ref=e508]: TensorFlow deployment pipelines for reliable production delivery
              - listitem [ref=e510]: Transfer learning for rapid domain adaptation with less training data
              - listitem [ref=e512]: Graph Neural Networks for accurate spatial forecasting and localized predictions
          - generic [ref=e514]:
            - heading "Computer Vision" [level=3] [ref=e515]
            - list [ref=e516]:
              - listitem [ref=e517]: Object detection for real-time monitoring and early threat response
              - listitem [ref=e519]: Image classification for rapid disease identification and reduced crop loss
              - listitem [ref=e521]: Video analytics for automated surveillance and improved safety outcomes
              - listitem [ref=e523]: Edge-optimized inference for field deployment in low-connectivity areas
          - generic [ref=e525]:
            - heading "NLP & LLMs" [level=3] [ref=e526]
            - list [ref=e527]:
              - listitem [ref=e528]: Retrieval-Augmented Generation (RAG) for accurate, context-aware information delivery
              - listitem [ref=e530]: Prompt engineering to streamline enterprise workflows and boost productivity
              - listitem [ref=e532]: Transformer model fine-tuning for domain-specific accuracy improvements
              - listitem [ref=e534]: Document analysis and extraction to automate manual data processing
          - generic [ref=e536]:
            - heading "Edge AI" [level=3] [ref=e537]
            - list [ref=e538]:
              - listitem [ref=e539]: Mobile deployment on Android platforms for broad accessibility
              - listitem [ref=e541]: On-device inference optimization for instant results without connectivity
              - listitem [ref=e543]: Low-connectivity operation with offline sync for rural reach
          - generic [ref=e545]:
            - heading "Data Engineering" [level=3] [ref=e546]
            - list [ref=e547]:
              - listitem [ref=e548]: ETL pipeline design and automation for consistent, reliable data flow
              - listitem [ref=e550]: MongoDB data architecture for scalable and flexible storage
              - listitem [ref=e552]: Data annotation and labeling workflows for high-quality training datasets
              - listitem [ref=e554]: Satellite and GPS data integration for geospatial intelligence
          - generic [ref=e556]:
            - heading "Cybersecurity & Infrastructure" [level=3] [ref=e557]
            - list [ref=e558]:
              - listitem [ref=e559]: Network security hardening to protect organizational data and operations
              - listitem [ref=e561]: Digital forensic analysis for incident investigation and risk mitigation
              - listitem [ref=e563]: Infrastructure modernization to improve system reliability and performance
        - heading "End-to-End AI Pipeline" [level=3] [ref=e566]
        - list "AI Pipeline stages" [ref=e567]:
          - listitem [ref=e568]:
            - generic [ref=e569]:
              - generic [ref=e570]: "1"
              - heading "Data Collection" [level=4] [ref=e571]
              - paragraph [ref=e572]: We gather domain-specific datasets through field collection, sensor networks, satellite feeds, and annotation workflows.
          - listitem [ref=e576]:
            - generic [ref=e577]:
              - generic [ref=e578]: "2"
              - heading "Model Development" [level=4] [ref=e579]
              - paragraph [ref=e580]: We train and validate AI models using state-of-the-art architectures, iterating with domain experts to ensure accuracy.
          - listitem [ref=e584]:
            - generic [ref=e585]:
              - generic [ref=e586]: "3"
              - heading "Deployment" [level=4] [ref=e587]
              - paragraph [ref=e588]: We deploy models to production environments — cloud, mobile, or edge devices — with API integration and user interfaces.
          - listitem [ref=e592]:
            - generic [ref=e593]:
              - generic [ref=e594]: "4"
              - heading "Monitoring" [level=4] [ref=e595]
              - paragraph [ref=e596]: We track model performance, detect drift, and maintain systems with continuous feedback loops and retraining schedules.
    - region "Trust and Social Proof" [ref=e597]:
      - generic [ref=e599]:
        - generic [ref=e600]:
          - generic [ref=e601]: TRUST & PARTNERSHIPS
          - heading "Trusted by Leading Organizations" [level=2] [ref=e602]
        - generic [ref=e603]:
          - generic [ref=e604]:
            - heading "International Partners" [level=3] [ref=e605]
            - generic [ref=e606]:
              - img "ICIMOD logo" [ref=e608]
              - img "FAO Nepal logo" [ref=e610]
          - generic [ref=e611]:
            - heading "Local Partners" [level=3] [ref=e612]
            - generic [ref=e613]:
              - img "Bedkot Municipality logo" [ref=e615]
              - img "Kathmandu University logo" [ref=e617]
        - generic [ref=e618]:
          - heading "What Our Partners Say" [level=3] [ref=e619]
          - generic [ref=e620]:
            - generic [ref=e621]:
              - generic [ref=e622]: “
              - blockquote [ref=e623]: Guru Technology delivered a forecasting system that our farmers actually use daily. Their team understood agriculture challenges and built practical AI tools for the field.
              - generic [ref=e625]:
                - generic [ref=e626]: Program Coordinator
                - generic [ref=e627]: ICIMOD
            - generic [ref=e628]:
              - generic [ref=e629]: “
              - blockquote [ref=e630]: The AI training program transformed how our staff approach administrative tasks. The workshop was structured, progressive, and immediately applicable to our workflows.
              - generic [ref=e632]:
                - generic [ref=e633]: Administrative Officer
                - generic [ref=e634]: FAO Nepal
            - generic [ref=e635]:
              - generic [ref=e636]: “
              - blockquote [ref=e637]: Their digital profile solution gave us data-driven planning capabilities we never had before. We now make evidence-based decisions across all municipal departments.
              - generic [ref=e639]:
                - generic [ref=e640]: Chief Administrative Officer
                - generic [ref=e641]: Bedkot Municipality
        - generic [ref=e642]:
          - heading "Why Organizations Trust Us" [level=3] [ref=e643]
          - generic [ref=e644]:
            - button "Research-Led Development" [ref=e646]
            - button "Field-Validated Deployments" [ref=e650]
            - button "International Partnerships" [ref=e654]
            - button "Community Impact Focus" [ref=e658]
    - region "Contact Guru Technology" [ref=e661]:
      - generic [ref=e663]:
        - heading "Ready to bring AI to your organization?" [level=2] [ref=e664]
        - paragraph [ref=e665]: Our team responds within 24 hours with a tailored proposal for your needs.
        - generic [ref=e666]:
          - link "Start a Conversation" [ref=e667] [cursor=pointer]:
            - /url: mailto:gurutechnology.ai@gmail.com
          - link "View Our Work" [ref=e668] [cursor=pointer]:
            - /url: "#case-studies"
  - contentinfo [ref=e669]:
    - generic [ref=e671]:
      - button "Quick Links" [ref=e673]
      - button "Contact" [ref=e678]
      - button "Social" [ref=e683]
    - paragraph [ref=e689]: © 2026 Guru Technology Pvt. Ltd. · Reg. No. 192424/74/075 · All Rights Reserved
  - button "Open Next.js Dev Tools" [ref=e695] [cursor=pointer]
  - alert [ref=e699]
```

# Test source

```ts
  1   | import { test, expect } from '@playwright/test';
  2   | import AxeBuilder from '@axe-core/playwright';
  3   | 
  4   | test.describe('Accessibility - WCAG AA Compliance', () => {
  5   |   test('homepage passes axe-core WCAG AA checks', async ({ page }) => {
  6   |     await page.goto('/');
  7   |     await page.waitForLoadState('networkidle');
  8   | 
  9   |     const accessibilityScanResults = await new AxeBuilder({ page })
  10  |       .withTags(['wcag2a', 'wcag2aa'])
  11  |       .analyze();
  12  | 
> 13  |     expect(accessibilityScanResults.violations).toEqual([]);
      |                                                 ^ Error: expect(received).toEqual(expected) // deep equality
  14  |   });
  15  | 
  16  |   test('color contrast ratios meet WCAG AA for all text elements', async ({ page }) => {
  17  |     await page.goto('/');
  18  |     await page.waitForLoadState('networkidle');
  19  | 
  20  |     const contrastResults = await new AxeBuilder({ page })
  21  |       .withRules(['color-contrast'])
  22  |       .analyze();
  23  | 
  24  |     expect(contrastResults.violations).toEqual([]);
  25  |   });
  26  | });
  27  | 
  28  | test.describe('Accessibility - Keyboard Navigation', () => {
  29  |   test('all interactive elements are keyboard focusable', async ({ page }) => {
  30  |     await page.goto('/');
  31  |     await page.waitForLoadState('networkidle');
  32  | 
  33  |     // Tab through elements and verify focus is visible
  34  |     await page.keyboard.press('Tab');
  35  |     const firstFocused = page.locator(':focus');
  36  |     await expect(firstFocused).toBeVisible();
  37  | 
  38  |     // Continue tabbing to verify multiple elements are reachable
  39  |     await page.keyboard.press('Tab');
  40  |     const secondFocused = page.locator(':focus');
  41  |     await expect(secondFocused).toBeVisible();
  42  | 
  43  |     // Verify focused element is interactive (link, button, or input)
  44  |     const tagName = await secondFocused.evaluate(el => el.tagName.toLowerCase());
  45  |     const role = await secondFocused.getAttribute('role');
  46  |     const tabIndex = await secondFocused.getAttribute('tabindex');
  47  |     const isInteractive = ['a', 'button', 'input', 'select', 'textarea'].includes(tagName)
  48  |       || role === 'button'
  49  |       || role === 'link'
  50  |       || tabIndex === '0';
  51  |     expect(isInteractive).toBe(true);
  52  |   });
  53  | 
  54  |   test('all buttons have accessible names', async ({ page }) => {
  55  |     await page.goto('/');
  56  |     await page.waitForLoadState('networkidle');
  57  | 
  58  |     const buttons = page.locator('button');
  59  |     const count = await buttons.count();
  60  | 
  61  |     for (let i = 0; i < count; i++) {
  62  |       const button = buttons.nth(i);
  63  |       const ariaLabel = await button.getAttribute('aria-label');
  64  |       const ariaLabelledBy = await button.getAttribute('aria-labelledby');
  65  |       const textContent = await button.textContent();
  66  |       const title = await button.getAttribute('title');
  67  | 
  68  |       const hasAccessibleName = !!(
  69  |         ariaLabel?.trim() ||
  70  |         ariaLabelledBy?.trim() ||
  71  |         textContent?.trim() ||
  72  |         title?.trim()
  73  |       );
  74  |       expect(hasAccessibleName, `Button at index ${i} lacks an accessible name`).toBe(true);
  75  |     }
  76  |   });
  77  | 
  78  |   test('all links have accessible names', async ({ page }) => {
  79  |     await page.goto('/');
  80  |     await page.waitForLoadState('networkidle');
  81  | 
  82  |     const links = page.locator('a');
  83  |     const count = await links.count();
  84  | 
  85  |     for (let i = 0; i < count; i++) {
  86  |       const link = links.nth(i);
  87  |       const ariaLabel = await link.getAttribute('aria-label');
  88  |       const ariaLabelledBy = await link.getAttribute('aria-labelledby');
  89  |       const textContent = await link.textContent();
  90  |       const title = await link.getAttribute('title');
  91  | 
  92  |       const hasAccessibleName = !!(
  93  |         ariaLabel?.trim() ||
  94  |         ariaLabelledBy?.trim() ||
  95  |         textContent?.trim() ||
  96  |         title?.trim()
  97  |       );
  98  |       expect(hasAccessibleName, `Link at index ${i} lacks an accessible name`).toBe(true);
  99  |     }
  100 |   });
  101 | });
  102 | 
  103 | test.describe('Accessibility - Touch Targets (Mobile)', () => {
  104 |   test('touch targets are at least 44x44px on mobile viewport', async ({ page }) => {
  105 |     // Set mobile viewport (iPhone 14 size)
  106 |     await page.setViewportSize({ width: 390, height: 844 });
  107 |     await page.goto('/');
  108 |     await page.waitForLoadState('networkidle');
  109 | 
  110 |     // Check visible buttons meet minimum touch target size
  111 |     const buttons = page.locator('button:visible');
  112 |     const buttonCount = await buttons.count();
  113 | 
```