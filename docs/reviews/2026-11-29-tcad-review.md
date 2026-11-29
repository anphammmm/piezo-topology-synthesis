# Phản biện bài báo (góc nhìn TCAD)

Nov 29, 2026 · @an phamm

Khuyến nghị: **major revision** cho IEEE TCAD; **reject** ở dạng hiện tại cho DAC/ICCAD; **minor revision** cho MLCAD workshop. Bài trung thực và cẩn thận hiếm thấy, nhưng bằng chứng hiện có chỉ cho thấy LLM chọn đúng cấu trúc SSHI sách giáo khoa rồi ES định cỡ nó; ba cơ chế được nêu là đóng góp chưa được tách ra bằng thí nghiệm nào.

## 1. Summary

Bài báo đề xuất một vòng lặp kín: Gemma 4 31B đề xuất cấu trúc mạch giao tiếp cho bộ thu năng lượng áp điện, LTspice đánh giá trên sáu search conditions, và kết quả kèm chẩn đoán bằng lời được đưa lại cho mô hình. Ba cơ chế được giới thiệu là "làm cho vòng lặp khả thi": một power screen dựa trên điều kiện cần (2) với nút lưu trữ ghim ở 1.8 V; sizing bằng (1+λ)-ES chạy song song trong lúc mô hình suy luận; và diagnostic feedback nêu chức năng bị hỏng. Trên đặc tả P1, cả 35/35 lần chạy của bảy biến thể dùng mô hình đều đạt đặc tả search, so với 0/5 của random baseline (Fisher p = 0.008), nhưng chỉ 8/35 thiết kế còn đạt cả bốn held-out conditions. Mọi thiết kế được chọn đều là parallel SSHI + full bridge + zener 3.3 V, tức lời giải sách giáo khoa. Ablation không phân biệt được screen, diagnoses hay chiến lược sizing. Prompt của campaign chứa các mảnh của đáp án (kể cả giá trị của witness); trên benchmark năm đặc tả với prompt trung tính, phương pháp đạt 7/25 so với 14/25 với prompt gốc (p = 0.08) và 0/15 cho random. Bài tự nhận khá thẳng thắn phần lớn các giới hạn này (Section VII).

## 2. Strengths

1. **Trung thực về giới hạn, hiếm gặp trong mảng LLM-for-EDA.** Bài tự công bố prompt bị rò đáp án (Section IV-E "Prompt hints"), đo ảnh hưởng của nó (Section VI-F, Table VIII), nói rõ ablation không tách được các cơ chế (Abstract, VI-C) và các thiết kế là tái tổ hợp sách giáo khoa (VI-E, VII). Pilot run thất bại cũng được báo cáo (VI-A).
2. **Giao thức đánh giá tốt hơn mặt bằng chung.** Held-out conditions không bao giờ dùng cho scoring/selection/stopping (Table II), Monte Carlo sau tìm kiếm (IV-F), random baseline, audit variant cho screen (VI-D), chi phí theo simulations, model calls và tokens (Table IX). AnalogCoder hay AnalogXpert không báo cáo đủ như vậy.
3. **Thống kê đúng kỹ thuật ở những chỗ được tính.** Tôi đã tính lại: Fisher hai phía 5/5 vs 0/5 cho p = 0.0079; 7/25 vs 0/15 cho p = 0.033; 14/25 vs 0/15 cho p = 0.0003; 7/25 vs 14/25 cho p = 0.085. Khớp với bài.
4. **Phân tích vật lý kiểm tra được.** Tôi đã kiểm lại: Voc ≈ 3.18 V ở S1; (1) cho 15.9 µW ở S2 so với nhu cầu 21.6 µW; Voc ≈ 1.91 V ở S4; các cột Pnet/P⋆ của Table V nhất quán với P⋆ = f·Cp·Voc² (ví dụ 54.3/25.3 = 2.14); ton = π√(4.7 mH · 25 nF) = 34 µs. Đặc tả P1 được lập luận rõ vì sao FBR thất bại (Section III-C).
5. **Power screen có lập luận điều kiện cần rõ ràng** (eq. 2), tính cả dòng nuôi controller, và cho luôn figure of merit Pnet/P⋆. Thiết kế hệ thống (program owns values, test bench và measurements; WL hashing; prompt dựng lại từ compact state) là kỹ thuật tốt, tránh việc LLM "sửa bài kiểm tra".
6. **Một miền ứng dụng mới cho topology synthesis:** mạch giao tiếp piezo có controller đồng bộ, đa điều kiện vận hành, khác hẳn op-amp hoặc converter vài linh kiện trong các benchmark LaMAGIC/AnalogCoder.

