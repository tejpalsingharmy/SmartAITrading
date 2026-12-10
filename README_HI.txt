SMART AI TRADING - ANDROID PROJECT V1

यह Android Studio project का शुरुआती source prototype है।

क्या काम करता है:
- Android WebView आधारित ऐप shell
- Hindi + English UI
- ₹50,000 capital / Moderate risk profile display
- Risk calculator (long trade quantity sizing)
- Local paper-trade practice record (WebView local storage)
- Demo watchlist (स्पष्ट रूप से sample data)

क्या अभी काम नहीं करता:
- Live NSE/BSE prices या live Top-10 stock scanner
- RSI/MACD/Moving Average का live analysis
- Push notifications / scheduled market alerts
- SBI Securities API या वास्तविक order placement
- APK binary इस source ZIP में शामिल नहीं है

APK बनाने के लिए:
1. Computer पर Android Studio install करें।
2. इस ZIP को extract करें और Android Studio में SmartAITrading folder खोलें।
3. Gradle sync पूरा होने दें (internet और Android SDK 35 चाहिए)।
4. Build > Build Bundle(s) / APK(s) > Build APK(s) चुनें।
5. APK app/build/outputs/apk/debug/ में बनेगा।

महत्वपूर्ण सुरक्षा:
किसी भी broker password, OTP या API secret को इस prototype में न डालें। SBI Securities से official API access और broker/exchange compliance की पुष्टि के बिना live order execution संभव नहीं माना जाए।

MOBILE-ONLY CLOUD BUILD (GitHub Actions):
1. GitHub पर account बनाएं/Sign in करें और New repository बनाएं (Private चुन सकते हैं)।
2. इस project folder की सभी files और folders repository में upload करें; ZIP file को repository में अकेले upload न करें।
3. Upload में .github/workflows/android.yml भी शामिल होना चाहिए।
4. Repository में Actions tab खोलें। “Build Smart AI Trading APK” workflow चुनें और Run workflow दबाएं (या main branch पर files upload होने पर build अपने-आप शुरू होगा)।
5. Build सफल होने पर workflow run खोलें, नीचे Artifacts में SmartAITrading-debug-apk डाउनलोड करें। ZIP खोलकर app-debug.apk निकालें और फोन में इंस्टॉल करें।
6. GitHub Actions की उपलब्धता/मुफ्त मिनट और account verification GitHub की शर्तों पर निर्भर है।
