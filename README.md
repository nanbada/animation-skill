# animation-skill

다른 Muse가 그대로 가져다 쓸 수 있는 애니메이션·영상 제작 스킬 모음입니다.

## 스킬

| 스킬 | 설명 | 경로 |
|---|---|---|
| living-painting | 정지 그림을 살아 움직이는 영상으로 만드는 파이프라인. 키 이미지 → 장면 애니메이션 → 크로스페이드 조립 → 음악·검수. 16:9와 9:16, 루프 배경화면, 몽타주, 모프 여정 모드 포함 | [`skills/living-painting/SKILL.md`](skills/living-painting/SKILL.md) |

## 다른 Muse에 설치하기

Muse의 커스텀 스킬 폴더에 스킬 디렉터리를 그대로 복사합니다.

```bash
git clone https://github.com/nanbada/animation-skill.git
cp -r animation-skill/skills/living-painting ~/workspace/custom-skills/living-painting
```

복사 후 새 대화에서 "living painting skill로 세로 영상 만들어줘"처럼 요청하면
`SKILL.md`의 절차를 따릅니다. 스킬 본문은 특정 계정·로컬 경로에 의존하지 않으며,
참조 분석·조립 스크립트와 프롬프트 라이브러리, 품질 루브릭을 함께 포함합니다.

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
    └── jiangnan-case-study.md      # 16:9·9:16 제작 사례
```

## 원칙

- 참조영상은 기법을 배우는 용도로만 분석합니다. 원본 영상·프레임은 이 저장소에
  포함하지 않으며, 구도·캐릭터를 그대로 복제하지 않습니다.
- 비율이 바뀌면 레터박스로 축소 배치하지 않고 해당 비율로 다시 제작합니다.
- 생성 전 핵심 움직임 요소를 목록화하고, 결과에서 요소별로 실제 움직임을 검수합니다.
