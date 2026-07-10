import { Save } from "lucide-react";
import { useDispatch, useSelector } from "react-redux";
import type { RootState } from "../../redux/store";
import { useState } from "react";
import { Loader2 } from "lucide-react";
import { createInteraction, updateInteraction } from "../../services/interactionService";
import { resetInteraction } from "../../redux/InteractionSlice";

import {
  setHCPName,
  setInteractionType,
  setInteractionDate,
  setInteractionTime,
  setAttendees,
  setTopics,
  setProducts,
  setMaterials,
  setNotes,
  setFollowUpDate,
} from "../../redux/InteractionSlice";

function InteractionForm() {
  const dispatch = useDispatch();

  const interaction = useSelector((state: RootState) => state.interaction);

  const [saving, setSaving] = useState(false);

  const handleSave = async () => {
    try {
      setSaving(true);

      const payload = {
        hcp_name: interaction.hcpName,
        interaction_type: interaction.interactionType,
        interaction_date: interaction.interactionDate,
        interaction_time: interaction.interactionTime,
        attendees: interaction.attendees,
        topics: interaction.topics,
        products: interaction.products,
        materials: interaction.materials,
        notes: interaction.notes,
        follow_up_date: interaction.followUpDate || null,
      };

      console.log("Saving interaction:", payload);
      console.log("Interaction ID:", interaction.interactionId);
      console.log("Detected Intent:", interaction.detectedIntent);
      if (interaction.interactionId) {
       await updateInteraction(
        interaction.interactionId,
        payload
      );
} else {
    await createInteraction(payload);
}
      alert("Interaction saved successfully.");

      dispatch(resetInteraction());
    } catch (error) {
      console.error(error);

      alert("Unable to save interaction.");
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
      <div className="mb-6">
        <h2 className="text-xl font-semibold text-slate-800">
          Interaction Details
        </h2>

        <p className="mt-1 text-sm text-slate-500">
          Review or edit the interaction details extracted by the AI assistant.
        </p>
      </div>

      <div className="space-y-5">
        {/* HCP Name */}

        <div>
          <label className="mb-2 block text-sm font-medium text-slate-700">
            HCP Name
          </label>

          <input
            type="text"
            value={interaction.hcpName}
            placeholder="Dr. Rahul"
            onChange={(e) => dispatch(setHCPName(e.target.value))}
            className="w-full rounded-lg border border-slate-300 px-4 py-3 outline-none transition focus:border-blue-500"
          />
        </div>

        {/* Interaction Type */}

        <div>
          <label className="mb-2 block text-sm font-medium text-slate-700">
            Interaction Type
          </label>

          <select
            value={interaction.interactionType}
            onChange={(e) => dispatch(setInteractionType(e.target.value))}
            className="w-full rounded-lg border border-slate-300 px-4 py-3 outline-none focus:border-blue-500"
          >
            <option>Meeting</option>
            <option>Face to Face</option>
            <option>Phone Call</option>
            <option>Video Call</option>
            <option>Email</option>
          </select>
        </div>

        {/* Date & Time */}

        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="mb-2 block text-sm font-medium text-slate-700">
              Interaction Date
            </label>

            <input
              type="date"
              value={interaction.interactionDate}
              onChange={(e) => dispatch(setInteractionDate(e.target.value))}
              className="w-full rounded-lg border border-slate-300 px-4 py-3"
            />
          </div>

          <div>
            <label className="mb-2 block text-sm font-medium text-slate-700">
              Interaction Time
            </label>

            <input
              type="time"
              value={interaction.interactionTime}
              onChange={(e) => dispatch(setInteractionTime(e.target.value))}
              className="w-full rounded-lg border border-slate-300 px-4 py-3"
            />
          </div>
        </div>

        {/* Attendees */}

        <div>
          <label className="mb-2 block text-sm font-medium text-slate-700">
            Attendees
          </label>

          <input
            type="text"
            placeholder="Dr. Rahul, Sales Manager"
            value={interaction.attendees.join(", ")}
            onChange={(e) =>
              dispatch(
                setAttendees(
                  e.target.value
                    .split(",")
                    .map((item) => item.trim())
                    .filter(Boolean),
                ),
              )
            }
            className="w-full rounded-lg border border-slate-300 px-4 py-3"
          />
        </div>

        {/* Topics */}

        <div>
          <label className="mb-2 block text-sm font-medium text-slate-700">
            Topics Discussed
          </label>

          <textarea
            rows={4}
            value={interaction.topics}
            onChange={(e) => dispatch(setTopics(e.target.value))}
            placeholder="Discussed diabetes treatment..."
            className="w-full rounded-lg border border-slate-300 px-4 py-3"
          />
        </div>

        {/* Products */}

        <div>
          <label className="mb-2 block text-sm font-medium text-slate-700">
            Products Discussed
          </label>

          <input
            value={interaction.products.join(", ")}
            onChange={(e) =>
              dispatch(
                setProducts(
                  e.target.value
                    .split(",")
                    .map((item) => item.trim())
                    .filter(Boolean),
                ),
              )
            }
            placeholder="Ozempic, Wegovy"
            className="w-full rounded-lg border border-slate-300 px-4 py-3"
          />
        </div>

        {/* Materials */}

        <div>
          <label className="mb-2 block text-sm font-medium text-slate-700">
            Materials Shared
          </label>

          <input
            value={interaction.materials.join(", ")}
            onChange={(e) =>
              dispatch(
                setMaterials(
                  e.target.value
                    .split(",")
                    .map((item) => item.trim())
                    .filter(Boolean),
                ),
              )
            }
            placeholder="Brochure, Clinical Study"
            className="w-full rounded-lg border border-slate-300 px-4 py-3"
          />
        </div>

        {/* Follow Up */}

        <div>
          <label className="mb-2 block text-sm font-medium text-slate-700">
            Follow-up Date
          </label>

          <input
            type="date"
            value={interaction.followUpDate}
            onChange={(e) => dispatch(setFollowUpDate(e.target.value))}
            className="w-full rounded-lg border border-slate-300 px-4 py-3"
          />
        </div>

        {/* Notes */}

        <div>
          <label className="mb-2 block text-sm font-medium text-slate-700">
            Notes
          </label>

          <textarea
            rows={5}
            value={interaction.notes}
            onChange={(e) => dispatch(setNotes(e.target.value))}
            placeholder="Additional notes..."
            className="w-full rounded-lg border border-slate-300 px-4 py-3"
          />
        </div>
        {interaction.aiSummary && (
          <div className="rounded-xl border border-blue-200 bg-blue-50 p-5">
            <div className="mb-2 flex items-center gap-2">
              <span className="text-lg">🤖</span>

              <h3 className="font-semibold text-blue-700">
                AI Generated Summary
              </h3>
            </div>

            <div className="whitespace-pre-wrap text-sm leading-7 text-slate-700">
              {interaction.aiSummary}
            </div>
          </div>
        )}
        {interaction.recommendation && (
          <div className="rounded-xl border border-emerald-200 bg-emerald-50 p-5">
            <div className="mb-2 flex items-center gap-2">
              <span className="text-lg">💡</span>

              <h3 className="font-semibold text-emerald-700">
                AI Recommended Next Action
              </h3>
            </div>

            <div className="whitespace-pre-wrap text-sm leading-7 text-slate-700">
              {interaction.recommendation}
            </div>
          </div>
        )}
        {/* Save */}
        <button
          onClick={handleSave}
          disabled={saving}
          className="flex w-full items-center justify-center gap-2 rounded-lg bg-blue-600 px-6 py-3 font-semibold text-white transition hover:bg-blue-700 disabled:cursor-not-allowed disabled:bg-slate-400"
        >
          {saving ? (
            <>
              <Loader2 size={18} className="animate-spin" />
              Saving...
            </>
          ) : (
            <>
              <Save size={18} />
              {saving ? "Saving..." : "Save Interaction"}
            </>
          )}
        </button>
      </div>
    </div>
  );
}

export default InteractionForm;