## 3. Major issues

Tám vấn đề, xếp từ nặng nhất. Công sức ước tính theo hạ tầng mà bài mô tả (khoảng 11 phút/run, Table IX).

**M1. Kết quả chính (35/35) chủ yếu đo việc LLM nhớ lại đáp án, không phải synthesis.**

- *Ở đâu:* Abstract (câu "met the search specification in 100% of its runs"), VI-B ("the model's first proposal was the textbook structure"), VI-C (13/35 run đạt đặc tả ngay ở đề xuất đầu với giá trị của mô hình), VI-E (35/35 cùng một họ cấu trúc), IV-E (prompt chứa một nhánh parallel-SSHI với chính giá trị của witness, công thức ton ≈ π√(LCp), và ví dụ nối full bridge + zener clamp).
- *Vì sao quan trọng:* Prompt đã chứa gần đủ ba thành phần của lời giải. Campaign vì vậy không kiểm tra được khả năng tổng hợp cấu trúc; với prompt trung tính, P1 còn 4/5 và toàn benchmark 7/25 (Table VIII). Người đọc Abstract vẫn sẽ nhớ con số 100%.
- *Cần làm:* (a) Chạy lại toàn bộ campaign (8 biến thể) bằng prompt trung tính, hoặc chuyển kết quả hinted thành một phân tích phụ và đưa benchmark trung tính lên làm kết quả chính. (b) Thêm một contamination probe: gọi mô hình một lần, không vòng lặp, k mẫu (pass@k), để biết bao nhiêu phần thành công đến từ prior. (c) Viết lại Abstract và Conclusion để kết quả trung tính đứng trước.
- *Công sức:* 40 run x 11 phút ≈ 1 ngày máy; probe pass@k vài giờ; viết lại 1 ngày.

**M2. Các baseline quá yếu, và random baseline không dùng cùng ngân sách.**

- *Ở đâu:* Contribution 4 ("model-free baseline at an equal simulation budget"), V-B, VI-C (random đề xuất 15 cấu trúc/run, median 353 simulations), Table VI, IV-F (dừng sau 5 vòng không cải thiện).
- *Vì sao quan trọng:* Ngân sách danh nghĩa là 3000 simulations, nhưng random bị quy tắc stagnation (thiết kế cho LLM) cắt sau khoảng 12% ngân sách. Với screen tốn 12 runs, 3000 simulations cho phép khoảng 200 cấu trúc ngẫu nhiên, không phải 15. Quan trọng hơn, lấy mẫu đồ thị ngẫu nhiên đều là một "straw man": xác suất rơi đúng vào SSHI + bridge + clamp gần như bằng 0. Thắng nó không cho thấy LLM tốt hơn cách một kỹ sư hoặc một công cụ EDA cổ điển sẽ làm.
- *Cần làm:* (a) Random dùng hết 3000 simulations (tắt stagnation stop). (b) **Template-library baseline:** liệt kê các họ đã biết (FBR, voltage doubler, parallel/series SSHI, SECE, SSHC, mỗi loại có/không zener clamp) rồi chạy cùng ES sizing với cùng ngân sách. Đây là baseline quyết định: nếu nó giải được P1 và P4 nhanh hơn, giá trị của LLM chỉ còn ở P2/P5. (c) Một baseline tiến hóa cấu trúc (GP hoặc grammar-based, theo tinh thần \[5\], \[17\]) trên cùng từ vựng, cùng screen và cùng sizer. (d) LLM one-shot + sizing (không feedback), để đo riêng giá trị của vòng lặp.
- *Công sức:* (a), (d) vài giờ code; (b) 2–3 ngày (viết templates); (c) 1–2 tuần. Chạy trên 5 đặc tả: 1–2 ngày máy.

**M3. Ablation không có khả năng tách các đóng góp, nên ba cơ chế chính chưa được chứng minh.**

