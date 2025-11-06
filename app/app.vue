<template>
  <UApp>
    <UHeader title="Calandy">
      <template #left>
        <UIcon name="material-symbols-light:event" class="size-6 bg-primary" />
        Calandy
      </template>
    </UHeader>

    <UMain>
      <NuxtLayout>
        <NuxtPage />
      </NuxtLayout>
    </UMain>
  </UApp>
</template>
