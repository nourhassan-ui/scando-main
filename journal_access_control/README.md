# Journal Access Control Module

This module provides granular control over which accounting journals a user can access in Odoo.

## Features

- **Simple Design**: Adds a many2many field to user profiles for selecting allowed journals
- **Record Rules**: Controls visibility of journals, journal entries, and journal items
- **Flexible Access**: 
  - If no journals are selected → user has access to all journals
  - If specific journals are selected → user is restricted to only those journals

## Installation

1. Copy the `journal_access_control` folder to your Odoo addons directory
2. Update the apps list in Odoo
3. Install the "Journal Access Control" module

## Configuration

1. Go to **Settings > Users & Companies > Users**
2. Edit a user
3. Navigate to the **Journal Access** tab
4. Select the journals this user should have access to
5. Save the user

## How it Works

The module uses Odoo's record rules to enforce access control at the database level:

- **Journal Access Rule**: Controls which journals users can see and access
- **Journal Entry Access Rule**: Controls which journal entries users can create, read, update, and delete
- **Journal Item Access Rule**: Controls which journal items (account move lines) users can access

All rules use the same logic: users can only access records if the journal is in their allowed list, or if their allowed list is empty (which grants full access).

## Technical Details

- Extends `res.users` model with `allowed_journal_ids` field
- Creates record rules for `account.journal`, `account.move`, and `account.move.line` models
- Rules apply to the `account.group_account_user` group
- Uses domain filtering with OR logic for flexible access control

## Uninstallation

Simply uninstall the module from the Apps menu. All added fields and rules will be removed automatically.
