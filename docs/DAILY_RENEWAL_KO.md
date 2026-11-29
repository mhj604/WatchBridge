# 매일 오후 2시 자동 서명 갱신

2026-11-29 최종 요청에 따라 **Mac 현지 시각 매일 14:00**에 한 번 실행합니다. 소유자 Mac은 한국 시간입니다. 1분 반복 확인과 로그인 직후 추가 실행은 제거했습니다. 연결이 안 되거나 워치가 잠겨 있으면 다음 날 같은 시간에 다시 시도합니다.

1분 방식도 갱신 성공 후 24시간은 기기 연결을 시도하지 않아 항상 통신하는 구조는 아니었습니다. 다만 갱신 대기 중에는 매분 연결을 시도했습니다. 배터리 소모를 실측하지 않았으므로 영향이 없다고 단정하지 않고, 반복 실행을 줄이는 방향을 적용했습니다.

기존 갱신 설정이 준비된 Mac에서:

```sh
python3 tools/install-watch-weekly-renew.py --mode daily --hour 14 --minute 0
```

도구 기본값도 `daily`, 14:00입니다. 기존 LaunchAgent 한 개의 실행 조건만 교체하며 `StartCalendarInterval`의 Hour=14, Minute=0을 사용합니다. 분 단위 `StartInterval`, `RunAtLoad`, 요일 제한은 없습니다. Mac이 예정 시각에 잠자기 상태였다면 macOS가 깨어난 뒤 밀린 달력 실행을 처리할 수 있습니다. 꺼져 있는 Mac에서는 실행되지 않습니다. [Apple 예약 문서](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html).

실제 갱신에는 Mac 인터넷·Xcode 로그인·워치 개발 연결·잠금 해제가 필요합니다. 단순 확인 중에는 Mac 잠자기를 막지 않으며, 실제 처리에 들어간 동안만 잠자기 방지를 요청합니다. 갱신 중 설치 도구가 기존 작업을 중단하지 않게 실행 잠금을 유지합니다.

11월 29일 실제 갱신은 이미 완료됐으며 **워치·위젯 0.5.33 / 빌드 67**, 가장 이른 새 만료 **12월 6일 15:22 KST**를 유지합니다. 이번 변경은 예약만 바꾸며 추가 재서명·워치 재설치·등록 초기화를 하지 않습니다. 완료 알림 처리와 기존 차량 설정도 유지합니다. 과거 [1분 방식과 당시 갱신 기록](CONNECTED_RENEWAL_KO.md)은 이력으로 보관합니다.
