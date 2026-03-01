# LinkedIn Poster Agent Skill

## Purpose
Automatically generates and posts valuable content on LinkedIn to generate sales/leads, with human approval required before posting.

## Functionality
- Generates value-first LinkedIn posts (tips, insights, case studies)
- Includes appropriate call-to-action (CTA)
- Creates pending approval request in /Pending_Approval folder
- Waits for human approval before posting to LinkedIn
- Tracks posted content to avoid duplication

## Input Parameters
- Post content (generated or provided)
- Target audience/persona
- Preferred posting time (optional)
- LinkedIn API credentials or session information

## Output
- Creates pending approval file in /Pending_Approval folder
- Posts to LinkedIn after approval
- Updates post tracking to prevent duplicates

## Dependencies
- LinkedIn API access or web automation tools
- Content generation capabilities
- Approval workflow system