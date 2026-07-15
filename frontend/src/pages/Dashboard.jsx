import { useState } from "react";

import Navbar from "../components/layout/Navbar";
import InteractionForm from "../components/form/InteractionForm";
import ChatAssistant from "../components/chat/ChatAssistant";

export default function Dashboard() {

  const [formData, setFormData] = useState({
    hcp_name: "",
    interaction_type: "In-person Visit",
    interaction_date: "",
    interaction_time: "",
    topics_discussed: "",
    materials_shared: "",
    follow_up: "",
  });

  return (
    <div>

      <Navbar />

      <div className="grid grid-cols-2 gap-6 p-8">

        <InteractionForm
          formData={formData}
          setFormData={setFormData}
        />

        <ChatAssistant
          formData={formData}
          setFormData={setFormData}
        />

      </div>

    </div>
  );
}