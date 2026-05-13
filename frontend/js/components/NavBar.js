// 顶部导航栏组件 - 修复下拉菜单hover消失问题

const NavBar = {
    name: 'NavBar',
    template: `
        <nav class="sticky top-0 z-40 shadow-md" style="background: var(--accent-primary);">
            <div class="max-w-7xl mx-auto px-4">
                <div class="flex items-center justify-between h-14">
                    <!-- Logo -->
                    <router-link to="/" class="flex items-center gap-2 text-white font-bold text-lg no-underline">
                        <span class="text-xl">𝛩</span>
                        <span class="hidden sm:inline">高等数学辅助平台</span>
                    </router-link>

                    <!-- 桌面端导航 -->
                    <div class="hidden md:flex items-center gap-1">
                        <router-link to="/" class="nav-link px-3 py-2 text-white/80 text-sm rounded hover:bg-white/10 hover:text-white transition-colors">
                            首页
                        </router-link>
                        <div class="relative"
                             @mouseenter="dropdownOpen = true"
                             @mouseleave="scheduleDropdownClose">
                            <button class="nav-link px-3 py-2 text-white/80 text-sm rounded hover:bg-white/10 hover:text-white transition-colors flex items-center gap-1"
                                    @click="dropdownOpen = !dropdownOpen">
                                高数计算 <span class="text-xs" :class="dropdownOpen ? 'rotate-180' : ''" style="display:inline-block;transition:transform 0.2s">▼</span>
                            </button>
                            <div v-show="dropdownOpen"
                                 @mouseenter="cancelDropdownClose"
                                 @mouseleave="scheduleDropdownClose"
                                 class="absolute top-full left-0 pt-0 w-40 rounded-lg shadow-lg py-1"
                                 style="background: var(--card-bg); border: 1px solid var(--border-color);">
                                <router-link to="/limit" class="block px-4 py-2 text-sm hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors"
                                             style="color: var(--text-primary);" @click="dropdownOpen = false">极限计算</router-link>
                                <router-link to="/derivative" class="block px-4 py-2 text-sm hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors"
                                             style="color: var(--text-primary);" @click="dropdownOpen = false">导数与微分</router-link>
                                <router-link to="/integral" class="block px-4 py-2 text-sm hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors"
                                             style="color: var(--text-primary);" @click="dropdownOpen = false">积分运算</router-link>
                                <router-link to="/series" class="block px-4 py-2 text-sm hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors"
                                             style="color: var(--text-primary);" @click="dropdownOpen = false">无穷级数</router-link>
                                <router-link to="/ode" class="block px-4 py-2 text-sm hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors"
                                             style="color: var(--text-primary);" @click="dropdownOpen = false">微分方程</router-link>
                                <router-link to="/plot" class="block px-4 py-2 text-sm hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors"
                                             style="color: var(--text-primary);" @click="dropdownOpen = false">函数绘图</router-link>
                            </div>
                        </div>
                        <router-link to="/formulas" class="nav-link px-3 py-2 text-white/80 text-sm rounded hover:bg-white/10 hover:text-white transition-colors">
                            公式手册
                        </router-link>
                        <router-link to="/notebook" class="nav-link px-3 py-2 text-white/80 text-sm rounded hover:bg-white/10 hover:text-white transition-colors">
                            错题本
                        </router-link>
                        <router-link to="/settings" class="nav-link px-3 py-2 text-white/80 text-sm rounded hover:bg-white/10 hover:text-white transition-colors">
                            设置
                        </router-link>
                    </div>

                    <!-- 移动端菜单按钮 -->
                    <button class="md:hidden text-white text-2xl" @click="mobileOpen = !mobileOpen">
                        ☰
                    </button>
                </div>

                <!-- 移动端下拉菜单 -->
                <div v-show="mobileOpen" class="md:hidden pb-3 fade-in">
                    <router-link to="/" class="block px-4 py-2 text-white/80 text-sm rounded hover:bg-white/10"
                                 @click="mobileOpen = false">首页</router-link>
                    <router-link to="/limit" class="block px-4 py-2 text-white/80 text-sm rounded hover:bg-white/10"
                                 @click="mobileOpen = false">极限计算</router-link>
                    <router-link to="/derivative" class="block px-4 py-2 text-white/80 text-sm rounded hover:bg-white/10"
                                 @click="mobileOpen = false">导数与微分</router-link>
                    <router-link to="/integral" class="block px-4 py-2 text-white/80 text-sm rounded hover:bg-white/10"
                                 @click="mobileOpen = false">积分运算</router-link>
                    <router-link to="/series" class="block px-4 py-2 text-white/80 text-sm rounded hover:bg-white/10"
                                 @click="mobileOpen = false">无穷级数</router-link>
                    <router-link to="/ode" class="block px-4 py-2 text-white/80 text-sm rounded hover:bg-white/10"
                                 @click="mobileOpen = false">微分方程</router-link>
                    <router-link to="/plot" class="block px-4 py-2 text-white/80 text-sm rounded hover:bg-white/10"
                                 @click="mobileOpen = false">函数绘图</router-link>
                    <router-link to="/formulas" class="block px-4 py-2 text-white/80 text-sm rounded hover:bg-white/10"
                                 @click="mobileOpen = false">公式手册</router-link>
                    <router-link to="/notebook" class="block px-4 py-2 text-white/80 text-sm rounded hover:bg-white/10"
                                 @click="mobileOpen = false">错题本</router-link>
                    <router-link to="/settings" class="block px-4 py-2 text-white/80 text-sm rounded hover:bg-white/10"
                                 @click="mobileOpen = false">设置</router-link>
                </div>
            </div>
        </nav>
    `,
    data() {
        return {
            mobileOpen: false,
            dropdownOpen: false,
            _closeTimer: null,
        };
    },
    methods: {
        scheduleDropdownClose() {
            this._closeTimer = setTimeout(() => {
                this.dropdownOpen = false;
            }, 150);  // 150ms延迟，防止快速划过时关闭
        },
        cancelDropdownClose() {
            if (this._closeTimer) {
                clearTimeout(this._closeTimer);
                this._closeTimer = null;
            }
        }
    }
};
