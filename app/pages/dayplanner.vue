<template>

    <div class="my-4 h-full flex justify-center content-center items-center">
        <UCard variant="subtle" class="max-w-4xl w-full">
            <div v-for="h in 23" :key=h class="h-14 w-full flex gap-1" @dblclick="handleEventCreate(h-1)">
                <span class="text-sm text-slate-200/50">{{ String(h-1).padStart(2, '0') }}:00</span>
                <span class="border-t border-l border-r border-slate-100/50 h-16 w-full"></span>
            </div>
            <div class="h-14 w-full flex gap-1" @dblclick="handleEventCreate(23)">
                <span class="text-sm text-slate-200/50">23:00</span>
                <span class="border border-slate-100/50 h-16 w-full"></span>
            </div>
        </UCard>
    </div>
    
    <UModal
    v-model:open="open"
    title="Create Event"
    description="Fill out the information below to create an event"
    >
        <template #body>
            <UForm class="flex flex-col">
                <UFormField label="Start Time">
                    <UInput :placeholder="String(hour).padStart(2, '0') + ':00'" class="w-14" />
                </UFormField>
                <UFormField label="End Time">
                    <UInput :placeholder="String(hour + 1).padStart(2, '0') + ':00'" class="w-14" />
                </UFormField>

                <UFormField label="Event name">
                    <UInput/>
                </UFormField>

                <UFormField label="Event description">
                    <UTextarea class="flex"/>
                </UFormField>

            </UForm>
        </template>
    </UModal>

</template>

<script setup>

const open = ref(false)
const hour = ref(0)

function handleEventCreate(time) {
    hour.value = time
    open.value = true
}

</script>