# ■ 문제  작업자 교육·자격 이수 기록으로 만료·임박을 판정해 화면에 출력하고,
#         조치가 필요한 것만 CSV와 게시용 알림문으로 저장하는 도구를 AI와 함께 만들어라.
# ■ 데이터  data/certs.csv : 사번, 이름, 교육명, 이수일(YYYY-MM-DD), 유효일수
# ■ 규칙  만료일 = 이수일 + 유효일수 / 오늘 = 2026-12-11
#         남은 일수 < 0 → 만료, 0~30 → 임박, 나머지 → 정상
# ■ 순서  ① prompt_cert.md 5요소 채우기 → ② 의사코드 받고 검토 → ③ 코드 받기
#         ④ 아래에 붙여 넣고 줄마다 내 말로 주석 → ⑤ 출력 예와 비교
# ■ 출력 예
#   만료 서보건 정기안전교육 만료일 2026-11-18 남은 -23 일
#   ... (남은 일수가 적은 순)
#   상태별: {'만료': 3, '임박': 6, '정상': 3}
#   저장: alerts/cert_alerts.csv 9 건 / alerts/notice_20261211.txt
#   [교육·자격 만료 알림] 2026-12-11 기준
#   - 서보건(W010) 정기안전교육 : 23일 지남 → 해당 작업 투입 금지
#
# ===== AI로 만든 코드 - 줄마다 내 말로 주석 =====
import csv, os  # CSV 파일 입출력과 폴더 생성을 위한 표준 라이브러리 불러오기
from datetime import datetime, timedelta  # 날짜 계산(더하기·빼기)을 위한 모듈 불러오기

TODAY = datetime(2026, 12, 11)  # 판정 기준이 되는 오늘 날짜(2026-12-11) 고정

def load_certs(path):  # CSV 파일을 읽어 딕셔너리 리스트로 불러오는 함수
    with open(path, "r", encoding="utf-8") as f:  # 한글이 깨지지 않게 utf-8 읽기 모드로 열기
        rows = list(csv.DictReader(f))  # 첫 줄을 키로 삼아 모든 행을 딕셔너리 리스트로 변환
    for r in rows:  # 읽어온 각 작업자 기록을 하나씩 순회
        r["유효일수"] = int(r["유효일수"])  # 날짜 덧셈을 위해 문자열인 유효일수를 정수로 변환
    return rows  # 변환이 끝난 전체 데이터 리스트 반환

def evaluate_certs(rows, today=TODAY):  # 만료일·남은일수·상태를 계산하고 정렬하는 함수
    evaluated = []  # 판정 결과를 담을 빈 리스트 준비
    for r in rows:  # 각 이수 기록을 하나씩 꺼내 계산
        done_date = datetime.strptime(r["이수일"], "%Y-%m-%d")  # 문자열 이수일을 날짜(datetime) 객체로 변환
        expire_date = done_date + timedelta(days=r["유효일수"])  # 이수일에 유효일수를 더해 만료일 계산
        remain_days = (expire_date - today).days  # 만료일에서 오늘을 빼서 남은 일수(정수) 구하기

        if remain_days < 0:  # 남은 일수가 0보다 작으면(이미 지났으면)
            status = "만료"  # 상태를 '만료'로 판정
        elif remain_days <= 30:  # 0일 이상 30일 이하로 남았으면(경계값 0, 30 포함)
            status = "임박"  # 상태를 '임박'으로 판정
        else:  # 30일보다 많이 남았으면
            status = "정상"  # 상태를 '정상'으로 판정

        item = dict(r)  # 원본 딕셔너리를 복사해 새 항목 생성
        item["만료일"] = expire_date.strftime("%Y-%m-%d")  # 계산된 만료일을 YYYY-MM-DD 문자열로 저장
        item["남은일수"] = remain_days  # 정렬과 출력을 위해 남은 일수 저장
        item["상태"] = status  # 판정된 상태(만료/임박/정상) 저장
        evaluated.append(item)  # 완성된 기록을 결과 리스트에 추가

    return sorted(evaluated, key=lambda x: x["남은일수"])  # 남은 일수가 적은 순(오름차순)으로 정렬해 반환

