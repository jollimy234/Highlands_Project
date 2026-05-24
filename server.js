const XLSX = require('xlsx');
const express = require('express');
const sql = require('mssql');
const path = require('path');

const app = express();
app.use(express.json());
app.use(express.urlencoded({ extended: true }));
app.use('/assets', express.static(path.join(__dirname, 'assets')));

const config = {
    server: '127.0.0.1',
    database: 'HighlandsDN',
    user: 'sa',
    password: '123456',
    options: { encrypt: false, trustServerCertificate: true },
    port: 1433
};

const poolPromise = new sql.ConnectionPool(config).connect()
    .then(pool => {
        console.log(' Kết nối SQL Server thành công!');
        return pool;
    })
    .catch(err => console.log(' Lỗi kết nối Database: ', err));


// ⭐ THÊM DÒNG NÀY: Fix lỗi xoay vòng khi vào localhost:3000
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'login.html'));
});

// Các trang cũ của bạn giữ nguyên 100%
app.get('/login', (req, res) => res.sendFile(path.join(__dirname, 'login.html')));
app.get('/dashboard', (req, res) => res.sendFile(path.join(__dirname, 'index.html')));
app.get('/doi-thu', (req, res) => res.sendFile(path.join(__dirname, 'doithu.html')));
app.get('/nhap-lieu', (req, res) => res.sendFile(path.join(__dirname, 'nhaplieu.html')));
app.get('/trong-so', (req, res) => res.sendFile(path.join(__dirname, 'trongso.html')));
app.get('/ban-do', (req, res) => res.sendFile(path.join(__dirname, 'bando.html')));
app.get('/xep-hang', (req, res) => res.sendFile(path.join(__dirname, 'xephang.html')));
app.get('/bieu-do', (req, res) => res.sendFile(path.join(__dirname, 'bieudo.html')));

// --- 2. API QUẢN LÝ ĐỐI THỦ (GIỮ NGUYÊN) ---
app.get('/api/competitors', async (req, res) => {
    try {
        const pool = await poolPromise;
        const result = await pool.request().query('SELECT * FROM DoiThu ORDER BY id DESC');
        res.json(result.recordset);
    } catch (err) { res.status(500).send(err.message); }
});

app.post('/api/competitors', async (req, res) => {
    const { ten_doi_thu, vi_do, kinh_do } = req.body;
    try {
        const pool = await poolPromise;
        await pool.request()
            .input('t', sql.NVarChar, ten_doi_thu).input('la', sql.Float, vi_do).input('lo', sql.Float, kinh_do)
            .query('INSERT INTO DoiThu (ten_doi_thu, vi_do, kinh_do) VALUES (@t, @la, @lo)');
        res.sendStatus(200);
    } catch (err) { res.status(500).send(err.message); }
});

app.put('/api/competitors/:id', async (req, res) => {
    const { ten_doi_thu, vi_do, kinh_do } = req.body;
    try {
        const pool = await poolPromise;
        await pool.request()
            .input('id', sql.Int, req.params.id)
            .input('t', sql.NVarChar, ten_doi_thu).input('la', sql.Float, vi_do).input('lo', sql.Float, kinh_do)
            .query('UPDATE DoiThu SET ten_doi_thu=@t, vi_do=@la, kinh_do=@lo WHERE id=@id');
        res.sendStatus(200);
    } catch (err) { res.status(500).send(err.message); }
});

app.delete('/api/competitors/:id', async (req, res) => {
    try {
        const pool = await poolPromise;
        await pool.request().input('id', sql.Int, req.params.id).query('DELETE FROM DoiThu WHERE id=@id');
        res.sendStatus(200);
    } catch (err) { res.status(500).send(err.message); }
});

// --- 3. API QUẢN LÝ VỊ TRÍ ĐỀ XUẤT (GIỮ NGUYÊN) ---
app.get('/api/locations', async (req, res) => {
    try {
        const pool = await poolPromise;
        const result = await pool.request().query('SELECT * FROM ViTriDeXuat ORDER BY id DESC');
        res.json(result.recordset);
    } catch (err) { res.status(500).send(err.message); }
});

