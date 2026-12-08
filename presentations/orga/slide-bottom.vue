<template>
  <footer
    v-if="$page !== 1"
    class="pointer-events-none absolute bottom-4 right-5 z-20 px-2.5 py-0.5 text-xs font-mono bg-[#ffffff] text-[#1e2420] border-2 border-[#2b302c] shadow-[2px_2px_0_#2b302c]"
  >
    {{ $page }} / {{ $nav.total }}
  </footer>
</template>
