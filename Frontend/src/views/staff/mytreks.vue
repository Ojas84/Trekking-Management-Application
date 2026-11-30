<script setup>
import { ref, computed, onMounted } from "vue"
import { RouterLink } from "vue-router"
import { Modal } from "bootstrap"
import api from "../../services/api"
import StaffNavbar from "../../components/staffnavbar.vue"

const treks = ref([])
const search = ref("")

const isEditing = ref(false)
const selectedTrekId = ref(null)

const availableSlots = ref("")
const status = ref("Open")

// Load assigned treks
async function loadTreks() {
    try {
        const response = await api.get("/staff/treks")
        treks.value = response.data
    } catch (error) {
        console.log(error)
    }
}

// Search treks
const filteredTreks = computed(() => {
    return treks.value.filter(trek =>
        trek.name.toLowerCase().includes(search.value.toLowerCase()) ||
        trek.location.toLowerCase().includes(search.value.toLowerCase()) ||
        trek.status.toLowerCase().includes(search.value.toLowerCase())
    )
})

// Open edit modal
function editTrek(trek) {
    isEditing.value = true
    selectedTrekId.value = trek.id
    availableSlots.value = trek.available_slots
    status.value = trek.status

    const modal = new Modal(document.getElementById("trekModal"))
    modal.show()
}

// Save trek changes
async function updateTrek() {
    try {
        const response = await api.put(`/staff/treks/${selectedTrekId.value}`, {
            available_slots: availableSlots.value,
            status: status.value
        })

        alert(response.data.message)
        await loadTreks()
        document.querySelector("#trekModal .btn-close").click()

    } catch (error) {
        if (error.response) {
            alert(error.response.data.message)
        } else {
            alert("Unable to connect to server.")
        }
    }
}

// Reset form values
function clearForm() {
    availableSlots.value = ""
    status.value = "Open"
    isEditing.value = false
    selectedTrekId.value = null
}

onMounted(() => {
    loadTreks()
})
</script>

<template>
    <StaffNavbar />

    <div class="container py-5" style="margin-top: 60px;">

        <h1 class="text-center text-white mb-5">

            My Treks

        </h1>

        <!-- Search -->

        <div class="mb-4">

            <input type="text" class="form-control" placeholder="Search Trek..." v-model="search">

        </div>

        <!-- Trek Table -->

        <div class="card bg-dark text-white border-secondary shadow-lg">

            <div class="card-body">

                <table class="table table-dark table-hover align-middle">

                    <thead>

                        <tr>

                            <th>Trek</th>
                            <th>Location</th>
                            <th>Difficulty</th>
                            <th>Total Slots</th>
                            <th>Available Slots</th>
                            <th>Status</th>
                            <th>Actions</th>

                        </tr>

                    </thead>

                    <tbody>

                        <tr v-for="trek in filteredTreks" :key="trek.id">

                            <td>{{ trek.name }}</td>
                            <td>{{ trek.location }}</td>
                            <td>{{ trek.difficulty }}</td>
                            <td>{{ trek.total_slots }}</td>
                            <td>{{ trek.available_slots }}</td>
                            <td>{{ trek.status }}</td>

                            <td>

                                <button class="btn btn-warning btn-sm me-2" @click="editTrek(trek)">
                                    Update
                                </button>

                                <RouterLink :to="`/staff/participants/${trek.id}`" class="btn btn-primary btn-sm">
                                    Participants
                                </RouterLink>

                            </td>

                        </tr>

                        <tr v-if="filteredTreks.length === 0">

                            <td colspan="7" class="text-center text-secondary">

                                No treks assigned.
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>

        <!-- Update Trek Modal -->

        <div class="modal fade" id="trekModal" tabindex="-1">
            <div class="modal-dialog">
                <div class="modal-content bg-dark text-white">
                    <div class="modal-header">

                        <h4 class="modal-title">
                            Update Trek
                        </h4>

                        <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal">
                        </button>
                    </div>

                    <div class="modal-body">

                        <div class="mb-3">

                            <label class="form-label">
                                Available Slots
                            </label>

                            <input type="number" class="form-control" v-model="availableSlots">
                        </div>

                        <div class="mb-3">

                            <label class="form-label">
                                Status

                            </label>
                            <select class="form-select" v-model="status">

                                <option value="Open">
                                    Open
                                </option>

                                <option value="Closed">
                                    Closed
                                </option>

                                <option value="Started">
                                    Started
                                </option>

                                <option value="Ongoing">
                                    Ongoing
                                </option>

                                <option value="Completed">
                                    Completed
                                </option>

                            </select>

                        </div>

                    </div>

                    <div class="modal-footer">

                        <button class="btn btn-success" @click="updateTrek">
                            Save Changes
                        </button>

                        <button class="btn btn-secondary" data-bs-dismiss="modal" @click="clearForm">
                            Cancel
                        </button>
                    </div>
                </div>
            </div>
        </div>

    </div>
</template>