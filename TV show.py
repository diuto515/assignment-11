<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>TV Show Rating</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@tabler/icons-webfont@latest/tabler-icons.min.css" />
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { font-family: system-ui, sans-serif; background: #f5f5f0; color: #1a1a1a; padding: 2rem; }
    h1 { font-size: 22px; font-weight: 500; margin-bottom: 4px; }
    .subtitle { font-size: 14px; color: #666; margin-bottom: 1.5rem; }
    .stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-bottom: 1.5rem; }
    .stat-card { background: #ebebeb; border-radius: 8px; padding: 1rem; }
    .stat-card .label { font-size: 13px; color: #666; margin-bottom: 4px; }
    .stat-card .value { font-size: 24px; font-weight: 500; }
    .controls { display: flex; gap: 10px; margin-bottom: 1rem; flex-wrap: wrap; }
    .controls input { flex: 1; min-width: 180px; padding: 8px 12px; border: 0.5px solid #ccc; border-radius: 8px; font-size: 14px; background: #fff; }
    .controls select { padding: 8px 12px; border: 0.5px solid #ccc; border-radius: 8px; font-size: 14px; background: #fff; cursor: pointer; }
    .filter-bar { display: flex; gap: 6px; flex-wrap: wrap; align-items: center; margin-bottom: 1.5rem; }
    .filter-bar span { font-size: 13px; color: #666; }
    .chip { font-size: 12px; padding: 4px 12px; border-radius: 99px; border: 0.5px solid #bbb; background: transparent; cursor: pointer; color: #555; }
    .chip.active { background: #dbeafe; color: #1d4ed8; border-color: #93c5fd; }
    .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 12px; }
    .card { background: #fff; border: 0.5px solid #ddd; border-radius: 12px; padding: 1rem 1.25rem; }
    .card-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; }
    .card-title { font-size: 15px; font-weight: 500; line-height: 1.4; }
    .badge-score { font-size: 13px; font-weight: 500; padding: 3px 10px; border-radius: 8px; white-space: nowrap; }
    .score-high { background: #EAF3DE; color: #27500A; }
    .score-mid  { background: #FAEEDA; color: #633806; }
    .card-meta { font-size: 13px; color: #888; margin-top: 6px; display: flex; gap: 12px; flex-wrap: wrap; }
    .card-genre { margin-top: 10px; display: flex; gap: 6px; flex-wrap: wrap; }
    .genre-tag { font-size: 12px; padding: 2px 10px; border-radius: 99px; background: #f1efe8; color: #555; border: 0.5px solid #ddd; }
    .card-desc { font-size: 13px; color: #666; margin-top: 8px; line-height: 1.6; }
    .empty { text-align: center; padding: 3rem 0; color: #999; font-size: 14px; }
  </style>
</head>
<body>

  <h1><i class="ti ti-device-tv" style="font-size:22px;vertical-align:-2px;margin-right:8px"></i>TV Show ratings</h1>
  <p class="subtitle">Chỉ hiển thị các show có rating trên 8.0</p>

  <div class="stats" id="stats"></div>

  <div class="controls">
    <input type="text" id="search" placeholder="Tìm tên phim..." oninput="render()" />
    <select id="sort" onchange="render()">
      <option value="rating">Sắp xếp: rating cao nhất</option>
      <option value="year">Sắp xếp: năm mới nhất</option>
      <option value="name">Sắp xếp: tên A–Z</option>
    </select>
  </div>

  <div class="filter-bar">
    <span>Thể loại:</span>
    <div id="genres" style="display:flex;gap:6px;flex-wrap:wrap;"></div>
  </div>

  <div class="grid" id="grid"></div>

  <script>
    const shows = [
      { id:1,  name:"Breaking Bad",        year:2008, rating:9.5, genre:["Crime","Drama","Thriller"],      desc:"Giáo viên hóa học ung thư trở thành trùm ma túy." },
      { id:2,  name:"Game of Thrones",     year:2011, rating:9.2, genre:["Action","Drama","Fantasy"],      desc:"Các gia tộc tranh giành ngôi vị tối cao ở Westeros." },
      { id:3,  name:"Chernobyl",           year:2019, rating:9.4, genre:["Drama","History","Thriller"],    desc:"Thảm họa hạt nhân lớn nhất lịch sử năm 1986." },
      { id:4,  name:"The Wire",            year:2002, rating:9.3, genre:["Crime","Drama","Thriller"],      desc:"Cuộc chiến giữa cảnh sát và tội phạm ở Baltimore." },
      { id:5,  name:"Band of Brothers",    year:2001, rating:9.4, genre:["Action","Drama","History"],      desc:"Hành trình của lính dù Mỹ trong Thế chiến II." },
      { id:6,  name:"The Sopranos",        year:1999, rating:9.2, genre:["Crime","Drama"],                 desc:"Trùm mafia New Jersey cân bằng gia đình và tội phạm." },
      { id:7,  name:"Sherlock",            year:2010, rating:9.1, genre:["Crime","Drama","Mystery"],       desc:"Thám tử thiên tài giải các vụ án tại London hiện đại." },
      { id:8,  name:"True Detective S1",   year:2014, rating:9.0, genre:["Crime","Drama","Mystery"],       desc:"Hai thám tử truy lùng kẻ giết người theo nghi lễ." },
      { id:9,  name:"Succession",          year:2018, rating:8.8, genre:["Drama"],                         desc:"Cuộc tranh giành quyền lực trong tập đoàn truyền thông." },
      { id:10, name:"Severance",           year:2022, rating:8.7, genre:["Drama","Mystery","Sci-Fi"],      desc:"Nhân viên tách biệt hoàn toàn ký ức công việc và cá nhân." },
      { id:11, name:"The Last of Us",      year:2023, rating:8.7, genre:["Action","Drama","Sci-Fi"],       desc:"Hành trình sinh tồn sau đại dịch nấm zombie." },
      { id:12, name:"Peaky Blinders",      year:2013, rating:8.8, genre:["Crime","Drama"],                 desc:"Băng đảng gia tộc Shelby thống trị Birmingham thập niên 1920." },
      { id:13, name:"The Bear",            year:2022, rating:8.6, genre:["Comedy","Drama"],                desc:"Đầu bếp tài năng tiếp quản nhà hàng bánh mì của anh trai." },
      { id:14, name:"House of the Dragon", year:2022, rating:8.4, genre:["Action","Drama","Fantasy"],      desc:"Nội chiến trong gia tộc Targaryen 200 năm trước GoT." },
      { id:15, name:"Ozark",               year:2017, rating:8.4, genre:["Crime","Drama","Thriller"],      desc:"Kế toán rửa tiền cho cartel ở hồ Ozark." },
      { id:16, name:"Andor",               year:2022, rating:8.4, genre:["Action","Drama","Sci-Fi"],       desc:"Câu chuyện khởi đầu của điệp viên Cassian Andor." },
      { id:17, name:"Better Call Saul",    year:2015, rating:8.8, genre:["Crime","Drama"],                 desc:"Hành trình biến đổi của luật sư Jimmy McGill." },
      { id:18, name:"Mindhunter",          year:2017, rating:8.6, genre:["Crime","Drama","Thriller"],      desc:"FBI nghiên cứu tâm lý tội phạm sát nhân hàng loạt." },
    ];

    const MIN_RATING = 8.0;
    let activeGenre = "All";
    const allGenres = ["All", ...new Set(shows.flatMap(s => s.genre))].sort();

    function scoreClass(r) { return r >= 9.0 ? "score-high" : "score-mid"; }

    function getFiltered() {
      const q = document.getElementById("search").value.toLowerCase();
      const sort = document.getElementById("sort").value;
      let data = shows.filter(s => s.rating > MIN_RATING);
      if (activeGenre !== "All") data = data.filter(s => s.genre.includes(activeGenre));
      if (q) data = data.filter(s => s.name.toLowerCase().includes(q));
      if (sort === "rating") data.sort((a, b) => b.rating - a.rating);
      else if (sort === "year") data.sort((a, b) => b.year - a.year);
      else data.sort((a, b) => a.name.localeCompare(b.name));
      return data;
    }

    function render() {
      const data = getFiltered();
      const grid = document.getElementById("grid");
      const stats = document.getElementById("stats");

      const avg = data.length ? (data.reduce((s, x) => s + x.rating, 0) / data.length).toFixed(1) : "—";
      const top = data.length ? data.reduce((a, b) => a.rating > b.rating ? a : b).name : "—";

      stats.innerHTML = `
        <div class="stat-card"><div class="label">Số lượng show</div><div class="value">${data.length}</div></div>
        <div class="stat-card"><div class="label">Rating trung bình</div><div class="value">${avg}</div></div>
        <div class="stat-card"><div class="label">Cao nhất</div><div class="value" style="font-size:15px;padding-top:4px">${top}</div></div>
      `;

      if (!data.length) {
        grid.innerHTML = '<div class="empty">Không tìm thấy show nào</div>';
        return;
      }

      grid.innerHTML = data.map(s => `
        <div class="card">
          <div class="card-top">
            <div class="card-title">${s.name}</div>
            <div class="badge-score ${scoreClass(s.rating)}">★ ${s.rating}</div>
          </div>
          <div class="card-meta"><span>📅 ${s.year}</span></div>
          <div class="card-genre">${s.genre.map(g => `<span class="genre-tag">${g}</span>`).join("")}</div>
          <div class="card-desc">${s.desc}</div>
        </div>
      `).join("");
    }

    function buildGenres() {
      document.getElementById("genres").innerHTML = allGenres.map(g =>
        `<button class="chip ${g === activeGenre ? 'active' : ''}" onclick="setGenre('${g}')">${g}</button>`
      ).join("");
    }

    function setGenre(g) {
      activeGenre = g;
      buildGenres();
      render();
    }

    buildGenres();
    render();
  </script>
</body>
</html>