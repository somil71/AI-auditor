"""
End-to-End Test Script for AI Consistency Auditor
Tests the complete workflow with multiple datasets
"""

import requests
import json
import time
from pathlib import Path
from typing import Dict, List

# Configuration
API_BASE_URL = "http://localhost:8000/api/v1"
SAMPLE_DATA_DIR = Path(__file__).parent / "sample_data"

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    END = '\033[0m'
    BOLD = '\033[1m'

def print_header(text: str):
    print(f"\n{Colors.CYAN}{Colors.BOLD}{'='*80}{Colors.END}")
    print(f"{Colors.CYAN}{Colors.BOLD}{text:^80}{Colors.END}")
    print(f"{Colors.CYAN}{Colors.BOLD}{'='*80}{Colors.END}\n")

def print_success(text: str):
    print(f"{Colors.GREEN}✓ {text}{Colors.END}")

def print_error(text: str):
    print(f"{Colors.RED}✗ {text}{Colors.END}")

def print_info(text: str):
    print(f"{Colors.BLUE}ℹ {text}{Colors.END}")

def print_warning(text: str):
    print(f"{Colors.YELLOW}⚠ {text}{Colors.END}")

def upload_data(file_path: Path) -> Dict:
    """Upload a JSON data file"""
    print_info(f"Uploading: {file_path.name}")
    
    with open(file_path, 'rb') as f:
        files = {'file': (file_path.name, f, 'application/json')}
        response = requests.post(f"{API_BASE_URL}/data/upload", files=files)
    
    if response.status_code == 200:
        result = response.json()
        print_success(f"Uploaded successfully - ID: {result['data_id'][:8]}...")
        return result
    else:
        print_error(f"Upload failed: {response.status_code} - {response.text}")
        return None

def create_rule(name: str, description: str, severity: str) -> Dict:
    """Create a consistency rule"""
    print_info(f"Creating rule: {name}")
    
    # Parse name to extract field and type (expected format: "field_name RULE_TYPE")
    name_parts = name.split()
    if len(name_parts) >= 2:
        field_name = name_parts[0]
        rule_type = name_parts[-1].upper()
    else:
        field_name = name
        rule_type = "NON_NULL"
    
    data = {
        "name": name,
        "description": description,
        "conditions": {
            "field": field_name,
            "type": rule_type
        },
        "severity": severity
    }
    
    response = requests.post(f"{API_BASE_URL}/rules", json=data)
    
    if response.status_code == 200:
        result = response.json()
        print_success(f"Rule created - ID: {result.get('rule_id', 'unknown')}")
        return result
    else:
        print_error(f"Rule creation failed: {response.status_code} - {response.text}")
        return None

def run_audit(old_data_id: str, new_data_id: str) -> Dict:
    """Run an audit between two data states"""
    print_info("Running audit...")
    
    params = {
        "old_data_id": old_data_id,
        "new_data_id": new_data_id
    }
    
    response = requests.post(f"{API_BASE_URL}/audit", params=params)
    
    if response.status_code == 200:
        result = response.json()
        violations = result.get('violations_found', 0)
        if violations > 0:
            print_warning(f"Audit complete - {violations} violation(s) found")
        else:
            print_success(f"Audit complete - No violations detected")
        return result
    else:
        print_error(f"Audit failed: {response.status_code} - {response.text}")
        return None

def get_audit_details(audit_id: str) -> Dict:
    """Get detailed audit results"""
    response = requests.get(f"{API_BASE_URL}/audit/{audit_id}")
    
    if response.status_code == 200:
        return response.json()
    else:
        print_error(f"Failed to get audit details: {response.status_code}")
        return None

