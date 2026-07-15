import { useState } from "react";
import api from "../../api/api";

export default function InteractionForm({
  formData,
  setFormData,
}) {

  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async () => {
    try {

      setLoading(true);

      const response = await api.post(
        "/interactions/",
        formData
      );

      console.log(response.data);

      alert("Interaction Saved Successfully!");

      setFormData({
        hcp_name: "",
        interaction_type: "In-person Visit",
        interaction_date: "",
        interaction_time: "",
        topics_discussed: "",
        materials_shared: "",
        follow_up: "",
      });

    } catch (error) {

      console.error(error);

      alert("Failed to save interaction.");

    } finally {

      setLoading(false);

    }
  };

  return (

    <div className="bg-white rounded-xl shadow p-6">

      <h2 className="text-xl font-semibold mb-6">
        Log Interaction
      </h2>

      <div className="space-y-4">

        <input
          name="hcp_name"
          value={formData.hcp_name}
          onChange={handleChange}
          className="w-full border p-3 rounded"
          placeholder="HCP Name"
        />

        <select
          name="interaction_type"
          value={formData.interaction_type}
          onChange={handleChange}
          className="w-full border p-3 rounded"
        >
          <option>In-person Visit</option>
          <option>Phone Call</option>
          <option>Video Meeting</option>
        </select>

        <input
          type="date"
          name="interaction_date"
          value={formData.interaction_date}
          onChange={handleChange}
          className="w-full border p-3 rounded"
        />

        <input
          type="time"
          name="interaction_time"
          value={formData.interaction_time}
          onChange={handleChange}
          className="w-full border p-3 rounded"
        />

        <textarea
          rows="4"
          name="topics_discussed"
          value={formData.topics_discussed}
          onChange={handleChange}
          className="w-full border p-3 rounded"
          placeholder="Topics Discussed"
        />

        <textarea
          rows="3"
          name="materials_shared"
          value={formData.materials_shared}
          onChange={handleChange}
          className="w-full border p-3 rounded"
          placeholder="Materials Shared"
        />

        <input
          type="date"
          name="follow_up"
          value={formData.follow_up}
          onChange={handleChange}
          className="w-full border p-3 rounded"
        />

        <button
          onClick={handleSubmit}
          disabled={loading}
          className="bg-blue-700 text-white w-full py-3 rounded-lg hover:bg-blue-800 disabled:bg-gray-400"
        >
          {loading ? "Saving..." : "Save Interaction"}
        </button>

      </div>

    </div>

  );

}