- *Ở đâu:* Abstract ("Three mechanisms make the loop practical") đối lập với Abstract/VI-C ("the ablations do not separate..."); Table VI; Table IX (median 1–2 model calls/run).
- *Vì sao quan trọng:* (i) Ceiling effect: mọi biến thể đều 100%, nên chỉ số thành công không thể phân biệt. (ii) Power thống kê: tôi tính với Fisher hai phía, α = 0.05, 5 seeds/arm chỉ có power 12% để phát hiện 90% vs 50%; cần khoảng 30 seeds/arm để đạt 0.9. (iii) Vòng lặp gần như không lặp: median 1–2 model calls, nên diagnoses không có cơ hội tác động. (iv) Không có biến thể "synchronous sizing", nên đóng góp 3 (asynchronous sizing che latency) hoàn toàn chưa được đo. (v) Biến thể coord có median 27 simulations so với 147 của full; không có bằng chứng ES tốt hơn. (vi) "Không khác biệt" (min p = 0.44) đang bị đọc ngầm như "tương đương" trong Conclusion.
- *Cần làm:* Chạy ablation trên các đặc tả khó với prompt trung tính (P2, P3, P5, nơi thành công không bão hòa), ít nhất 20–30 seeds/arm, hoặc chọn một biến phụ thuộc liên tục: time-to-success với Kaplan–Meier và log-rank (runs không thành công là censored), hoặc anytime curve của số điều kiện đạt theo simulations. Thêm biến thể sync-sizing và so wall-clock. Báo cáo Clopper–Pearson CI cho mọi tỉ lệ; nếu muốn nói "tương đương" thì dùng equivalence test (TOST) với biên định trước. Nếu sau đó vẫn không tách được, hạ các cơ chế xuống thành "engineering choices" thay vì contributions.
- *Công sức:* 6 biến thể x 3 đặc tả x 25 seeds ≈ 450 run, khoảng 3–4 ngày máy nếu chạy song song; phân tích 2 ngày.

**M4. Mô hình mạch quá lý tưởng để kết luận về thiết kế thực, đặc biệt là cold start.**

- *Ở đâu:* III-D (SYNC controller đóng tại cực trị, 0.5 µA từ out, Ron = 2 Ω), III-A (nguồn dòng, không coupling cơ học), Table III (startup từ 0 V trong 0.4 s), VII "Threats to validity".
- *Vì sao quan trọng:* (i) Cold start là điểm yếu kinh điển của SSHI: controller cần nguồn, mà lúc đầu out = 0 V. Nếu SYNC đóng cắt đúng ngay từ 0 V (bài không nói rõ), tiêu chí startup đang đo một mạch không thể tồn tại. (ii) Không có delay của peak detector (chỉ ±2% chu kỳ ngẫu nhiên trong MC), không có gate drive, body diode hay switch hai chiều. (iii) Không có electromechanical coupling: Dicken et al. \[14\] và Lefeuvre et al. \[1\], cả hai được bài trích, cho thấy thứ hạng SSHI/SECE/FBR đổi khi coupling mạnh; mô hình nguồn dòng thiên về SSHI một cách có hệ thống. (iv) Tải là điện trở, không phải nút cảm biến chạy theo burst; C lưu trữ 2.0 µF (VI-B) quá nhỏ để đệm một lần truyền vô tuyến. (v) Thiết kế chọn L = 10 mH đúng biên trên (VI-B), nên kết quả phụ thuộc trực tiếp vào mô hình ESR 2 Ω + 5 Ω/mH (Q ≈ 12 ở tần số cộng hưởng, theo tính toán của tôi), và không có mô hình core loss/SRF.
- *Cần làm:* (a) Mô hình controller có UVLO (không đóng cắt khi Vout dưới ngưỡng), dòng nuôi phụ thuộc Vout, và delay phát hiện cực trị có hệ thống; chạy lại ít nhất P1. (b) Một mô hình SDOF có coupling (ít nhất hai mức k²) làm thêm điều kiện. (c) Witness thực tế hơn, ví dụ một self-powered SSHI (electronic breaker) bằng linh kiện rời có mô hình SPICE của nhà sản xuất. (d) Lý tưởng nhất: một prototype trên board của thiết kế được chọn, so với mô phỏng. Nếu không làm (d), phải nói rõ đây là synthesis ở mức behavioural.
- *Công sức:* (a)+(b) 1–2 tuần; (c) 1 tuần; (d) 4–8 tuần.

**M5. Power screen được trình bày mạnh hơn những gì được chứng minh.**

