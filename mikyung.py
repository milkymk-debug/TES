<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>천연기념물 새 서식지</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header>
        <h1>🦅 천연기념물 새 서식지 정보</h1>
    </header>
    <main>
        <div class="search-container">
            <button id="loadButton">정보 불러오기</button>
        </div>
        <div id="loading" class="loading-spinner" style="display:none;"></div>
        <ul id="data-list">
            </ul>
    </main>
    <script src="script.js"></script>
</body>
</html>
style.css (CSS)
CSS

body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    background-color: #f4f7f6;
    margin: 0;
    padding: 20px;
}

header {
    text-align: center;
    color: #333;
}

.search-container {
    text-align: center;
    margin-bottom: 20px;
}

#loadButton {
    padding: 10px 20px;
    font-size: 16px;
    background-color: #007bff;
    color: white;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    transition: background-color 0.3s;
}

#loadButton:hover {
    background-color: #0056b3;
}

.loading-spinner {
    border: 4px solid #f3f3f3;
    border-top: 4px solid #3498db;
    border-radius: 50%;
    width: 30px;
    height: 30px;
    animation: spin 1s linear infinite;
    margin: 20px auto;
}

@keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

#data-list {
    list-style: none;
    padding: 0;
}

#data-list li {
    background-color: #ffffff;
    border: 1px solid #ddd;
    border-radius: 8px;
    padding: 15px;
    margin-bottom: 10px;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
}

#data-list li strong {
    font-size: 1.2em;
    color: #2c3e50;
    display: block;
    margin-bottom: 5px;
}

#data-list li span {
    font-size: 0.9em;
    color: #555;
    background-color: #eee;
    padding: 3px 8px;
    border-radius: 12px;
}
script.js (JavaScript)
JavaScript

document.getElementById('loadButton').addEventListener('click', fetchData);

async function fetchData() {
    const listElement = document.getElementById('data-list');
    const loadingElement = document.getElementById('loading');
    
    // 로딩 시작
    listElement.innerHTML = '';
    loadingElement.style.display = 'block';

    // ‼️ 중요: 본인의 공공데이터 API 키를 입력하세요
    // data.go.kr에서 '국가지정문화재' API를 신청해야 합니다.
    const SERVICE_KEY = "YOUR_API_KEY_HERE"; // 👈 여기에 발급받은 키를 꼭 넣으세요!

    // 문화재청 '국가지정문화재' API 예시 (천연기념물(04)만 조회)
    // 실제로는 '조류'만 필터링하는 상세 파라미터가 필요할 수 있습니다.
    const API_URL = `http://www.cha.go.kr/cha/SearchKindOpenapiList.do?ccbaKdcd=04&serviceKey=${SERVICE_KEY}&pageUnit=20`;

    try {
        // ‼️ 중요: CORS 오류 발생 가능성이 높습니다. (아래 3단계 참고)
        const response = await fetch(API_URL);

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const xmlText = await response.text();
        
        // XML 파싱
        const parser = new DOMParser();
        const xmlDoc = parser.parseFromString(xmlText, "text/xml");

        // <item> 태그들을 모두 찾습니다.
        const items = xmlDoc.querySelectorAll("item");

        if (items.length === 0) {
            listElement.innerHTML = '<li>데이터를 가져오지 못했습니다. API 키 또는 XML 응답 구조를 확인하세요.</li>';
            console.log(xmlText); // 디버깅용
            return;
        }

        items.forEach(item => {
            const name = item.querySelector('ccbaMnm1')?.textContent || '이름 없음';
            const address = item.querySelector('ccbaLcad')?.textContent || '주소 정보 없음';
            const species = item.querySelector('ccbaAsno')?.textContent || '정보 없음'; // 예시 (정확한 태그 확인 필요)

            // '새' 또는 '조류' 관련 데이터만 필터링 (예시)
            // ‼️ 실제 API 응답을 보고 정확한 필터링 로직을 추가해야 합니다.
            if (name.includes('새') || name.includes('조류') || name.includes('두루미') || name.includes('독수리')) {
                const li = document.createElement('li');
                li.innerHTML = `
                    <strong>${name}</strong>
                    <p>서식지 (주소): ${address}</p>
                    <span>분류 번호: ${species}</span>
                `;
                listElement.appendChild(li);
            }
        });

    } catch (error) {
        console.error('Fetch error:', error);
        listElement.innerHTML = `<li>오류 발생: ${error.message}. (CORS 문제일 수 있습니다. 콘솔을 확인하세요.)</li>`;
    } finally {
        // 로딩 완료
        loadingElement.style.display = 'none';
    }
}