def print_audit_summary(audit_result: Dict):
    """Print a summary of audit results"""
    print(f"\n{Colors.BOLD}Audit Summary:{Colors.END}")
    print(f"  Audit ID: {audit_result.get('audit_id', 'N/A')}")
    print(f"  Status: {audit_result.get('status', 'N/A')}")
    print(f"  Total Violations: {audit_result.get('violations_found', 0)}")
    
    summary = audit_result.get('summary', {})
    if summary:
        print(f"\n  {Colors.BOLD}By Severity:{Colors.END}")
        print(f"    {Colors.RED}HIGH:{Colors.END} {summary.get('HIGH', 0)}")
        print(f"    {Colors.YELLOW}MEDIUM:{Colors.END} {summary.get('MEDIUM', 0)}")
        print(f"    {Colors.GREEN}LOW:{Colors.END} {summary.get('LOW', 0)}")
    
    violations = audit_result.get('violations', [])
    if violations:
        print(f"\n  {Colors.BOLD}Violations Detected:{Colors.END}")
        for i, v in enumerate(violations[:5], 1):  # Show first 5
            field = v.get('field', 'unknown')
            severity = v.get('severity', 'unknown')
            desc = v.get('description', 'No description')
            print(f"    {i}. [{severity}] {field}: {desc}")
        
        if len(violations) > 5:
            print(f"    ... and {len(violations) - 5} more")

def test_scenario_1():
    """Test Scenario 1: Employee Data Auditing"""
    print_header("TEST SCENARIO 1: Employee Data Auditing")
    
    # Upload datasets
    baseline = upload_data(SAMPLE_DATA_DIR / "test_employee_v1_baseline.json")
    if not baseline:
        print_error("Failed to upload baseline data")
        return False
    
    violations_data = upload_data(SAMPLE_DATA_DIR / "test_employee_v2_violations.json")
    if not violations_data:
        print_error("Failed to upload violations data")
        return False
    
    # Create rules
    print_info("\nCreating consistency rules...")
    rules_created = []
    
    # Salary should not decrease
    if create_rule("salary NON_DECREASING", "Employee salary should not decrease", "HIGH"):
        rules_created.append("salary NON_DECREASING")
    
    # Department should not be empty
    if create_rule("department NON_NULL", "Department field must not be empty", "MEDIUM"):
        rules_created.append("department NON_NULL")
    
    # Hire date should be immutable
    if create_rule("hire_date IMMUTABLE", "Hire date cannot be changed", "HIGH"):
        rules_created.append("hire_date IMMUTABLE")
    
    print_success(f"Created {len(rules_created)} rule(s)")
    
    # Run audit
    print_info("\nRunning audit between baseline and violations data...")
    time.sleep(1)  # Brief pause
    
    audit_result = run_audit(baseline['data_id'], violations_data['data_id'])
    if audit_result:
        print_audit_summary(audit_result)
        return audit_result['violations_found'] > 0  # Should find violations
    
    return False

def test_scenario_2():
    """Test Scenario 2: Inventory Management"""
    print_header("TEST SCENARIO 2: Inventory Management Auditing")
    
    # Upload datasets
    baseline = upload_data(SAMPLE_DATA_DIR / "test_inventory_baseline.json")
    if not baseline:
        return False
    
    issues_data = upload_data(SAMPLE_DATA_DIR / "test_inventory_issues.json")
    if not issues_data:
        return False
    
    # Create inventory-specific rules
    print_info("\nCreating inventory rules...")
    
    create_rule("category NON_NULL", "Product category must not be empty", "MEDIUM")
    create_rule("supplier NON_NULL", "Supplier must not be empty", "HIGH")
    
    # Run audit
    print_info("\nRunning inventory audit...")
    time.sleep(1)
    
    audit_result = run_audit(baseline['data_id'], issues_data['data_id'])
    if audit_result:
        print_audit_summary(audit_result)
        return True
    
    return False

def test_scenario_3():
    """Test Scenario 3: No Violations (Positive Test)"""
    print_header("TEST SCENARIO 3: Clean Data (No Violations Expected)")
    
    # Upload same file twice
    baseline1 = upload_data(SAMPLE_DATA_DIR / "test_system_health.json")
    if not baseline1:
        return False
    
    # Upload again
    baseline2 = upload_data(SAMPLE_DATA_DIR / "test_system_health.json")
    if not baseline2:
        return False
    
    # Run audit (should have 0 violations since data is identical)
    print_info("\nRunning audit on identical data...")
    time.sleep(1)
    
    audit_result = run_audit(baseline1['data_id'], baseline2['data_id'])
    if audit_result:
        print_audit_summary(audit_result)
        violations = audit_result.get('violations_found', -1)
        if violations == 0:
            print_success("✓ Correctly detected no violations")
            return True
        else:
            print_error(f"Expected 0 violations, got {violations}")
            return False
    
    return False