- *Ở đâu:* Abstract ("rejects unsized structures that cannot deliver", "agrees with full simulation in every calibration case"), IV-B, Table V, VI-D, Table VII.
- *Vì sao quan trọng:* (i) Eq. (2) là điều kiện cần cho **một bộ giá trị cụ thể**. Để loại một **cấu trúc** cần sup trên mọi giá trị, ở đây được xấp xỉ bằng 4 presets. Vì vậy screen là một heuristic, không phải một điều kiện cần cấp cấu trúc. (ii) "Every calibration case" là 6 trường hợp trên 2 mạch đã biết (Table V). (iii) Audit chỉ phủ 3 trong 27 cấu trúc bị loại, và cả 3 có power ratio âm, xa ngưỡng (VI-D); bài tự thừa nhận điều này. (iv) Giả thiết I(V) không tăng không được kiểm tra cho từng cấu trúc.
- *Cần làm:* (a) Audit toàn bộ (hoặc một mẫu ngẫu nhiên ≥ 30) cấu trúc bị loại, gồm cả cấu trúc từ random baseline và từ benchmark, với full sizing budget; báo cáo false-rejection rate với CI. (b) Quét α (ví dụ 0.25/0.5/0.75/1.0) và vẽ trade-off simulations tiết kiệm vs false rejections. (c) Kiểm tra monotonicity bằng cách đo Pnet ở hai điện áp (ví dụ 1.8 V và 2.4 V), rẻ. (d) Sửa Abstract: "necessary condition for a given sizing, used as a heuristic over presets".
- *Công sức:* 2–3 ngày máy, 1 ngày viết.

**M6. Held-out và Monte Carlo cho thấy thiết kế không có margin, và tiêu chí gây thất bại cần được xem lại.**

- *Ở đâu:* VI-E (27/35 trượt H4, cả 27 vì "settled", 12 thêm ripple; MC median 25% ở H4; thiết kế tệ nhất chỉ 31% ở S2, một search condition), Table VI (MC pass median 0–50%), IV-C (sizer dừng ở thiết kế feasible đầu tiên), IV-F (16 mẫu MC).
- *Vì sao quan trọng:* (i) Dừng ở feasible đầu tiên tạo ra thiết kế nằm sát biên, nên ngay cả search condition cũng chỉ đạt 31% dưới dung sai. Một thiết kế với yield 31% không dùng được trên board. (ii) H4 thất bại vì dv > 20 mV giữa hai cửa sổ cuối của một transient 0.8 s, trong khi điện áp vẫn nằm trong cửa sổ \[1.8, 3.6\] V (VI-B). Đây có thể là artifact của độ dài mô phỏng hơn là lỗi chức năng; witness cũng trượt. (iii) H4 (85 °C + tải nặng) nằm ngoài vùng các search conditions bao (bài nói ở VI-E), nên đây là ngoại suy, không phải tổng quát hóa. (iv) 16 mẫu MC quá ít: 4/16 = 25% có Clopper–Pearson 95% CI \[7%, 52%\]. Thiếu dung sai điện áp zener (thường ±2–5%, quan trọng khi clamp 3.3 V sát giới hạn 3.6 V), tham số diode, và nhiệt độ trong MC.
- *Cần làm:* (a) Báo cáo held-out theo từng tiêu chí; chạy lại H4 với transient dài hơn (2–5 s) hoặc periodic steady-state để biết "settled" có phải thất bại thật. (b) Thêm một biến thể sizing có margin (score thưởng margin dương, hoặc tiếp tục sizing sau feasible để cực đại margin nhỏ nhất), và so yield. (c) MC ≥ 200 mẫu cho thiết kế cuối cùng, thêm dung sai zener/diode và nhiệt độ, báo yield với CI. (d) Đặt lại H4 là "extrapolation test" trong văn bản.
- *Công sức:* (a), (c) 1–2 ngày; (b) 3–5 ngày.

**M7. Thống kê của benchmark chưa đúng thiết kế thí nghiệm, và prompt trung tính đã được chỉnh trên chính benchmark.**

