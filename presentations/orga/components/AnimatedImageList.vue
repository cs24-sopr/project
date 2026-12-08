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
    <div class="grid">
      <div
        v-for="img in items"
        :key="`sizer-${img.src}`"
        class="col-start-1 row-start-1 invisible pointer-events-none"
        aria-hidden="true"
      >
        <img :src="img.src" alt="" class="mx-auto max-w-full h-auto object-contain" />
        <div class="text-sm mt-2 min-h-[1.25rem]">{{ img.caption || '\u00A0' }}</div>
      </div>

      <div class="col-start-1 row-start-1 self-center">
        <v-switch>
          <template v-for="(img, i) in items" :key="img.src" #[i]>
            <div>
              <img :src="img.src" :alt="img.alt" class="mx-auto max-w-full h-auto object-contain" />
              <div class="text-sm opacity-80 mt-2 min-h-[1.25rem]">{{ img.caption || '\u00A0' }}</div>
            </div>
          </template>
        </v-switch>
      </div>
    </div>
    <p v-if="description" class="text-sm opacity-80 mt-2 mb-0">{{ description }}</p>
  </div>
</template>