app.post('/api/locations', async (req, res) => {
    const { ten_vi_tri, vi_do, kinh_do, dan_cu, tien_ich } = req.body;
    try {
        const pool = await poolPromise;
        await pool.request()
            .input('t', sql.NVarChar, ten_vi_tri).input('la', sql.Float, vi_do).input('lo', sql.Float, kinh_do)
            .input('dc', sql.Int, dan_cu).input('ti', sql.Int, tien_ich)
            .query('INSERT INTO ViTriDeXuat (ten_vi_tri, vi_do, kinh_do, dan_cu, tien_ich) VALUES (@t, @la, @lo, @dc, @ti)');
        res.sendStatus(200);
    } catch (err) { res.status(500).send(err.message); }
});

app.put('/api/locations/:id', async (req, res) => {
    const { ten_vi_tri, vi_do, kinh_do, dan_cu, tien_ich } = req.body;
    try {
        const pool = await poolPromise;
        await pool.request()
            .input('id', sql.Int, req.params.id)
            .input('t', sql.NVarChar, ten_vi_tri).input('la', sql.Float, vi_do).input('lo', sql.Float, kinh_do)
            .input('dc', sql.Int, dan_cu).input('ti', sql.Int, tien_ich)
            .query('UPDATE ViTriDeXuat SET ten_vi_tri=@t, vi_do=@la, kinh_do=@lo, dan_cu=@dc, tien_ich=@ti WHERE id=@id');
        res.sendStatus(200);
    } catch (err) { res.status(500).send(err.message); }
});

app.delete('/api/locations/:id', async (req, res) => {
    try {
        const pool = await poolPromise;
        await pool.request().input('id', sql.Int, req.params.id).query('DELETE FROM ViTriDeXuat WHERE id=@id');
        res.sendStatus(200);
    } catch (err) { res.status(500).send(err.message); }
});

// --- 4. TRỌNG SỐ & EXCEL (GIỮ NGUYÊN) ---
app.get('/api/export-excel-final', async (req, res) => {
    try {
        const pool = await poolPromise;
        const result = await pool.request().query('SELECT ten_vi_tri, vi_do, kinh_do, dan_cu, tien_ich FROM ViTriDeXuat');
        const worksheet = XLSX.utils.json_to_sheet(result.recordset);
        const workbook = XLSX.utils.book_new();
        XLSX.utils.book_append_sheet(workbook, worksheet, "ViTriDeXuat");
        const buf = XLSX.write(workbook, { type: 'buffer', bookType: 'xlsx' });
        res.setHeader('Content-Disposition', 'attachment; filename=Bao-Cao-Highlands.xlsx');
        res.setHeader('Content-Type', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet');
        res.send(buf);
    } catch (err) { res.status(500).send(err.message); }
});

app.get('/api/weights', async (req, res) => {
    try {
        const pool = await poolPromise;
        const result = await pool.request().query('SELECT TOP 1 * FROM TrongSoDanhGia');
        if (result.recordset.length === 0) return res.json({ w_doi_thu: 0.4, w_tien_ich: 0.3, w_dan_cu: 0.3 });
        res.json(result.recordset[0]);
    } catch (err) { res.status(500).send(err.message); }
});

app.post('/api/weights', async (req, res) => {
    const { w_doi_thu, w_tien_ich, w_dan_cu } = req.body;
    try {
        const pool = await poolPromise;
        const check = await pool.request().query('SELECT COUNT(*) as count FROM TrongSoDanhGia');
        const request = pool.request();
        request.input('dt', sql.Float, w_doi_thu).input('ti', sql.Float, w_tien_ich).input('dc', sql.Float, w_dan_cu);
        if (check.recordset[0].count > 0) {
            await request.query('UPDATE TrongSoDanhGia SET w_doi_thu=@dt, w_tien_ich=@ti, w_dan_cu=@dc');
        } else {
            await request.query('INSERT INTO TrongSoDanhGia (w_doi_thu, w_tien_ich, w_dan_cu) VALUES (@dt, @ti, @dc)');
        }
        res.sendStatus(200);
    } catch (err) { res.status(500).send(err.message); }
});

const PORT = 3000;
app.listen(PORT, () => console.log(`🚀 Hệ thống đang chạy tại: http://localhost:${PORT}`));