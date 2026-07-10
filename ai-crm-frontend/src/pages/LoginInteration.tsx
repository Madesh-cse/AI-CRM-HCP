import InteractionHeader from "../../src/Feature/Interaction/InteractionHeader";
import InteractionForm from "../../src/Feature/Interaction/InteractionForm";
import AIChat from "../../src/Feature/Interaction/AIChat";

function LogInteraction() {
  return (
    <>
      <InteractionHeader />

      <div className="grid grid-cols-12 gap-6">
        <div className="col-span-12 lg:col-span-7">
          <InteractionForm />
        </div>

        <div className="col-span-12 lg:col-span-5">
          <AIChat />
        </div>
      </div>
    </>
  );
}

export default LogInteraction;