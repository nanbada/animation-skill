# animation-skill

다른 Muse가 그대로 가져다 쓸 수 있는 애니메이션·영상 제작 스킬 모음입니다.

## 스킬

| 스킬 | 설명 | 경로 |
|---|---|---|
| living-painting | 정지 그림을 살아 움직이는 영상으로 만드는 파이프라인. 키 이미지 → 장면 애니메이션 → 크로스페이드 조립 → 음악·검수. 16:9와 9:16, 루프 배경화면, 몽타주, 모프 여정 모드 포함 | [`skills/living-painting/SKILL.md`](skills/living-painting/SKILL.md) |

## 예제 영상 — A Living Chinese Painting

이 스킬의 제작 파이프라인으로 만든 영상 2개입니다. 강남 수향 공필화풍 장면
8개를 장면당 5초씩 애니메이션해 1초 크로스페이드로 이었고, 비율이 바뀔 때
레터박스로 줄이지 않고 키 이미지를 다시 생성한 사례입니다.
자세한 제작 기록은 [사례 문서](skills/living-painting/examples/jiangnan-case-study.md)를 보세요.
아래 파일은 저장소용 미리보기 압축본이며, 썸네일을 누르면 영상이 열립니다.

### 16:9 가로 버전 (33초)

[![A Living Chinese Painting 16:9](skills/living-painting/examples/media/a-living-chinese-painting-16x9.jpg)](skills/living-painting/examples/media/a-living-chinese-painting-16x9.mp4)

- 미리보기: 960×540, 33초 · 원본 제작 사양: 1280×720, 33초, 30fps
- 파일: [`a-living-chinese-painting-16x9.mp4`](skills/living-painting/examples/media/a-living-chinese-painting-16x9.mp4)

### 9:16 세로 버전 (33초, 릴스)

[![A Living Chinese Painting 9:16](skills/living-painting/examples/media/a-living-chinese-painting-9x16.jpg)](skills/living-painting/examples/media/a-living-chinese-painting-9x16.mp4)

