// 高等数学辅助学习平台 - API 请求封装
// 统一的 fetch 封装，错误处理，超时控制

const API_BASE = '/api';

const Api = {
    // 通用请求方法
    async request(method, path, body = null, timeout = 30000) {
        const controller = new AbortController();
        const timer = setTimeout(() => controller.abort(), timeout);

        const options = {
            method,
            headers: { 'Content-Type': 'application/json' },
            signal: controller.signal,
        };
        if (body && method !== 'GET') {
            options.body = JSON.stringify(body);
        }

        try {
            const response = await fetch(API_BASE + path, options);
            clearTimeout(timer);
            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || data.error || `HTTP ${response.status}`);
            }
            if (!data.success) {
                throw new Error(data.error || '未知错误');
            }
            return data.data;
        } catch (err) {
            clearTimeout(timer);
            if (err.name === 'AbortError') {
                throw new Error('请求超时，请稍后重试');
            }
            throw err;
        }
    },

    // GET 请求
    get(path, params = {}) {
        // 过滤掉 null/undefined/空字符串的参数，避免传 "null" 给后端
        const clean = {};
        for (const [k, v] of Object.entries(params)) {
            if (v !== null && v !== undefined && v !== '') clean[k] = v;
        }
        const query = new URLSearchParams(clean).toString();
        const fullPath = query ? path + '?' + query : path;
        return this.request('GET', fullPath);
    },

    // POST 请求
    post(path, body) {
        return this.request('POST', path, body);
    },

    // PUT 请求
    put(path, body) {
        return this.request('PUT', path, body);
    },

    // DELETE 请求
    delete(path) {
        return this.request('DELETE', path);
    },

    // ===== 极限计算 =====
    postLimit(expression, variable = 'x', point = '0', direction = '+') {
        return this.post('/limit', { expression, variable, point, direction });
    },
    postMultivariableLimit(expression, variables, point) {
        return this.post('/multivariable-limit', { expression, variables, point });
    },

    // ===== 导数与微分 =====
    postDerivative(expression, variable = 'x', order = 1) {
        return this.post('/derivative', { expression, variable, order });
    },
    postImplicitDerivative(equation, dependent_var = 'y', independent_var = 'x') {
        return this.post('/derivative/implicit', { equation, dependent_var, independent_var });
    },
    postParametricDerivative(x_expr, y_expr, parameter = 't') {
        return this.post('/derivative/parametric', { x_expr, y_expr, parameter });
    },
    postPartialDerivative(expression, variables) {
        return this.post('/derivative/partial', { expression, variables });
    },
    postDirectionalDerivative(expression, point, direction_vector) {
        return this.post('/derivative/directional', { expression, point, direction_vector });
    },
    postTangentNormal(expression, variable = 'x', x0 = 0) {
        return this.post('/tangent-normal', { expression, variable, x0 });
    },

    // ===== 积分运算 =====
    postIndefiniteIntegral(expression, variable = 'x') {
        return this.post('/integral/indefinite', { expression, variable });
    },
    postDefiniteIntegral(expression, variable = 'x', lower = '0', upper = '1') {
        return this.post('/integral/definite', { expression, variable, lower, upper });
    },
    postImproperIntegral(expression, variable = 'x', lower = '-oo', upper = 'oo') {
        return this.post('/integral/improper', { expression, variable, lower, upper });
    },
    postDoubleIntegral(expression, v1, v1l, v1u, v2, v2l, v2u) {
        return this.post('/integral/double', {
            expression, var1: v1, var1_lower: v1l, var1_upper: v1u,
            var2: v2, var2_lower: v2l, var2_upper: v2u
        });
    },
    postTripleIntegral(expression, v1, v1l, v1u, v2, v2l, v2u, v3, v3l, v3u) {
        return this.post('/integral/triple', {
            expression, var1: v1, var1_lower: v1l, var1_upper: v1u,
            var2: v2, var2_lower: v2l, var2_upper: v2u,
            var3: v3, var3_lower: v3l, var3_upper: v3u
        });
    },
    postIntegralApplication(expression, type, variable = 'x', lower = '0', upper = '1') {
        return this.post('/integral/application', { expression, type, variable, lower, upper });
    },

    // ===== 无穷级数 =====
    postConvergenceTest(general_term, index_var = 'n', test = 'auto') {
        return this.post('/series/convergence', { general_term, index_var, test });
    },
    postPowerSeries(expression, variable = 'x', center = '0') {
        return this.post('/series/power', { expression, variable, center });
    },
    postSeriesExpand(expression, variable = 'x', point = '0', order = 6, expand_type = 'taylor') {
        return this.post('/series/expand', { expression, variable, point, order, expand_type });
    },

    // ===== 微分方程 =====
    postFirstOrderODE(equation, indep_var = 'x', dep_var = 'y', ode_type = 'auto') {
        return this.post('/ode/first-order', { equation, indep_var, dep_var, ode_type });
    },
    postHigherOrderODE(equation, indep_var = 'x', dep_var = 'y') {
        return this.post('/ode/higher-order', { equation, indep_var, dep_var });
    },

    // ===== 函数绘图 =====
    postPlotData(expressions, x_range, y_range, plot_type = 'explicit', param_range = null, show_grid = true) {
        const body = { expressions, x_range, y_range, plot_type, show_grid };
        if (param_range) body.param_range = param_range;
        return this.post('/plot/data', body);
    },

    // ===== 公式手册 =====
    getFormulas(category, search, page = 1, size = 20) {
        return this.get('/formulas', { category, search, page, size });
    },
    getFormulaFavorites() {
        return this.get('/formulas/favorites');
    },
    addFormulaFavorite(formula_id) {
        return this.post('/formulas/favorites', { formula_id });
    },
    removeFormulaFavorite(formula_id) {
        return this.delete(`/formulas/favorites/${encodeURIComponent(formula_id)}`);
    },

    // ===== 计算历史 =====
    getHistory(category = null, page = 1, size = 50) {
        const params = { page, size };
        if (category) params.category = category;
        return this.get('/history', params);
    },
    saveHistory(record) {
        return this.post('/history', record);
    },
    deleteHistory(id) {
        return this.delete(`/history/${id}`);
    },
    clearHistory() {
        return this.delete('/history');
    },

    // ===== 错题本 =====
    getNotebook(category = null, page = 1, size = 50) {
        const params = { page, size };
        if (category) params.category = category;
        return this.get('/notebook', params);
    },
    addNotebook(entry) {
        return this.post('/notebook', entry);
    },
    updateNotebook(id, entry) {
        return this.put(`/notebook/${id}`, entry);
    },
    deleteNotebook(id) {
        return this.delete(`/notebook/${id}`);
    },

    // ===== 设置 =====
    getSettings() {
        return this.get('/settings');
    },
    updateSettings(settings) {
        return this.put('/settings', settings);
    },
};

window.Api = Api;
