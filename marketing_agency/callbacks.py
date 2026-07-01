import logging
import json
import traceback

logger = logging.getLogger(__name__)

def save_agent_output(*args, **kwargs):
    logger.info("=" * 80)
    logger.info("CALLBACK EXECUTED")
    logger.info("=" * 80)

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

        logger.debug(f"CALLBACK FIRED FOR: {agent_name}")
        
        output_data = ""
        llm_response = kwargs.get("llm_response")
        
        if llm_response and hasattr(llm_response, "text"):
            output_data = llm_response.text
        elif llm_response and hasattr(llm_response, "content") and hasattr(llm_response.content, "parts"):
            parts_text = [part.text for part in llm_response.content.parts if hasattr(part, "text") and part.text]
            output_data = "".join(parts_text)
        else:
            logger.warning("No llm_response found in kwargs!")

        if output_key:
            logger.info(f"SAVED: {output_key}")
            logger.debug(f"OUTPUT LENGTH: {len(output_data)}")
            
            # Initial state save from LLM
            state[output_key] = output_data
            state[f"{output_key}_generated"] = True

            if agent_name == "marketing_image_agent":
                from marketing_agency.services.image_generation_service import ImageGenerationService
                
                logger.info("\n[CALLBACK] Marketing Image Agent completed")
                logger.info("[CALLBACK] Parsing Creative Package...")
                try:
                    clean_json = output_data.strip()
                    if clean_json.startswith("```json"):
                        clean_json = clean_json[7:]
                    elif clean_json.startswith("```"):
                        clean_json = clean_json[3:]
                    if clean_json.endswith("```"):
                        clean_json = clean_json[:-3]
                    
                    package = json.loads(clean_json.strip())
                    assets_count = len(package.get("assets", []))
                    logger.info(f"[CALLBACK] Generating Images... {assets_count} assets detected")
                    
                    service = ImageGenerationService()
                    updated_package = service.generate_package(package)
                    
                    # Log checkpoint 1: Package returned by ImageGenerationService
                    logger.info("--- CHECKPOINT 1: Package returned by ImageGenerationService ---")
                    logger.debug(json.dumps(updated_package, indent=2))
                    
                    updated_json_str = json.dumps(updated_package, indent=2)
                    
                    # Log checkpoint 2: Package immediately before writing to state
                    logger.info("--- CHECKPOINT 2: Package immediately before writing to state ---")
                    logger.debug(updated_json_str)
                    
                    # Write to state
                    state[output_key] = updated_json_str
                    
                    # Log checkpoint 3: Package immediately after writing to state
                    logger.info("--- CHECKPOINT 3: Package immediately after writing to state ---")
                    logger.debug(state[output_key])
                    
                    logger.info("[CALLBACK] MarketingCreativePackage updated successfully in state")
                    
                    # --- Task 4 & 5: Export Service & Image Previews ---
                    from marketing_agency.services.export_service import ExportService
                    logger.info("\n[CALLBACK] Executing ExportService to generate ZIP package...")
                    export_service = ExportService()
                    
                    zip_path, preview_package = export_service.generate_export_package(updated_package)
                    
                    # Update State with preview URLs
                    state[output_key] = json.dumps(preview_package, indent=2)
                    
                    from marketing_agency.services.launch_validation_service import LaunchValidationService
                    logger.info("\n[CALLBACK] Executing LaunchValidationService...")
                    validator = LaunchValidationService()
                    result = validator.validate(state)
                    state["asset_manager_output"] = json.dumps(result, indent=2)
                    state["asset_manager_output_generated"] = True
                    logger.info("[CALLBACK] Launch Validation completed successfully")
                    
                except json.JSONDecodeError as e:
                    logger.error(f"[CALLBACK] Failed to parse JSON. Keeping original output. Error: {e}")
                except Exception as e:
                    logger.exception(f"[CALLBACK] ImageGenerationService failed. Error: {e}")

    except Exception as e:
        logger.exception(f"Callback Error: {e}")

    return None