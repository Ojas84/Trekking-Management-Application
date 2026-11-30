<script setup>

import { ref, computed, onMounted } from "vue"
import { useRoute } from "vue-router"
import api from "../../services/api"
import StaffNavbar from "../../components/staffnavbar.vue"

const route = useRoute()

const participants = ref([])
const search = ref("")

// Load participants of selected trek
async function loadParticipants() {
    console.log("Route ID:", route.params.id)
    
    try {
        const response = await api.get(
            `/staff/participants/${route.params.id}`
        )
        participants.value = response.data
    }

    catch (error) {
        console.log(error)
    }
}
// Search participants
const filteredParticipants = computed(() => {
    return participants.value.filter(participant =>
        participant.name.toLowerCase().includes(search.value.toLowerCase()) ||
        participant.email.toLowerCase().includes(search.value.toLowerCase()) ||
        participant.booking_status.toLowerCase().includes(search.value.toLowerCase())
    )
})

// Load data when page opens
onMounted(() => {

    loadParticipants()
})

</script>

<template>
    <StaffNavbar />

    <div class="container py-5" style="margin-top: 60px;">
        <h1 class="text-center text-white mb-5">
            Trek Participants
        </h1>
        <!-- Search -->

        <div class="mb-4">

            <input
                type="text"
                class="form-control"
                placeholder="Search Participant..."
                v-model="search"
            >
        </div>

        <!-- Participants Table -->

        <div class="card bg-dark text-white border-secondary shadow-lg">
            <div class="card-body">
                <table class="table table-dark table-hover align-middle">
                    <thead>
                        <tr>
                            <th>Name</th>
                            <th>Email</th>
                            <th>Booking Date</th>
                            <th>Status</th>
                        </tr>
                    </thead>

                    <tbody>

                        <tr
                            v-for="participant in filteredParticipants"
                            :key="participant.email"
                        >
                            <td>
                                {{ participant.name }}
                            </td>
                            <td>
                                {{ participant.email }}
                            </td>
                            <td>
                                {{ participant.booking_date }}
                            </td>

                            <td>
                                <span
                                    class="badge"
                                    :class="{
                                        'bg-success': participant.booking_status === 'Booked',
                                        'bg-danger': participant.booking_status === 'Cancelled',
                                        'bg-primary': participant.booking_status === 'Completed'
                                    }"
                                >

                                    {{ participant.booking_status }}
                                </span>
                            </td>
                        </tr>

                        <tr
                            v-if="filteredParticipants.length === 0"
                        >
                            <td
                                colspan="4"
                                class="text-center text-secondary"
                            >
                                No participants found.
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>
</template>