- 미리보기: 540×960, 33초 · 원본 제작 사양: 1080×1920, 33초, 30fps, 조용한 카페 피아노 음악
- 파일: [`a-living-chinese-painting-9x16.mp4`](skills/living-painting/examples/media/a-living-chinese-painting-9x16.mp4)
- 게시본: [Instagram 릴스](https://www.instagram.com/reel/DhI7glvOFmR/)

## 다른 Muse에 설치하기

Muse의 커스텀 스킬 폴더에 스킬 디렉터리를 그대로 복사합니다.

```bash
git clone https://github.com/nanbada/animation-skill.git
cp -r animation-skill/skills/living-painting ~/workspace/custom-skills/living-painting
```

복사 후 새 대화에서 "living painting skill로 세로 영상 만들어줘"처럼 요청하면
`SKILL.md`의 절차를 따릅니다. 스킬 본문은 특정 계정·로컬 경로에 의존하지 않으며,
참조 분석·조립 스크립트와 프롬프트 라이브러리, 품질 루브릭을 함께 포함합니다.

## 사용예제 프롬프트 (한국어)

아래 프롬프트를 그대로 복사해 Muse에게 보내면 됩니다. 주제·비율·길이만 바꿔 쓰세요.
게시·업로드가 포함된 예제는 실행 전에 확인을 받는 흐름까지 포함합니다.

### 기본 제작

1. > living painting skill로 강남 수향 마을을 주제로 9:16 세로 릴스 33초를 만들어줘. 장면 8개, 장면당 5초, 1초 크로스페이드, 청록과 금색 팔레트, 배·사람·잎·물결이 모두 움직여야 해. 배경음악은 조용한 카페 피아노로 하고, 완성본은 품질 루브릭으로 채점해서 보여줘.

2. > living painting skill로 동양 정원 몽타주를 16:9 가로 30초로 만들어줘. 꽃가지와 버드나무 전경 프레임, 역광과 안개, 수면 반사를 반복 모티프로 쓰고, 장면 길이는 2초와 5초를 섞어 리듬을 만들어줘.

3. > living painting skill로 가을 단풍 사찰을 주제로 세로 영상 24초를 만들어줘. 익스트림 와이드에서 시작해 종소리 나는 처마 디테일 클로즈업을 클라이맥스에 두고, 마지막은 와이드 릴리스로 끝내줘. 붉은 단풍을 포인트색으로 반복해줘.

4. > living painting skill로 비 오는 한옥 골목을 9:16으로 만들어줘. 젖은 돌바닥 반사, 처마에서 떨어지는 빗방울, 우산 쓴 작은 인물이 골목 안쪽으로 걸어가는 동선을 넣어줘. 글자 간판은 넣지 마.

5. > living painting skill로 밤 등불 시장을 가로 16:9 40초로 만들어줘. 따뜻한 등불빛과 차가운 밤하늘 대비, 운하에 비친 불빛, 작은 배가 다리 아래를 지나가는 장면을 넣어줘. 음악은 고쟁과 물소리 위주로 해줘.

### 모드별

6. > living painting skill의 루프 배경화면 모드로 바다 위 작은 역 장면을 9:16, 14초로 만들어줘. 카메라는 고정하고 잎 흔들림·물결 반짝임·구름 흐름만 미세하게 움직여서 처음과 끝 프레임이 이어지게 해줘. 색은 코발트 하늘, 청록 바다, 붉은 열차 세 블록으로 단순하게.

7. > living painting skill의 모프 여정 모드로 눈 덮인 마을 영상을 16:9, 12초로 만들어줘. 큰 나무를 공유 앵커로 고정하고 집 풍경이 말 탄 인물, 붉은 우산, 붉은 벽으로 컷 없이 변하게 해줘. 여백을 넉넉히 두고 붉은색만 포인트로 반복해줘.

8. > living painting skill의 몽타주 모드로 봄꽃 언덕과 전통 의상 인물을 9:16, 30초로 만들어줘. 풍경 와이드에서 직물 자수 디테일, 인물 클로즈업으로 스케일 래더를 단계화하고, 바람에 날리는 소매와 꽃잎을 주 움직임으로 해줘. 얼굴과 손이 무너지지 않게 검수해줘.

9. > living painting skill로 구름 위 절과 계단을 주제로 가로 영상 32초를 만들어줘. 흰 벽·검은 기와·소나무의 절제된 팔레트, 계단을 따라가는 작은 인물, 창틀 프레임 장면을 섞어줘. 흰 면의 하이라이트가 날아가지 않게 해줘.

### 주제별

10. > living painting skill로 겨울 온천 마을을 9:16 세로로 만들어줘. 김이 피어오르는 노천탕, 눈 내리는 지붕, 따뜻한 창빛과 차가운 눈빛 대비를 넣어줘. 음악은 오르골 말고 펠트 피아노로 해줘.

11. > living painting skill로 북유럽 피오르와 작은 항구 마을을 16:9로 만들어줘. 잔잔한 수면 반사, 느리게 지나가는 배, 갈매기, 낮은 구름을 넣고 채도는 낮춰서 고급스럽게 해줘.

12. > living painting skill로 봄날 파리 카페 거리를 세로 영상으로 만들어줘. 벚꽃잎이 떨어지고, 자전거가 천천히 지나가고, 카페 창에 빛이 반짝이게 해줘. 간판 글자는 넣지 말고 빈 간판으로 해줘.

13. > living painting skill로 사막 오아시스와 대상 행렬을 가로 영상으로 만들어줘. 모래 언덕의 곡선 유도선, 야자수 그늘, 물가의 반짝임을 넣고 황금 시간대 빛으로 전체를 묶어줘.

14. > living painting skill로 해저 산호 궁전을 9:16으로 만들어줘. 빛줄기가 물속으로 내려오고, 작은 물고기 떼와 해초가 서로 다른 속도로 움직이고, 거북이 한 마리가 천천히 가로질러 가게 해줘.

15. > living painting skill로 오래된 도서관 속 세계를 가로 영상으로 만들어줘. 책장 사이로 빛이 들어오고, 먼지가 떠다니고, 책 페이지가 바람에 넘어가며 작은 종이배가 날아가게 해줘.

16. > living painting skill로 미래 도시와 폭포를 16:9, 40초로 만들어줘. 항공 establishing 샷에서 시작해 폭포 모티프를 반복하고, 마지막은 창가 인물의 실내 샷으로 릴리스해줘. 건물 간판 글자는 넣지 마.

### 고급·응용

17. > living painting skill로 같은 주제를 16:9와 9:16 두 버전으로 만들어줘. 비율이 바뀌면 레터박스로 줄이지 말고 각 비율에 맞는 키 이미지를 따로 생성해줘. 두 버전의 장면 순서와 팔레트는 같게 유지해줘.

18. > 이 참조영상 링크를 living painting skill의 analyze_reference.py로 분석해서 사양·컷·움직임량을 알려주고, 구도를 복제하지 말고 기법만 차용해서 새 주제의 장면 계획을 세워줘. 참조를 읽지 못하면 실패와 차이 가능성을 먼저 밝혀줘.

19. > living painting skill의 가우시안 포인트 클라우드 분기로 이 키 이미지를 점 구름 영상으로 만들어줘. 입자는 픽셀 이하로 미세하게, 전환 시 입자 흩어짐은 제거하고 크로스페이드로 해줘. 사람과 배는 이 방식으로 움직일 수 없다는 한계를 먼저 알려줘.

20. > living painting skill로 만든 영상의 커버 이미지와 영문 캡션, 해시태그 5개 이내, FAQ 고정 댓글까지 준비해줘. 해시태그는 #MadeWithMuse로 쓰고, 업로드와 게시는 내가 확인한 뒤에만 실행해줘. 게시 후에는 AI 라벨 표시까지 확인해줘.

## 구성

```text
skills/living-painting/
├── SKILL.md                        # 스킬 본문 (절차·규칙·체크리스트)
├── references/
│   ├── reference-studies.md        # 참조영상 7편 분석과 차용 원칙
│   ├── prompt-library.md           # 스타일 락·장면·움직임 프롬프트 모음
│   └── quality-rubric.md           # 100점 품질 채점과 통과 기준
├── scripts/
│   ├── analyze_reference.py        # 참조영상 사양·컷·움직임량·컨택트시트 분석
│   └── assemble_living_painting.py # FFmpeg 크로스페이드 조립
├── templates/
│   └── scene-plan.md               # 프로젝트 브리프·장면 계획 양식
└── examples/
    ├── jiangnan-case-study.md      # 16:9·9:16 제작 사례
    └── media/                      # 예제 영상 2개(16:9·9:16 미리보기)와 썸네일
```

## 원칙

- 참조영상은 기법을 배우는 용도로만 분석합니다. 원본 영상·프레임은 이 저장소에
  포함하지 않으며, 구도·캐릭터를 그대로 복제하지 않습니다.
- 비율이 바뀌면 레터박스로 축소 배치하지 않고 해당 비율로 다시 제작합니다.
- 생성 전 핵심 움직임 요소를 목록화하고, 결과에서 요소별로 실제 움직임을 검수합니다.
