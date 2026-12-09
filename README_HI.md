# RRB NTPC Daily Practice — Free personal deployment

## इस प्रोजेक्ट में
Hindi/English question bank, 20-question Daily Practice, 100-question Mock Test, 90-minute timer, +1/−1/3 marking, explanations, test attempt records, RRB updates API और admin question API शामिल हैं।

## महत्वपूर्ण
वेबसाइट अपने-आप रोज़ सत्यापित नए प्रश्न इंटरनेट से नहीं बना सकती। नए प्रश्नों का बैच Admin API से जोड़ना होगा या बाद में विश्वसनीय source importer बनाना होगा। Daily Practice आज की तारीख वाले प्रश्न पहले दिखाता है; कम हों तो सामान्य बैंक से पूर्ति करता है। RRB नोटिस को official source URL के साथ ही जोड़ें।

## 1) Supabase
1. https://supabase.com/ पर free project बनाएं।
2. SQL Editor में `supabase_schema.sql` चलाएं।
3. Settings → API से Project URL और `service_role` key लें। Key गोपनीय रखें।

## 2) GitHub
https://github.com/ पर repository बनाएं और ZIP extract करके सभी फाइलें upload करें।

## 3) Render
https://render.com/ पर GitHub से sign in करें → New → Blueprint → repository चुनें।
Render `render.yaml` पढ़ेगा। Environment variables भरें:
- SUPABASE_URL: Supabase Project URL
- SUPABASE_SERVICE_ROLE_KEY: Supabase service_role key
- ADMIN_PASSWORD: अपना मजबूत admin password
Deploy करें। Render URL देगा। Free service idle होने पर sleep हो सकती है और पहली request धीमी हो सकती है।

## प्रश्न जोड़ना
`POST https://YOUR-APP.onrender.com/api/admin/questions`
Header: `X-Admin-Password: YOUR_ADMIN_PASSWORD`
Body JSON array:
```json
[{
 "subject":"Reasoning",
 "question_hi":"श्रृंखला पूरी करें: 2, 4, 8, 16, ?",
 "question_en":"Complete the series: 2, 4, 8, 16, ?",
 "options_hi":["18","24","32","36"],
 "options_en":["18","24","32","36"],
 "answer_index":2,
 "explanation_hi":"हर पद पिछले पद का दोगुना है।",
 "explanation_en":"Each term doubles the previous term.",
 "source":"Practice",
 "exam_date":"2026-12-10"
}]
```
आज की तारीख वाला `exam_date` प्रश्न Daily Set में प्राथमिकता से आएगा। सामान्य बैंक के लिए `exam_date` null रखें।

## RRB अपडेट
`POST /api/admin/updates` वही password header:
```json
{"title":"Notice title","details":"सत्यापित सारांश","source_url":"https://www.rrbcdg.gov.in/","published_on":"2026-12-10"}
```
## उपयोगी URLs
`/` वेबसाइट · `/docs` API documentation · `/api/health` status · `/api/daily` daily set · `/api/updates` notices

## सुरक्षा
Service role key केवल Render environment में रखें। Admin password किसी को न दें। यह personal-use starter है; public website बनाने से पहले user login, access policies और abuse protection जोड़ें।
