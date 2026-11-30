<script setup>

import { ref, watch, onMounted } from "vue"
import { RouterLink, useRouter } from "vue-router"
import { Modal } from "bootstrap"
import AdminNavbar from "../../components/adminnavbar.vue"


import api from "../../services/api"


const router = useRouter()

const trekName = ref("")
const location = ref("")
const difficulty = ref("")
const duration = ref("")

const startDate = ref("")
const endDate = ref("")

const totalSlots = ref("")
const assignedStaff = ref("")
const staffList = ref([])

const treks = ref([])

const isEditing = ref(false)

const selectedTrekId = ref(null)

watch([startDate, duration], () => {
    if (!startDate.value || !duration.value) {
        endDate.value = ""
        return
    }

    const date = new Date(startDate.value)
    date.setDate(date.getDate() + Number(duration.value) - 1)
    endDate.value = date.toISOString().split("T")[0]
})

function logout() {
    localStorage.clear()
    router.push("/login")
}

function clearForm() {
    trekName.value = ""
    location.value = ""
    difficulty.value = ""
    duration.value = ""
    startDate.value = ""
    endDate.value = ""
    totalSlots.value = ""
    assignedStaff.value = ""

    // Reset editing mode
    isEditing.value = false
    selectedTrekId.value = null
}

async function addTrek() {
    if (
        !trekName.value ||
        !location.value ||
        !difficulty.value ||
        !duration.value ||
        !startDate.value ||
        !endDate.value ||
        !totalSlots.value
    ) {
        alert("Please fill all fields.")
        return
    }

    try {
        const response = await api.post("/admin/treks", {
            trek_name: trekName.value,
            location: location.value,
            difficulty: difficulty.value,
            duration: duration.value,
            start_date: startDate.value,
            end_date: endDate.value,
            total_slots: totalSlots.value,
            assigned_staff_id: assignedStaff.value
        })

        alert(response.data.message)
        await loadTreks()
        clearForm()
        document.querySelector("#trekModal .btn-close").click()

    } catch (error) {
        if (error.response) {
            alert(error.response.data.message)
        } else {
            alert("Unable to connect to server.")
        }
    }
}

async function loadTreks() {
    try {
        const response = await api.get("/admin/treks")
        treks.value = response.data

    } catch (error) {
        console.log(error)
    }
}

async function loadStaff() {
    const response = await api.get("/admin/staff")
    staffList.value = response.data
}

// Load selected trek in edit modal
function editTrek(trek) {
    isEditing.value = true
    selectedTrekId.value = trek.id

    trekName.value = trek.name
    location.value = trek.location
    difficulty.value = trek.difficulty
    duration.value = trek.duration
    startDate.value = trek.start_date
    endDate.value = trek.end_date
    totalSlots.value = trek.total_slots
    assignedStaff.value = trek.assigned_staff_id

    const modal = new Modal(document.getElementById("trekModal"))
    modal.show()
}

// Update trek details
async function updateTrek() {
    try {
        const response = await api.put(`/admin/treks/${selectedTrekId.value}`, {
            trek_name: trekName.value,
            location: location.value,
            difficulty: difficulty.value,
            duration: duration.value,
            start_date: startDate.value,
            end_date: endDate.value,
            total_slots: totalSlots.value,
            assigned_staff_id: assignedStaff.value
        })

        alert(response.data.message)
        await loadTreks()

        clearForm()
        isEditing.value = false
        selectedTrekId.value = null
        document.querySelector("#trekModal .btn-close").click()

    } catch (error) {
        if (error.response) {
            alert(error.response.data.message)
        } else {
            alert("Unable to connect to server.")
        }
    }
}

// Open modal for adding trek
function openAddModal() {
    clearForm()

    const modal = new Modal(document.getElementById("trekModal"))
    modal.show()
}

// Delete selected trek
async function deleteTrek(id) {
    if (!confirm("Are you sure you want to delete this trek?")) return

    try {
        const response = await api.delete(`/admin/treks/${id}`)

        alert(response.data.message)

        // Refresh list after deletion
        await loadTreks()

    } catch (error) {
        if (error.response) {
            alert(error.response.data.message)
        } else {
            alert("Unable to connect to server.")
        }
    }
}

// Load treks when page opens
onMounted(() => {
    loadTreks()
    loadStaff()
})

</script>

