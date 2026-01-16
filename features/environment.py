import os
import sys
from datetime import datetime

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from utils.driver_factory import DriverFactory
from utils.config_manager import ConfigManager
from utils.logger import get_logger, TestLogger

logger = get_logger('environment')


def _create_report_directories(context):
    dirs = ['reports/screenshots', 'reports/logs', 'reports/html']
    for dir_path in dirs:
        os.makedirs(dir_path, exist_ok=True)


def _capture_screenshot_on_failure(context, scenario):
    try:
        screenshot_dir = context.config_manager.get_screenshot_directory()
        os.makedirs(screenshot_dir, exist_ok=True)
        
        safe_name = "".join(c if c.isalnum() else "_" for c in scenario.name)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"FAIL_{safe_name}_{timestamp}.png"
        filepath = os.path.join(screenshot_dir, filename)
        
        context.driver.save_screenshot(filepath)
        logger.info(f"  Screenshot saved: {filepath}")
    except Exception as e:
        logger.warning(f"  Failed to capture screenshot: {e}")


def before_all(context):
    logger.info("="*60)
    logger.info("STARTING TEST EXECUTION")
    logger.info("="*60)
    
    context.config_manager = ConfigManager()
    context.test_run_start = datetime.now()
    
    _create_report_directories(context)
    
    context.test_metadata = {
        'browser': context.config_manager.get_browser_name(),
        'base_url': context.config_manager.get_base_url(),
        'environment': context.config_manager.get_environment_name(),
        'start_time': context.test_run_start.isoformat(),
    }
    
    logger.info(f"Test Configuration:")
    logger.info(f"  Browser: {context.test_metadata['browser']}")
    logger.info(f"  Base URL: {context.test_metadata['base_url']}")
    logger.info(f"  Environment: {context.test_metadata['environment']}")
    logger.info("-"*60)


def after_all(context):
    test_run_end = datetime.now()
    duration = test_run_end - context.test_run_start
    
    logger.info("="*60)
    logger.info("TEST EXECUTION COMPLETED")
    logger.info(f"Duration: {duration}")
    logger.info("="*60)


def before_feature(context, feature):
    logger.info(f"\n{'='*60}")
    logger.info(f"FEATURE: {feature.name}")
    logger.info(f"{'='*60}")
    
    context.feature_name = feature.name
    context.feature_passed = True


def after_feature(context, feature):
    status = "PASSED" if feature.status == 'passed' else "FAILED"
    logger.info(f"Feature '{feature.name}' - {status}")
    logger.info("-"*60)


def before_scenario(context, scenario):
    if 'smoke' in scenario.tags:
        logger.info(f"  [SMOKE TEST]")
    logger.info(f"\n  Scenario: {scenario.name}")
    logger.info(f"  Tags: {scenario.tags}")
    
    if 'skip' in scenario.tags:
        scenario.skip("Marked with @skip tag")
        return
    
    try:
        context.driver = DriverFactory.create_driver()
        logger.info(f"  Browser initialized: {context.config_manager.get_browser_name()}")
    except Exception as e:
        logger.error(f"  Failed to initialize browser: {e}")
        raise
    
    context.test_logger = TestLogger('test')
    context.test_logger.set_scenario(scenario.name)
    
    context.scenario_name = scenario.name
    context.scenario_tags = scenario.tags
    context.scenario_start_time = datetime.now()


def after_scenario(context, scenario):
    scenario_end_time = datetime.now()
    duration = scenario_end_time - context.scenario_start_time
    
    if scenario.status == 'failed' and hasattr(context, 'driver'):
        _capture_screenshot_on_failure(context, scenario)
    
    if hasattr(context, 'driver'):
        try:
            DriverFactory.quit_driver(context.driver)
        except Exception as e:
            logger.warning(f"  Error closing browser: {e}")
    
    status = "✓ PASSED" if scenario.status == 'passed' else "✗ FAILED"
    logger.info(f"  Result: {status} (Duration: {duration.total_seconds():.2f}s)")


def before_step(context, step):
    if hasattr(context, 'test_logger'):
        context.test_logger.step(f"{step.keyword} {step.name}")


def after_step(context, step):
    if step.status == 'failed':
        logger.error(f"    Step failed: {step.keyword} {step.name}")