def test_error_handling():
    """Test error handling scenarios"""
    print_header("TEST SCENARIO 4: Error Handling & Edge Cases")
    
    passed = 0
    total = 0
    
    # Test 1: Invalid file type
    total += 1
    print_info("Test: Uploading invalid file type (.txt)")
    try:
        # Create temporary txt file
        temp_file = SAMPLE_DATA_DIR / "test_invalid.txt"
        temp_file.write_text("This is not JSON")
        
        with open(temp_file, 'rb') as f:
            files = {'file': ('test.txt', f, 'text/plain')}
            response = requests.post(f"{API_BASE_URL}/data/upload", files=files)
        
        if response.status_code == 400:
            print_success("Correctly rejected non-JSON file")
            passed += 1
        else:
            print_error(f"Expected 400, got {response.status_code}")
        
        temp_file.unlink()  # Clean up
    except Exception as e:
        print_error(f"Test failed with exception: {e}")
    
    # Test 2: Audit with invalid IDs
    total += 1
    print_info("Test: Running audit with non-existent data IDs")
    response = requests.post(f"{API_BASE_URL}/audit", params={
        "old_data_id": "invalid-id-123",
        "new_data_id": "invalid-id-456"
    })
    
    if response.status_code == 404:
        print_success("Correctly returned 404 for invalid IDs")
        passed += 1
    else:
        print_error(f"Expected 404, got {response.status_code}")
    
    # Test 3: Get non-existent rule
    total += 1
    print_info("Test: Fetching non-existent audit")
    response = requests.get(f"{API_BASE_URL}/audit/nonexistent-audit-id")
    
    if response.status_code == 404:
        print_success("Correctly returned 404 for non-existent audit")
        passed += 1
    else:
        print_error(f"Expected 404, got {response.status_code}")
    
    print(f"\n{Colors.BOLD}Error Handling Tests: {passed}/{total} passed{Colors.END}")
    return passed == total

def check_backend_health():
    """Check if backend is running"""
    try:
        response = requests.get(f"http://localhost:8000/health", timeout=2)
        return response.status_code == 200
    except:
        return False

def main():
    print_header("AI CONSISTENCY AUDITOR - END-TO-END TEST SUITE")
    
    # Check backend health
    print_info("Checking backend availability...")
    if not check_backend_health():
        print_error("Backend is not running!")
        print_warning("Please start the backend server first:")
        print("  cd backend")
        print("  .\\venv\\Scripts\\python.exe -m uvicorn app.main:app --reload")
        return
    
    print_success("Backend is running\n")
    
    # Run test scenarios
    results = {
        "Scenario 1 (Employee Data)": test_scenario_1(),
        "Scenario 2 (Inventory)": test_scenario_2(),
        "Scenario 3 (No Violations)": test_scenario_3(),
        "Scenario 4 (Error Handling)": test_error_handling()
    }
    
    # Final summary
    print_header("TEST RESULTS SUMMARY")
    
    passed = sum(1 for result in results.values() if result)
    total = len(results)
    
    for scenario, result in results.items():
        status = f"{Colors.GREEN}PASSED{Colors.END}" if result else f"{Colors.RED}FAILED{Colors.END}"
        print(f"  {scenario}: {status}")
    
    print(f"\n{Colors.BOLD}Overall: {passed}/{total} scenarios passed{Colors.END}")
    
    if passed == total:
        print(f"\n{Colors.GREEN}{Colors.BOLD}🎉 ALL TESTS PASSED! 🎉{Colors.END}")
        print(f"{Colors.GREEN}The AI Consistency Auditor is working correctly!{Colors.END}")
    else:
        print(f"\n{Colors.YELLOW}Some tests failed. Review the output above for details.{Colors.END}")

if __name__ == "__main__":
    main()
