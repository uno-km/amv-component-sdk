# amv-component-sdk

AMEVA Component Protocol v1 공유 SDK.

7개 `amv-*` 패키지(구: `termux-*`)가 공통으로 사용하는 ComponentControl 추상 계층, 상태 파일 원자적 읽기/쓰기,
Model/Instance Registry, JSON Schema 계약 검증 및 표준 출력 포맷터를 제공합니다.

## 사용 대상

- amv-llamacpp
- amv-stt
- amv-tts
- amv-vision
- amv-diffusion
- amv-train
- amv-playwright
- amv-bitnet

## 설치 (개발용)

```bash
pip install -e .
```

## 표준 라이브러리만 사용 (외부 의존성 없음)

## 설치 (Install)

PyPI(`amv-component-sdk`)에서 설치합니다. 같은 파일은 GitHub Releases에도 있고, 설치 전 `SHA256SUMS`로 해시를 확인할 수 있습니다.
이전 이름 `ameva-component-sdk`(0.1.2 이하)와는 같은 import 패키지(`ameva_component`)를 설치하므로 함께 두지 말고 `pip uninstall ameva-component-sdk` 후 설치하십시오.

```bash
pip install amv-component-sdk
```

Python 3.8 이상, 표준 라이브러리만 사용합니다.