def save_alert_csv(alerts, path):  # 조치 대상(만료·임박)만 CSV 파일로 저장하는 함수
    os.makedirs(os.path.dirname(path), exist_ok=True)  # 저장할 폴더(alerts)가 없으면 자동 생성
    fields = ["사번", "이름", "교육명", "이수일", "유효일수", "만료일", "남은일수", "상태"]  # CSV 열 제목 순서 지정
    with open(path, "w", encoding="utf-8", newline="") as f:  # 빈 줄 방지를 위해 newline="" 지정 후 쓰기 모드 열기
        writer = csv.DictWriter(f, fieldnames=fields)  # 지정한 열 순서대로 딕셔너리를 쓰는 객체 생성
        writer.writeheader()  # 첫 번째 줄에 열 제목(헤더) 기록
        writer.writerows(alerts)  # 조치 대상 목록 전체를 한 번에 CSV에 기록

def save_notice_txt(alerts, today, path):  # 게시용 텍스트 알림문을 파일로 저장하는 함수
    os.makedirs(os.path.dirname(path), exist_ok=True)  # 저장할 폴더가 없으면 자동 생성
    lines = [f"[교육·자격 만료 알림] {today.strftime('%Y-%m-%d')} 기준"]  # 알림문 첫 줄 제목 작성
    for a in alerts:  # 조치 대상(만료·임박)을 한 명씩 순회
        if a["상태"] == "만료":  # 이미 만료된 경우
            msg = f"- {a['이름']}({a['사번']}) {a['교육명']} : {abs(a['남은일수'])}일 지남 → 해당 작업 투입 금지"  # 지남 일수와 투입 금지 문구 작성
        else:  # 만료가 임박한 경우(0~30일)
            msg = f"- {a['이름']}({a['사번']}) {a['교육명']} : {a['남은일수']}일 남음 → 기한 내 보수교육 이수 요망"  # 남은 일수와 교육 안내 문구 작성
        lines.append(msg)  # 완성된 한 줄을 알림문 리스트에 추가

    notice_text = "\n".join(lines)  # 리스트의 각 줄을 줄바꿈(\n)으로 이어 하나의 문자열로 합치기
    with open(path, "w", encoding="utf-8") as f:  # 텍스트 파일을 쓰기 모드로 열기
        f.write(notice_text + "\n")  # 합친 알림문 내용을 파일에 저장
    return notice_text  # 화면 출력용으로 알림문 문자열 반환

# --- 메인 실행 흐름 ---
rows = load_certs("data/certs.csv")  # 원본 이수 기록 CSV 불러오기
evaluated = evaluate_certs(rows, TODAY)  # 전체 기록에 대해 만료·임박·정상 판정 및 정렬 수행

for e in evaluated:  # 정렬된 전체 기록을 하나씩 화면에 출력
    print(f"{e['상태']} {e['이름']} {e['교육명']} 만료일 {e['만료일']} 남은 {e['남은일수']} 일")  # 출력 예 형식에 맞춰 출력

counts = {"만료": 0, "임박": 0, "정상": 0}  # 상태별 건수를 세기 위한 딕셔너리 초기화
for e in evaluated:  # 전체 판정 결과를 순회하며
    counts[e["상태"]] += 1  # 해당 상태의 카운트를 1씩 증가
print("상태별:", counts)  # 상태별 집계 결과 출력

alerts = [e for e in evaluated if e["상태"] in ("만료", "임박")]  # '정상'을 제외한 만료·임박 대상만 추출
csv_path = "alerts/cert_alerts.csv"  # 저장할 경보 CSV 경로 지정
txt_path = f"alerts/notice_{TODAY.strftime('%Y%m%d')}.txt"  # 오늘 날짜가 들어간 알림문 파일 경로 지정

save_alert_csv(alerts, csv_path)  # 조치 대상 CSV 저장 실행
notice_text = save_notice_txt(alerts, TODAY, txt_path)  # 게시용 알림문 저장 실행

print(f"저장: {csv_path} {len(alerts)} 건 / {txt_path}")  # 저장된 파일 경로와 조치 대상 건수 출력
print(notice_text)  # 생성된 게시용 알림문 내용을 화면에도 출력

# 보고: 만료자 3명(서보건·정안전·최현장)은 재이수 완료 전까지 해당 위험작업 투입을 즉시 제한하고 현장 관리자에게 개별 통보합니다.
# ===== AI 코드 끝 =====