- *Ở đâu:* VI-F, Table VIII, Abstract (p = 0.08, p = 0.03).
- *Vì sao quan trọng:* (i) Fisher gộp 25 run bỏ qua việc run lồng trong đặc tả (P1–P5 có độ khó rất khác nhau). Phải phân tầng. Tôi thử Cochran–Mantel–Haenszel cho full vs hinted (với hiệu chỉnh 0.5 vì có ô bằng 0, nên chỉ là xấp xỉ) và được p ≈ 0.08, cùng kết luận nhưng phải làm bằng exact stratified test hoặc mixed-effects logistic regression. (ii) Random chỉ có 3 seeds/đặc tả so với 5; riêng P1, 4/5 vs 0/3 cho p = 0.14 (tôi tính). (iii) "A first version of the neutral prompt... the runs reported here use a corrected example": prompt được sửa sau khi thấy kết quả trên benchmark, là researcher degrees of freedom. (iv) 7/25 có CI \[12%, 49%\] và 14/25 có CI \[35%, 76%\]: hai khoảng chồng nhau; "its direction is consistent" (VI-F) không đủ để kết luận "the hints carry part of the success". Power của so sánh 56% vs 28% với 25 run/arm chỉ khoảng 0.4 theo tính toán của tôi.
- *Cần làm:* Phân tích phân tầng theo đặc tả; cân bằng seeds (≥ 10/đặc tả/arm); đóng băng prompt trên một tập phát triển riêng (đặc tả không nằm trong P1–P5) rồi mới chạy benchmark; công bố mọi phiên bản prompt; khai báo trước tập phép so sánh và hiệu chỉnh Holm cho chúng.
- *Công sức:* 2–3 ngày máy, 1 ngày phân tích.

**M8. Định vị novelty cần viết lại.**

- *Ở đâu:* Contributions 1–4 (Section I), II-A ("to our knowledge no prior work searches over interface topologies automatically"), II-E, Table I (cột "Unseen conditions" ghi "no" cho mọi công trình trước).
- *Vì sao quan trọng:* Pipeline được thừa nhận là lấy từ \[9\]; mẫu "LLM đề xuất + evaluator + feedback" là của ELM/FunSearch \[28\], \[29\] và AnalogCoder \[10\]; feedback từ SPICE đã có ở Nau et al. \[25\]. Phần thật sự mới là miền ứng dụng và giao thức đánh giá. Về Table I: theo hiểu biết của tôi, nhóm McConaghy–Gielen có công trình variation-aware topology synthesis (mở rộng của MOJITO, khoảng 2009) đánh giá thiết kế dưới biến thiên process; tôi không chắc trích dẫn chính xác, tác giả cần kiểm tra. Đánh giá theo corners cũng là chuẩn trong sizing. Câu "no prior work" cần một tìm kiếm có hệ thống (ví dụ tối ưu cấu trúc bộ chuyển đổi cho energy harvesting bằng GA); tôi không thể khẳng định có hay không.
- *Cần làm:* Viết lại contributions theo thứ tự: (1) bài toán và benchmark mới cho harvesting interfaces, (2) giao thức đánh giá có held-out/MC/contamination, (3) phân tích thực nghiệm về giá trị của prior LLM; screen và async sizing là thành phần kỹ thuật. Sửa Table I sau khi kiểm tra tài liệu.
- *Công sức:* 2–4 ngày đọc và viết.

## 4. Minor issues

