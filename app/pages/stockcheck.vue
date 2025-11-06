<template>
 

    <UPageCard class="w-max mx-auto my-4">
        <UForm>
            <UFormField label="Stock Number">
                <UFieldGroup>
                    <USelect v-model="values.model" :items="models"/>
                    <UInput class="w-17" placeholder="260000" v-model="values.number" />
                    <USelect v-model="values.type" :items="types" />
                    <UButton variant="subtle" color="neutral" @click="addItem">Find</UButton>
                </UFieldGroup>
            </UFormField>
        </UForm>
    </UPageCard>

    <USeparator />
            

    <UPageCard class="w-max mx-auto mt-4">
        <UTable :data="data" :columns="table_cols" />
    </UPageCard>
            

</template>

<script setup lang="ts">
import type { TableColumn } from '@nuxt/ui'
import { h, resolveComponent } from 'vue'

type table_object = {
    status: "available" | "taken" | "active",
    stock_num: string,
    location: string
}

const UBadge = resolveComponent('UBadge')
const UButton = resolveComponent('UButton')
const UFieldGroup = resolveComponent('UFieldGroup')

const database = [
    {
        status: "available",
        stock_num: "HY260425",
        location: "Keyvault #1"
    },
    {
        status: "available",
        stock_num: "GM252413",
        location: "Keyvault #1"
    },
    {
        status: "taken",
        stock_num: "HY17763T",
        location: "Adam"
    },
    {
        status: "available",
        stock_num: "HY17764T",
        location: "Adam"
    },

]

const data = ref<table_object[]>([
    {
        status: "available",
        stock_num: "HY260425",
        location: "Keyvault #1"
    },
    {
        status: "available",
        stock_num: "GM252413",
        location: "Keyvault #1"
    },
    {
        status: "taken",
        stock_num: "HY17763T",
        location: "Adam"
    },
    {
        status: "available",
        stock_num: "HY17764T",
        location: "Keyvault #1"
    }

])

const table_cols:TableColumn<table_object>[] = [
    {
        accessorKey: "status",
        header: "status",
        cell: ({ row }) => {
            const color = {
                available: 'success' as const,
                taken: 'error' as const,
                active: 'warning' as const
            }[row.getValue('status') as string]


            return h(UBadge, {class: 'capitalize', variant: 'subtle', color}, () => 
                row.getValue('status')
            )
        }
    },
    {
        accessorKey: 'stock_num',
        header: "Stock #"
    },
    {
        accessorKey: "location",
        header: "location"
    },
    {
        header: "Actions",
        cell: ({ row }) => {
            const is_taken = row.getValue('status') === 'taken'
            const orig = row.original as table_object

            return h(UFieldGroup, {}, () => [
                h(UButton, {label: 'Activate', variant: 'subtle', disabled:is_taken, onClick: () => {
                    if (is_taken) {
                        console.log(row.getValue('status'))
                        return
                    }
                    orig.status = 'active'
                    orig.location = 'Paul'
                }}),
                h(UButton, {label: 'Store', variant: 'subtle', color: 'warning', onClick: () => {
                    orig.status = 'available'
                    orig.location = 'Keyvault #1'
                }}),
                h(UButton, {label: 'Clear', variant: 'subtle', color: 'error', onClick: () => {
                    const index = data.value.indexOf(orig)
                    if (index !== -1) data.value.splice(index, 1)
                }}),

            ])
        }
    }

]


const models = ref(["HY", "GM"])
const types = ref([' ', "T", "S", "W", 'C'])

const values = ref({
    model: 'HY',
    number: null,
    type: ' '
})



function addItem() {
    data.value.push({
        status: "available",
        stock_num: `${values.value.model}${values.value.number}${values.value.type}`,
        location: "Keyvault #1"
    })
}

</script>