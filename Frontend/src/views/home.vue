<template>
    <div class="container-fluid d-flex justify-content-center align-items-center vh-100 bg-black">

        <div class="container">

            <div class="text-center text-white mb-5">
                <h1>Trekking Management Application</h1>
                
            </div>

            <div class="row">

                <div class="col-md-6 mb-4">
                    <div class="card text-center shadow-lg h-100">
                        <div class="card-header">
                            Existing User
                        </div>

                        <div class="card-body">
                            <h4 class="card-title">Login</h4>

                            <p class="card-text">
                                Already have an account? Login to continue
                            </p>

                            <RouterLink
                                to="/login"
                                class="btn btn-primary">
                                Login
                            </RouterLink>

                        </div>
                    </div>
                </div>

                <div class="col-md-6 mb-4">

                    <div class="card text-center shadow-lg h-100">

                        <div class="card-header">
                            New User
                        </div>

                        <div class="card-body">

                            <h4 class="card-title">
                                Register
                            </h4>

                            <p class="card-text">
                                Create a new trekking account
                            </p>

                            <RouterLink
                                to="/register"
                                class="btn btn-success">
                                Register
                            </RouterLink>

                        </div>

                    </div>

                </div>

            </div>

        </div>

    </div>
</template>