1. **Metrics hứa mà không báo cáo.** V-C liệt kê end-to-end efficiency Pload/Pext, tỉ lệ cấu trúc lặp lại (repeats), và Pnet/P⋆ cho mọi thiết kế được chọn; không bảng nào ở VI có các số này. Báo cáo hoặc bỏ khỏi V-C.
2. **Figure of merit.** Pnet(1.8 V)/P⋆ không phải FoM của \[4\], \[16\]: các bài đó so công suất tối đa của mỗi mạch ở điện áp tối ưu, còn ở đây điện áp bị ghim ở 1.8 V. Câu "2.1–3.4 times... the range reported for SSHI-type interfaces \[4\]" (VI-A) vì vậy so hai đại lượng khác nhau; \[4\] báo cáo hơn 4 lần so với full bridge (như chính bài viết ở II-A). Nêu rõ định nghĩa hoặc báo cả hai.
3. **Không khớp giữa (1) và Table V.** (1) với VD = 0.25 V cho khoảng 16 µW ở S2 (III-C), nhưng mô phỏng cho Pnet = 20.8 µW. Có lẽ do Schottky ở dòng cỡ µA sụt áp thấp hơn 0.25 V; nên giải thích và cho VD hiệu dụng.
4. **Thiếu chi tiết tái lập:** tên/mô hình SPICE cụ thể của Schottky, diode silicon và zener; phiên bản LTspice ("2024" \[36\]) và Wine; top-p, max tokens, số token reasoning cho phép; toàn văn system prompt (cả hinted và neutral); quy tắc sinh mạch của random baseline; phần cứng; link code và dữ liệu.
5. **Kiểm tra hội tụ mô phỏng.** Max timestep 2 µs với ton 34–55 µs chỉ cho khoảng 17–27 bước trong một lần đảo áp. Nên báo cáo một kiểm tra chạy lại với 0.5 µs cho witness và một thiết kế được chọn.
6. **Score (IV-D)** khó đọc vì các dấu Σ bị vỡ khi dàn trang; viết dưới dạng phương trình có đánh số và giải thích trọng số 10, 1, 0.05. Quy tắc 1.3/0.82 nên đối chiếu rõ với 1/5 success rule cho (1+λ).
7. **Table VII** chỉ có một hàng ba số; gộp vào văn bản. "Correct rejections 100%" trên n = 3 gây hiểu lầm; ghi kèm CI (0/3 có 95% CI trên tới 71%).
8. **Fig. 3** khó đọc: các đường bậc thang chồng nhau; dùng median + IQR theo simulations, hoặc tách panel. **Fig. 2** nên thêm các biến thể trên benchmark trung tính.
9. **Table VI**: cột "MC pass" (median trên mọi 10 điều kiện) và câu "median pass rate... is 100% for every condition except H4" (VI-E) dễ nhầm; nêu rõ hai đơn vị tổng hợp. Thêm số run tuyệt đối bên cạnh phần trăm.
10. **Table II**: "Cp −15 %" bị ngắt dòng; H3 ghi RL = 10000 kΩ, nên viết 10 MΩ và giải thích "open load".
11. **Typo/định dạng:** "a) Prompt hints.:" (IV-E) thừa dấu; Abstract khoảng 330 từ, dài hơn giới hạn thường gặp của IEEE Transactions (khoảng 250 từ; kiểm tra hướng dẫn tác giả TCAD).
12. **Thứ tự trình bày:** pilot run nằm trong VI-A "Calibration" nhưng là động cơ thiết kế; chuyển lên I hoặc IV. "Comparison with DRL synthesis" (VII) nên có ít nhất một so sánh số simulations theo bậc độ lớn.
13. **Thông tin witness** cho từng đặc tả P2–P5 (VI-F chỉ nhắc witness của P2) cần có trong bảng, để người đọc biết mỗi đặc tả đã được chứng minh là feasible bằng cách nào.

## 5. Questions to the authors

1. SYNC controller có đóng cắt khi Vout = 0 V không? Dòng 0.5 µA được mô hình là nguồn dòng cố định hay phụ thuộc Vout? Nếu controller hoạt động từ 0 V, kết quả startup có còn ý nghĩa không?
2. Với prompt trung tính, trong 4/5 run thành công ở P1, đề xuất đầu tiên có phải vẫn là parallel SSHI + bridge + zener không? Nếu có, điều này cho thấy prior của mô hình, không phải vòng lặp, giải P1.
3. Một template-library baseline (các họ đã biết + cùng ES sizing) đạt bao nhiêu trên P1–P5? Nếu nó ngang hoặc hơn, câu chuyện của bài thay đổi ra sao?
4. Random baseline sinh mạch thế nào (phân bố số linh kiện, xác suất có SYNC + L)? Vì sao nó dừng sau 15 cấu trúc thay vì dùng hết 3000 simulations?
5. Trong các run cần hơn một model call, đề xuất ở vòng sau có thay đổi theo đúng chẩn đoán không? Có thể cho một phân tích định tính (ví dụ bao nhiêu lần diagnosis "overvoltage" dẫn tới thêm clamp)?
6. Nếu chạy H4 lâu hơn (ví dụ 3 s), bao nhiêu trong 27 thiết kế vẫn trượt "settled"? 12 thiết kế trượt ripple có trượt vì Schottky leakage ở 85 °C không?
7. Prompt trung tính được sửa bao nhiêu lần, dựa trên những run nào? Các run với phiên bản đầu có bị loại khỏi Table VIII không?
8. Trong 27 cấu trúc bị screen loại, bao nhiêu có worst-case ratio trong khoảng \[0.25, 0.5\], tức gần ngưỡng α?
9. Mô hình có xuất ra cấu trúc nào thuộc họ SECE, SSHC hay series SSHI trong toàn bộ các run không? Phân bố họ cấu trúc của tất cả đề xuất (không chỉ thiết kế được chọn) sẽ cho biết mức khám phá.
10. Code, prompts, netlists và log có được công bố không? Một run có tái lập được với một LLM khác (ví dụ một mô hình mở cỡ nhỏ hơn) không?

## 6. Claim-by-claim check