<template>
    <AdminNavbar />


    <!-- Dashboard -->

    <div class="container py-5" style="margin-top: 60px;">
        <h1 class="text-center text-white mb-4">
            Manage Treks
        </h1>

        <div class="text-center mb-5">
            <button class="btn btn-success" @click="openAddModal">
                + Add New Trek
            </button>
        </div>

        <div class="card bg-dark text-white border-secondary shadow-lg">
            <div class="card-body">
                <table class="table table-dark table-hover align-middle">
                    <thead>
                        <tr>

                            <th>ID</th>
                            <th>Name</th>
                            <th>Location</th>
                            <th>Difficulty</th>
                            <th>Slots</th>
                            <th>Actions</th>

                        </tr>
                    </thead>
                    <tbody>

                        <tr v-for="trek in treks" :key="trek.id">

                            <td>{{ trek.id }}</td>
                            <td>{{ trek.name }}</td>
                            <td>{{ trek.location }}</td>
                            <td>{{ trek.difficulty }}</td>
                            <td>{{ trek.available_slots }}</td>

                            <td>

                                <button class="btn btn-warning btn-sm me-2" @click="editTrek(trek)">
                                    Edit
                                </button>

                                <button class="btn btn-danger btn-sm" @click="deleteTrek(trek.id)">
                                    Delete
                                </button>

                            </td>
                        </tr>

                        <tr v-if="treks.length === 0">
                            <td colspan="6" class="text-center">
                                No treks available.
                            </td>

                        </tr>

                    </tbody>
                </table>
            </div>

        </div>
        <!-- Add Trek Modal -->

        <div class="modal fade" id="trekModal" tabindex="-1">
            <div class="modal-dialog modal-lg">
                <div class="modal-content bg-dark text-white">

                    <div class="modal-header">
                        <h4 class="modal-title">
                            {{ isEditing ? "Edit Trek" : "Add New Trek" }}
                        </h4>

                        <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal">
                        </button>

                    </div>

                    <div class="modal-body">
                        <form>
                            <div class="row">
                                <div class="col-md-6 mb-3">
                                    <label class="form-label">
                                        Trek Name
                                    </label>

                                    <input type="text" class="form-control" placeholder="Enter Trek Name"
                                        v-model="trekName">
                                </div>

                                <div class="col-md-6 mb-3">
                                    <label class="form-label">
                                        Location
                                    </label>

                                    <input type="text" class="form-control" placeholder="Enter Location"
                                        v-model="location">

                                </div>
                            </div>

                            <div class="row">
                                <div class="col-md-6 mb-3">
                                    <label class="form-label">

                                        Difficulty

                                    </label>

                                    <select class="form-select" v-model="difficulty">
                                        <option>Easy</option>
                                        <option>Moderate</option>
                                        <option>Difficult</option>

                                    </select>

                                </div>

                                <div class="col-md-6 mb-3">
                                    <label class="form-label">
                                        Duration (Days)
                                    </label>

                                    <input type="number" class="form-control" v-model="duration">
                                </div>

                            </div>

                            <div class="row">
                                <div class="col-md-6 mb-3">

                                    <label class="form-label">
                                        Start Date
                                    </label>

                                    <input type="date" class="form-control" v-model="startDate">

                                </div>
                                <div class="col-md-6 mb-3">

                                    <label class="form-label">
                                        End Date
                                    </label>

                                    <input type="date" class="form-control" v-model="endDate" readonly>
                                </div>

                            </div>

                            <div class="row">
                                <div class="col-md-6 mb-3">

                                    <label class="form-label">
                                        Total Slots
                                    </label>

                                    <input type="number" class="form-control" v-model="totalSlots">
                                </div>

                                <div class="col-md-6 mb-3">

                                    <label class="form-label">
                                        Assign Staff
                                    </label>

                                    <select class="form-select" v-model="assignedStaff">

                                        <option value="">
                                            Select Staff
                                        </option>

                                        <option v-for="staff in staffList" :key="staff.staff_id"
                                            :value="staff.staff_id">

                                            {{ staff.name }}
                                        </option>
                                    </select>
                                </div>
                            </div>
                        </form>

                    </div>

                    <div class="modal-footer">

                        <button class="btn btn-success" @click="isEditing ? updateTrek() : addTrek()">
                            {{ isEditing ? "Update Trek" : "Save Trek" }}
                        </button>

                        <button class="btn btn-secondary" data-bs-dismiss="modal">

                            Cancel

                        </button>
                    </div>
                </div>
            </div>

        </div>
    </div>


</template>