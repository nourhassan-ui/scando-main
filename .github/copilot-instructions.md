# Scando Odoo Module Development

This repository contains three Odoo modules for business process management, accounting access control, and project portfolio management. Always reference these instructions first and fallback to search or bash commands only when you encounter unexpected information that does not match the info here.

## Working Effectively

### Bootstrap and Setup Environment
- Install system dependencies:
  - `sudo apt update && sudo apt install -y postgresql postgresql-contrib`
  - `sudo systemctl enable postgresql && sudo systemctl start postgresql`
  - `sudo -u postgres psql -c "CREATE ROLE $(whoami) WITH LOGIN SUPERUSER;"`
  - `pip3 install flake8 pylint lxml[html_clean]`

### Install and Run Odoo 16.0
- **NEVER USE SYSTEM ODOO** - The Ubuntu package has dependency conflicts with lxml
- Install from source:
  - `cd /tmp && git clone https://github.com/odoo/odoo.git --depth 1 --branch 16.0`
  - `cd /tmp/odoo && pip3 install -r requirements.txt` -- takes 2-3 minutes. NEVER CANCEL.
- Test installation: `cd /tmp/odoo && python3 odoo-bin --version` (should show "Odoo Server 16.0")

### Build and Test the Modules
- **CRITICAL KNOWN ISSUE**: All XML view files use `<list>` tags which are invalid in Odoo 16. Must be changed to `<tree>` tags.
- Test module syntax: `python3 -m py_compile [file.py]` -- takes ~0.05 seconds per file
- Test module installation:
  - `createdb test_db_name`
  - `cd /tmp/odoo && python3 odoo-bin -d test_db_name --addons-path=/home/runner/work/scando/scando --init=module_name --stop-after-init --test-enable`
  - **scando_bpm**: FAILS due to `<list>` tags in XML views
  - **journal_access_control**: WORKS - takes 7-8 minutes. NEVER CANCEL. Set timeout to 10+ minutes.
  - **scando_space**: Expected to fail due to same XML issue

### Validation and Linting
- Always run linting before committing changes:
  - `flake8 /home/runner/work/scando/scando --max-line-length=120 --exclude=__pycache__ --count` -- takes ~0.3 seconds
  - Current status: 205 linting issues (mostly whitespace and unused imports)
- Fix XML view syntax before any module installations:
  - Find all: `grep -rn "<list>" /home/runner/work/scando/scando --include="*.xml"`
  - Replace `<list>` with `<tree>` and `</list>` with `</tree>` in all view files

## Module Structure

### scando_bpm (Main Application)
- **Name**: "Vigor" - Business Process Management
- **Purpose**: Process Classification Framework Management
- **Dependencies**: base, mail
- **Key Models**: PCF, Categories, Groups, Processes, Activities, Business Lines, Operations Reviews
- **Status**: XML views need `<list>` → `<tree>` conversion

### journal_access_control
- **Purpose**: Granular control over accounting journal access
- **Dependencies**: base, account
- **Status**: Working module, installs successfully
- **Key Feature**: Adds many2many field to users for journal selection

### scando_space
- **Purpose**: High-level portfolio management for project Plans
- **Dependencies**: base, mail, project
- **Status**: XML views need `<list>` → `<tree>` conversion

## Common Development Tasks

### Before Making Changes
1. Always run syntax check: `python3 -m py_compile [modified_files]`
2. Always run linting: `flake8 [modified_files] --max-line-length=120`
3. Fix any XML view syntax issues if modifying views

### Testing Your Changes
1. Create a test database: `createdb test_changes`
2. Install module with tests: `cd /tmp/odoo && python3 odoo-bin -d test_changes --addons-path=/home/runner/work/scando/scando --init=module_name --stop-after-init --test-enable`
3. **NEVER CANCEL** - Module installation takes 7-10 minutes. Set timeout to 15+ minutes.

### Manual Validation Scenarios
After making changes, always test these scenarios:
1. **Module Installation**: Verify module can be installed without XML parsing errors
2. **View Loading**: If modifying views, ensure they load in Odoo interface
3. **Model Operations**: Test creating, reading, updating records through the Odoo interface
4. **Access Control**: For journal_access_control, test user access restrictions work correctly

### Common Commands Reference
```bash
# Repository root structure
ls -la /home/runner/work/scando/scando/
# Output: README.md, .gitignore, journal_access_control/, scando_bpm/, scando_space/

# Check Python syntax (all modules)
find /home/runner/work/scando/scando -name "*.py" -exec python3 -m py_compile {} \;

# Full linting report
flake8 /home/runner/work/scando/scando --max-line-length=120 --exclude=__pycache__ --statistics

# Find XML view syntax issues
grep -rn "<list>" /home/runner/work/scando/scando --include="*.xml"
```

## Known Issues and Workarounds

### XML View Syntax Error
- **Problem**: All view files use `<list>` instead of `<tree>` tags
- **Solution**: Replace all `<list>` with `<tree>` and `</list>` with `</tree>`
- **Files affected**: All files in */views/*_views.xml

### System Odoo Installation
- **Problem**: Ubuntu's odoo-16 package has lxml dependency conflicts
- **Solution**: Always use Odoo from source in /tmp/odoo

### Linting Issues
- **Current count**: 205 issues (mostly formatting)
- **Common issues**: Trailing whitespace, unused imports, line length > 120 chars
- **Always fix** before committing code changes

## Time Expectations
- **Python syntax check**: ~0.05 seconds per file
- **Full repository linting**: ~0.3 seconds
- **Odoo dependency installation**: 2-3 minutes. NEVER CANCEL.
- **Module installation with tests**: 7-10 minutes. NEVER CANCEL. Set timeout to 15+ minutes.
- **Database creation**: ~1 second

## License Information
- **scando_bpm**: LGPL-3 (specified)
- **journal_access_control**: Missing license (defaults to LGPL-3)
- **scando_space**: Missing license (defaults to LGPL-3)