Trong 12 claim chính, 3 được hỗ trợ, 5 hỗ trợ một phần, 3 không được hỗ trợ và 1 cần kiểm chứng thêm. Cả ba claim không được hỗ trợ đều là đóng góp phương pháp được nêu trong Abstract.

| Claim | Ở đâu | Bằng chứng trong bài | Verdict |
| --- | --- | --- | --- |
| Đặc tả P1 khó: FBR trượt 5/6 search conditions | Abstract, III-C, Table IV | Phân tích (1) và mô phỏng khớp; tôi kiểm lại số | Supported |
| Full method đạt đặc tả 100%, random 0% (p = 0.008) | Abstract, VI-C, Table VI | Đúng số, nhưng với prompt chứa đáp án và random bị dừng sớm (M1, M2) | Partly |
| Ba cơ chế "make the loop practical" | Abstract, I | Ablation không tách được; không có biến thể sync-sizing (M3) | Not supported |
| Screen là điều kiện cần cho cấu trúc chưa sizing | Abstract, IV-B | Chứng minh cho một bộ giá trị; cấp cấu trúc chỉ qua 4 presets (M5) | Partly |
| Screen khớp với full simulation | Abstract, Table V, VI-D | 6 ca trên 2 mạch biết trước; audit 3/27 | Partly |
| Async sizing che được latency của mô hình | I (contribution 3), IV-C | Chỉ có một ví dụ (VI-B); không có so sánh wall-clock | Not supported |
| Diagnoses giúp mô hình sửa lỗi | I, IV-E | no\_diag không kém hơn; median 1–2 calls/run | Not supported |
| Prior của LLM làm phần lớn công việc trên P1 | Abstract, VII | 13/35 run đạt ngay ở đề xuất đầu; random 0/5 | Supported |
| Hints mang một phần thành công | VI-F | 14/25 vs 7/25, p = 0.08, không phân tầng (M7) | Partly (hướng nhất quán, chưa có ý nghĩa thống kê) |
| Method tổng quát qua 5 đặc tả và hơn random (p = 0.03) | Abstract, VI-F | 7/25 vs 0/15; P2, P3 0/5 với prompt trung tính; random yếu | Partly |
| Không công trình nào trước đây tìm kiếm topology interface tự động; prior work không đánh giá unseen conditions | II-A, Table I | Không có tìm kiếm hệ thống; variation-aware synthesis có thể mâu thuẫn (M8) | Cần kiểm chứng |
| Thiết kế là tái tổ hợp cơ chế sách giáo khoa, không phải phát minh | VI-E, VII | 35/35 cùng họ; rationale của mô hình gọi tên cơ chế | Supported |

## 7. Required work, prioritized

1. **\[Must have\]** Đưa kết quả với prompt trung tính lên làm kết quả chính; chạy lại hoặc hạ cấp campaign hinted; viết lại Abstract/Conclusion (M1). Khoảng 2 ngày.
2. **\[Must have\]** Thêm template-library baseline và LLM one-shot + sizing; cho random dùng hết ngân sách (M2). Khoảng 1 tuần.
3. **\[Must have\]** Ablation trên đặc tả không bão hòa, 20–30 seeds/arm, survival analysis cho time-to-success, thêm biến thể sync-sizing. Nếu vẫn không tách được, rút các cơ chế khỏi danh sách contributions (M3). Khoảng 1 tuần.
4. **\[Must have\]** Mô hình controller có UVLO, dòng nuôi phụ thuộc Vout và delay; ít nhất chạy lại P1 (M4a). Khoảng 1 tuần.
5. **\[Must have\]** Phân tích benchmark phân tầng theo đặc tả, cân bằng seeds, CI cho mọi tỉ lệ, Holm cho nhóm phép so sánh, công bố lịch sử prompt (M7). Khoảng 3 ngày.
6. **\[Must have\]** Audit screen trên ≥ 30 cấu trúc bị loại, quét α, sửa cách phát biểu "necessary condition" (M5). Khoảng 3 ngày.
7. **\[Must have\]** Held-out theo từng tiêu chí, H4 với transient dài hơn, MC ≥ 200 mẫu có dung sai zener/diode/nhiệt độ (M6a, M6c). Khoảng 2 ngày.
8. **\[Must have\]** Phụ lục tái lập: prompts đầy đủ, tham số sampling, mô hình linh kiện, phiên bản công cụ, link code và dữ liệu (minor 4). Khoảng 1 ngày.
9. **\[Strengthens\]** Sizing có margin/yield và so yield với feasibility stopping (M6b). Khoảng 1 tuần.
10. **\[Strengthens\]** Mô hình transducer có electromechanical coupling, hai mức k² (M4b). Khoảng 1 tuần.
11. **\[Strengthens\]** Baseline tiến hóa cấu trúc (GP/grammar) cùng ngân sách (M2c). 1–2 tuần.
12. **\[Strengthens\]** Viết lại định vị novelty và Table I sau khi rà soát tài liệu có hệ thống (M8). 2–4 ngày.
13. **\[Strengthens\]** Prototype trên board của một thiết kế được tổng hợp, đo so với mô phỏng (M4d). 4–8 tuần.
14. **\[Strengthens\]** Các minor issues 1–3 và 5–13. 2–3 ngày.

