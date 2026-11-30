<script setup>

import { ref, onMounted } from "vue"
import { RouterLink, useRouter } from "vue-router"
import { Modal } from "bootstrap"
import AdminNavbar from "../../components/adminnavbar.vue"


import api from "../../services/api"

const router = useRouter()

// Form fields
const name = ref("")
const email = ref("")
const password = ref("")
const confirmPassword = ref("")

// Staff list
const staff = ref([])

// Search
const search = ref("")

// Edit mode
const isEditing = ref(false)
const selectedStaffId = ref(null)

function logout() {
    localStorage.clear()
    router.push("/login")
}

// Reset form
function clearForm() {
    name.value = ""
    email.value = ""
    password.value = ""
    confirmPassword.value = ""

    isEditing.value = false
    selectedStaffId.value = null
}

// Open Add Staff Modal
function openAddModal() {
    clearForm()
    const modal = new Modal(document.getElementById("staffModal"))
    modal.show()
}

// Load all staff
async function loadStaff() {
    try {
        const response = await api.get("/admin/staff")
        staff.value = response.data
    } catch (error) {
        console.log(error)
    }
}

// Create Staff
async function addStaff() {
    if (
        !name.value ||
        !email.value ||
        !password.value ||
        !confirmPassword.value
    ) {
        alert("Please fill all fields.")
        return
    }

    if (password.value !== confirmPassword.value) {
        alert("Passwords do not match.")
        return
    }

    try {
        const response = await api.post("/admin/staff", {
            name: name.value,
            email: email.value,
            password: password.value
        })

        alert(response.data.message)
        await loadStaff()
        clearForm()
        document.querySelector("#staffModal .btn-close").click()

    } catch (error) {
        if (error.response) {
            alert(error.response.data.message)
        } else {
            alert("Unable to connect to server.")
        }
    }
}

// Open Edit Modal
function editStaff(member) {
    isEditing.value = true
    selectedStaffId.value = member.staff_id

    name.value = member.name
    email.value = member.email
    password.value = ""
    confirmPassword.value = ""

    const modal = new Modal(document.getElementById("staffModal"))
    modal.show()
}

// Update Staff
async function updateStaff() {
    try {
        const response = await api.put(`/admin/staff/${selectedStaffId.value}`, {
            name: name.value,
            email: email.value,
            password: password.value
        })

        alert(response.data.message)
        await loadStaff()
        clearForm()
        document.querySelector("#staffModal .btn-close").click()

    } catch (error) {
        if (error.response) {
            alert(error.response.data.message)
        } else {
            alert("Unable to connect to server.")
        }
    }
}

// Delete Staff
async function deleteStaff(id) {
    const confirmDelete = confirm(
        "Are you sure you want to delete this staff member?"
    )

    if (!confirmDelete) return

    try {
        const response = await api.delete(`/admin/staff/${id}`)

        alert(response.data.message)
        await loadStaff()

    } catch (error) {
        if (error.response) {
            alert(error.response.data.message)
        } else {
            alert("Unable to connect to server.")
        }
    }
}

onMounted(() => {

    loadStaff()
})

</script>

<template>
<AdminNavbar />
  
    <!-- Page -->

    <div class="container py-5" style="margin-top: 60px;">

        <h1 class="text-center text-white mb-4">

            Manage Staff

        </h1>

        <div class="row mb-4">

            <div class="col-md-6">

                <input
                    type="text"
                    class="form-control"
                    placeholder="Search Staff..."
                    v-model="search">

            </div>

            <div class="col-md-6 text-end">

                <button
                    class="btn btn-success"
                    @click="openAddModal">

                    + Add Staff

                </button>

            </div>

        </div>


        <!-- Staff Table -->

        <div class="card bg-dark text-white border-secondary shadow-lg">

            <div class="card-body">

                <table class="table table-dark table-hover align-middle">

                    <thead>

                        <tr>
                            <th>Staff ID</th>
                            <th>Name</th>
                            <th>Email</th>
                            <th>Actions</th>

                        </tr>

                    </thead>

                    <tbody>

                        <tr
                            v-for="member in staff.filter(s =>
                                s.name.toLowerCase().includes(search.toLowerCase()) ||
                                s.email.toLowerCase().includes(search.toLowerCase())
                            )"
                            :key="member.staff_id">

                            <td>
                                {{ member.staff_id }}
                            </td>

                            <td>
                                {{ member.name }}
                            </td>

                            <td>
                                {{ member.email }}
                            </td>

                            <td>
                                <button
                                    class="btn btn-warning btn-sm me-2"
                                    @click="editStaff(member)">

                                    Edit

                                </button>

                                <button
                                    class="btn btn-danger btn-sm"
                                    @click="deleteStaff(member.staff_id)">

                                    Delete

                                </button>

                            </td>

                        </tr>

                        <tr v-if="staff.length === 0">

                            <td
                                colspan="4"
                                class="text-center text-secondary">

                                No staff members found.

                            </td>

                        </tr>

                    </tbody>

                </table>
            </div>
        </div>

    </div>


    <!-- Modal -->

    <div
        class="modal fade"
        id="staffModal"
        tabindex="-1">

        <div class="modal-dialog">
            <div class="modal-content bg-dark text-white">
                <div class="modal-header">

                    <h4 class="modal-title">
                        {{ isEditing ? "Edit Staff" : "Add Staff" }}
                    </h4>

                    <button
                        type="button"
                        class="btn-close btn-close-white"
                        data-bs-dismiss="modal">

                    </button>

                </div>

                <div class="modal-body">

                    <form>

                        <div class="mb-3">

                            <label class="form-label">
                                Name
                            </label>

                            <input
                                type="text"
                                class="form-control"
                                v-model="name">

                        </div>

                        <div class="mb-3">

                            <label class="form-label">
                                Email
                            </label>

                            <input
                                type="email"
                                class="form-control"
                                v-model="email">

                        </div>

                        <div class="mb-3">

                            <label class="form-label">
                                Password
                            </label>

                            <input
                                type="password"
                                class="form-control"
                                placeholder="Leave blank to keep existing password"
                                v-model="password">

                        </div>

                        <div
                            class="mb-3"
                            v-if="!isEditing">

                            <label class="form-label">
                                Confirm Password
                            </label>

                            <input
                                type="password"
                                class="form-control"
                                v-model="confirmPassword">

                        </div>

                    </form>

                </div>

                <div class="modal-footer">

                    <button
                        class="btn btn-success"
                        @click="isEditing ? updateStaff() : addStaff()">

                        {{ isEditing ? "Update Staff" : "Save Staff" }}

                    </button>

                    <button
                        class="btn btn-secondary"
                        data-bs-dismiss="modal">

                        Cancel
                    </button>

                </div>
            </div>
        </div>
    </div>

</template>