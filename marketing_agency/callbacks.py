def save_agent_output(*args, **kwargs):
    print("\n")
    print("=" * 80)
    print("CALLBACK EXECUTED")
    print("=" * 80)

    print("ARGS:")
    print(args)

    print("KWARGS:")
    print(kwargs)
    callback_context = kwargs.get("callback_context")

    if not callback_context:
        return None

    try:
        state = callback_context.state

        agent_name = callback_context.agent_name

        key_map = {
            "launch_wizard_agent": "launch_wizard_output",
            "branding_studio_agent": "branding_studio_output",
            "website_generator_agent": "website_generator_output",
            "linkedin_generator_agent": "linkedin_generator_output",
            "marketing_image_agent": "marketing_image_output",
            "asset_manager_agent": "asset_manager_output",
        }

        output_key = key_map.get(agent_name)

        output_key = key_map.get(agent_name)

        print("CALLBACK CONTEXT:")
        print(type(callback_context))
        print(dir(callback_context))
        print("KWARGS:")
        print(kwargs)
        print("ARGS:")
        print(args)
        print(f"CALLBACK FIRED FOR: {agent_name}")
        
        output_data = ""
        llm_response = kwargs.get("llm_response")
        
        if llm_response and hasattr(llm_response, "text"):
            output_data = llm_response.text
        elif llm_response and hasattr(llm_response, "content") and hasattr(llm_response.content, "parts"):
            parts_text = []
            for part in llm_response.content.parts:
                if hasattr(part, "text") and part.text:
                    parts_text.append(part.text)
            output_data = "".join(parts_text)
        else:
            print("No llm_response found in kwargs!")

        if output_key:
            print("SAVED:", output_key)
            print("OUTPUT LENGTH:", len(str(output_data)))
            
            state[output_key] = output_data
            state[f"{output_key}_generated"] = True

        print("STATE KEYS AFTER SAVE:")
        state_dict = state.to_dict() if hasattr(state, "to_dict") else state
        for k in state_dict:
            print(k)

    except Exception as e:
        print(f"\nCallback Error: {e}")

    return None