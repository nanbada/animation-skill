# 프롬프트 라이브러리

키 이미지와 장면 애니메이션 프롬프트의 뼈대 모음이다. 대괄호를 프로젝트에 맞게
바꾸고, 스타일 락 문장은 모든 장면에 동일하게 붙인다.

## 스타일 락 예시 (하나를 골라 전 장면 동일하게)

```text
# 동양 수묵·공필
muted teal and warm gold palette, gongbi-inspired painterly detail,
soft volumetric mist, gentle backlight, no text, no watermark

# 절제된 흰 건축·소나무
restrained palette of white walls, dark roof tiles and pine green,
sea of clouds, soft morning light, large negative space, no text, no watermark

# 채도 높은 애니메이션 여름
vivid cobalt sky, turquoise sea, clean color blocks, cumulus clouds,
dappled tree shade, nostalgic summer anime background art, no text, no watermark

# 눈·여백·포인트색
minimal winter scene, vast snowfield and overcast sky, one vermilion accent,
tiny distant figure, warm window light, quiet negative space, no text, no watermark

# 꽃·직물·인물 디테일
blush pink and sky blue palette with gold embroidery detail,
flowing silk fabric in wind, falling petals, soft golden light,
no text, no watermark
```

## 키 이미지 뼈대

```text
[vertical 9:16 / cinematic 16:9] painting: [장소와 시간대].
Foreground: [프레임 장치 — 꽃가지, 아치, 창틀, 나뭇잎 그늘].
Midground: [주인공 — 다리, 정자, 배, 작은 인물].
Background: [산, 구름, 마을, 바다 층].
Leading line: [길·강·계단이 화면 안쪽으로 이어짐].
Light: [역광과 안개 / 따뜻한 창빛과 차가운 주변광 / 황금 시간대].
Accent color: [포인트색 요소 하나].
[스타일 락]
```

세로 구도는 층을 위→아래로, 가로 구도는 전경→중경→배경으로 적는다.
나중에 움직일 요소는 이 단계에서 배치한다.

## 장면 애니메이션 뼈대

```text
Animate this exact [vertical] painting as a living painting, [5] seconds,
[16:9 landscape / vertical 9:16 portrait], no text, no watermark,
keep composition, palette and painterly style unchanged.
Primary motion: [주인공 움직임 — 방향과 경로를 구체적으로].
Secondary motion: [잎·물결·등불·구름].
Tertiary motion: [꽃잎·안개·새 — 약하게].
Camera [locked off / almost static with very slow push-in /
slow pan following the leading line]. No dialogue.
Calm ambient motion, quiet natural sound only.
```

움직임 문장은 "흔들린다"보다 경로를 적을 때 잘 된다.
예: `the small boat drifts slowly from left to right, leaving a widening wake`,
`two tiny figures walk along the pier toward the sunset, shrinking with perspective`.

## 모드별 조정

### A. 루프 배경화면

```text
Seamless loop: the final frame must match the first frame.
Only subtle looping motion — [잎 흔들림, 물결 반짝임, 구름 흐름].
Camera completely locked off. Nothing enters or leaves the frame.
```

검수: 첫 프레임과 마지막 프레임 차이를 재서 작을수록 좋다.

### B. 몽타주

- 장면 길이를 1.5~5초로 섞는다. 빠른 컷일수록 장면 내 카메라는 차분하게.
- 전환 매치: 앞 장면 끝의 색·형태·움직임 방향을 다음 장면 시작과 맞춘다.
- 클라이맥스 디테일 장면은 전체의 60~75% 지점, 마지막은 와이드 릴리스.

### C. 모프 여정

```text
One continuous morphing shot, no cuts. The [공유 앵커 — 큰 나무] stays fixed
in position and shape while the surroundings gradually transform:
[눈 덮인 집 → 말 탄 인물 → 붉은 우산 → 붉은 벽].
Slow, dreamlike transformation, palette stays [지배색] with one [포인트색] accent.
```

## 네거티브 지시 (도구가 지원할 때)

```text
no text, no watermark, no logo, no signage lettering, no extra limbs,
no morphing faces, no camera shake, no sudden zoom, no scene change,
no photorealistic skin, no cluttered background
```

## 자주 실패하는 경우

| 증상 | 원인 | 처방 |
|---|---|---|
| 새만 움직이고 나머지는 정지 | 움직임 요소를 뭉뚱그려 지시 | Primary/Secondary/Tertiary로 나눠 각각 명시 |
| 그림이 영상으로 변함 | 카메라 움직임 과다 | locked off 또는 very slow push-in으로 제한 |
| 장면마다 화풍이 다름 | 스타일 락 문장이 장면마다 다름 | 동일 문장 복사, 팔레트·빛 방향 통일 |
| 글자가 깨져 보임 | 간판·현판·로고 포함 | 빈 간판으로 지시하거나 요소 제거 |
| 얼굴·손이 무너짐 | 클로즈업 인물 | 거리 두기, 뒷모습·옆모습, 손은 소매·꽃으로 가리기 |
| 전환이 지저분함 | 입자 흩어짐·과한 효과 | 깨끗한 크로스페이드, 매치 전환 |
| 음악이 거슬림 | 오르골·금속성 타격음 | 펠트 피아노·현악 합성, 라우드니스 -16 LUFS |
