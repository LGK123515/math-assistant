// 首页 - 功能入口卡片 + 快速引导

const HomePage = {
    name: 'HomePage',
    template: `
        <div class="home-page fade-in">
            <!-- Hero区域 -->
            <div class="text-center py-8 md:py-12">
                <h1 class="text-3xl md:text-4xl font-bold mb-3" style="color: var(--accent-primary);">
                    𝛩 高等数学辅助学习平台
                </h1>
                <p class="text-lg max-w-2xl mx-auto" style="color: var(--text-secondary);">
                    大学高等数学 / 数学分析全功能辅助工具
                    &mdash; 分步解题、函数可视化、公式手册、错题管理
                </p>
            </div>

            <!-- 快速使用引导 -->
            <div class="card mb-8 p-4" style="background: var(--bg-tertiary);">
                <p class="text-sm" style="color: var(--text-secondary);">
                    <strong>💡 快速开始：</strong>
                    选择下方功能模块 → 输入数学表达式 → 点击计算 → 查看分步推导过程。
                    支持 LaTeX 语法输入，实时预览渲染。所有计算记录自动保存到错题本。
                </p>
            </div>

            <!-- 功能入口卡片网格 -->
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                <router-link v-for="feature in features" :key="feature.id"
                     :to="feature.path"
                     class="card no-underline group cursor-pointer hover:scale-[1.02] transition-transform">
                    <div class="flex items-start gap-4">
                        <span class="text-3xl flex-shrink-0 w-12 h-12 rounded-xl flex items-center justify-center"
                              style="background: var(--bg-tertiary);">
                            {{ feature.icon }}
                        </span>
                        <div>
                            <h3 class="font-semibold text-lg mb-1 group-hover:underline"
                                style="color: var(--accent-primary);">{{ feature.title }}</h3>
                            <p class="text-sm" style="color: var(--text-secondary);">{{ feature.desc }}</p>
                        </div>
                    </div>
                </router-link>
            </div>
        </div>
    `,
    data() {
        return {
            features: [
                { id: 'limit', icon: '∞', title: '极限计算', path: '/limit',
                  desc: '数列极限、函数极限、单侧极限、无穷极限、多元极限，含存在性判断与完整推导' },
                { id: 'derivative', icon: 'Δ', title: '导数与微分', path: '/derivative',
                  desc: '一阶/高阶导数、隐函数/参数方程求导、偏导数、全微分、方向导数、梯度、切线法线' },
                { id: 'integral', icon: '∫', title: '积分运算', path: '/integral',
                  desc: '不定/定/反常积分、二重/三重积分、曲线/曲面积分、面积/体积/弧长计算' },
                { id: 'series', icon: '∑', title: '无穷级数', path: '/series',
                  desc: '敛散性判断、幂级数收敛域与和函数、泰勒/麦克劳林/傅里叶级数展开' },
                { id: 'ode', icon: '∂', title: '微分方程', path: '/ode',
                  desc: '一阶可分离/齐次/线性方程、高阶常系数齐次/非齐次方程，通解特解推导' },
                { id: 'plot', icon: '📈', title: '函数绘图', path: '/plot',
                  desc: '显函数/隐函数/参数方程/极坐标绘图、多函数对比、关键点标注、图像保存' },
            ]
        };
    }
};