## 8. Venue fit and recommendation

| Venue | Khuyến nghị | Lý do |
| --- | --- | --- |
| IEEE TCAD (hoặc tạp chí top tương đương) | Major revision | Giao thức đánh giá và sự trung thực đáng giá, nhưng các contribution về phương pháp chưa được chứng minh, baseline yếu, và kết quả chính dựa trên prompt rò đáp án; nếu sau revision các ablation vẫn không tách được thì rất có thể thành reject. |
| DAC / ICCAD | Reject (dạng hiện tại) | Không có vòng sửa bài, và hội đồng sẽ hỏi ngay "template baseline ở đâu" và "điều gì ở đây không phải là LLM nhớ lại SSHI"; sau khi làm mục 1–5 của Section 7 thì đáng nộp. |
| MLCAD (workshop/symposium) | Minor revision, nghiêng về accept | Một miền mới, một hệ thống hoàn chỉnh và một phân tích thẳng thắn về contamination là đúng loại đóng góp của venue này, miễn là Abstract được viết lại theo M1. |

**Độ tin cậy: 4/5.** Tôi chắc về thống kê (đã tính lại), về thiết kế baseline/ablation, và về các điểm mạch (cold start, coupling, margin). Tôi kém chắc nhất ở ba điểm: (1) liệu có công trình nào đã tự động tìm kiếm topology cho harvesting interfaces (tôi không kiểm tra được); (2) trích dẫn chính xác của công trình variation-aware synthesis của nhóm McConaghy; (3) một số tham chiếu 2025–2026 trong bài (EXPLORE \[23\], Nau et al. \[25\], LaMAGIC2 \[22\]) mà tôi không xác minh được nội dung. Ngoài ra tôi không thấy mã nguồn nên không kiểm được SYNC controller thực sự được mô hình thế nào ở 0 V.

## 9. What would make this a strong paper

Phiên bản tôi sẵn sàng bảo vệ là một bài đặt câu hỏi "prior của một LLM tổng quát đáng giá bao nhiêu trong topology synthesis, so với một thư viện các họ mạch đã biết và một tìm kiếm tiến hóa?", trả lời trên một benchmark harvesting interfaces được thiết kế cẩn thận. Benchmark đó có các bậc độ khó: đặc tả giải được bằng một họ sách giáo khoa, đặc tả cần ghép hai cơ chế, và đặc tả mà không họ nào trong thư viện giải được (P2 và P5 là những mầm tốt). Controller có UVLO và delay, transducer có coupling, và sizing tối ưu margin thay vì dừng ở feasible đầu tiên. Prompt được đóng băng trên tập dev riêng, mỗi arm có 20–30 seeds, kết quả báo bằng CI và survival curves. Contribution chính sẽ là benchmark có contamination control cộng phân tích định lượng giá trị của prior; screen và async sizing trở thành thành phần kỹ thuật được đo riêng. Nếu thêm được một prototype đo trên board, bài sẽ đứng được ở cả TCAD lẫn IEEE Trans. Power Electronics.

**Thí nghiệm đơn lẻ có giá trị nhất:** template-library baseline (các họ FBR, doubler, parallel/series SSHI, SECE, SSHC, có/không zener clamp, cùng ES sizing, cùng ngân sách 3000 simulations) chạy trên P1–P5 với cùng số seeds như full method với prompt trung tính. Kết quả này quyết định câu chuyện: nếu template thắng ở P1/P4 và thua ở P2/P5, bài có một claim rõ ràng và bảo vệ được về nơi LLM thực sự có ích; nếu template thắng mọi nơi, tác giả cần biết điều đó trước khi reviewer chỉ ra.
