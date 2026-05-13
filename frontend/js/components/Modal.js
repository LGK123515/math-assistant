// 通用模态框组件

const ModalDialog = {
    name: 'ModalDialog',
    template: `
        <div v-if="AppStore.modal.visible" class="fixed inset-0 z-50 flex items-center justify-center p-4"
             style="background: rgba(0,0,0,0.5);" @click.self="AppStore.hideModal()">
            <div class="card max-w-md w-full fade-in" style="max-height: 80vh; overflow-y: auto;">
                <div class="flex justify-between items-center mb-4">
                    <h3 class="text-lg font-semibold">{{ AppStore.modal.title }}</h3>
                    <button class="text-2xl leading-none opacity-50 hover:opacity-100"
                            @click="AppStore.hideModal()">&times;</button>
                </div>
                <div class="mb-4 text-sm" v-html="AppStore.modal.content"></div>
                <div class="flex justify-end gap-3">
                    <button class="btn btn-outline btn-sm" @click="AppStore.hideModal()">取消</button>
                    <button class="btn btn-primary btn-sm" @click="AppStore.confirmModal()">确认</button>
                </div>
            </div>
        </div>
    `
};
