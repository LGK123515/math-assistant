// 高等数学辅助学习平台 - Vue Router 路由配置
// 使用 hash 模式，兼容静态文件部署

const routes = [
    { path: '/', name: 'home', component: HomePage },
    { path: '/limit', name: 'limit', component: LimitPage },
    { path: '/derivative', name: 'derivative', component: DerivativePage },
    { path: '/integral', name: 'integral', component: IntegralPage },
    { path: '/series', name: 'series', component: SeriesPage },
    { path: '/ode', name: 'ode', component: ODEPage },
    { path: '/plot', name: 'plot', component: PlotPage },
    { path: '/formulas', name: 'formulas', component: FormulaPage },
    { path: '/notebook', name: 'notebook', component: NotebookPage },
    { path: '/settings', name: 'settings', component: SettingsPage },
    // 兜底路由：所有不匹配的路径重定向到首页
    { path: '/:pathMatch(.*)*', redirect: '/' },
];

const router = VueRouter.createRouter({
    history: VueRouter.createWebHashHistory(),
    routes,
    scrollBehavior() {
        // 路由切换后滚动到顶部
        return { top: 0, behavior: 'smooth' };
    }
});

// 全局路由守卫：页面标题更新
router.afterEach((to) => {
    const titles = {
        home: '首页',
        limit: '极限计算',
        derivative: '导数与微分',
        integral: '积分运算',
        series: '无穷级数',
        ode: '微分方程',
        plot: '函数绘图',
        formulas: '公式手册',
        notebook: '错题本',
        settings: '设置',
    };
    const pageTitle = titles[to.name] || '高等数学辅助平台';
    document.title = `${pageTitle} - 高等数学辅助学习平台`;
});
