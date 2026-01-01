<script setup lang="ts">
import { useRoute } from 'vue-router';
import ChatView from '@/views/ChatView.vue';


const route = useRoute();

route.meta.title = 'Home'

</script>

<template>

  <div>
    <ChatView></ChatView>
  </div>

</template>

<style>
@media (min-width: 1024px) {
  .about {
    min-height: 100vh;
    display: flex;
    align-items: center;
  }
}
</style>
