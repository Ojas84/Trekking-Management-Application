import Participants from "../views/staff/participants.vue"
import Dashboard from "../views/staff/dashboard.vue"
import Mytreks from "../views/staff/mytreks.vue"


const staffRoutes = [

    {
        path: "/staff",
        component: Dashboard
    },

    {
        path: "/staff/treks",
        component: Mytreks
    },
    {
        path: "/staff/participants/:id",
        component: Participants
    }

]

export default staffRoutes