<script setup lang="ts">
import { computed } from 'vue'

type ImageItem = string | { src: string; caption?: string; alt?: string }

const props = withDefaults(defineProps<{
  images: ImageItem[]
  description?: string
}>(), {
  description: '',
})

const items = computed(() =>
  props.images.map((img, i) => {
    if (typeof img === 'string') {
      return { src: img, caption: '', alt: `Bild ${i + 1}` }
    }
    return {
      src: img.src,
      caption: img.caption ?? '',
      alt: img.alt ?? img.caption ?? `Bild ${i + 1}`,
    }
  }),
)
</script>

<template>
  <div class="mc-card mc-card-gold text-center">
    <v-switch>
      <template v-for="(img, i) in items" :key="img.src" #[i]>
        <div>
          <img :src="img.src" :alt="img.alt" class="mx-auto object-contain" />
          <div v-if="img.caption" class="text-sm opacity-80 mt-2">{{ img.caption }}</div>
        </div>
      </template>
    </v-switch>
    <p v-if="description" class="text-sm opacity-80 mt-2 mb-0">{{ description }}</p>
  </div>
</template>
