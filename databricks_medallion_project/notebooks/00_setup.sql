-- Databricks notebook source
-- Phase 0 (remainder) — run this in the SQL editor, attached to your SQL
-- Warehouse, before uploading any files.
--
-- The SQL editor auto-detects the ":catalog" reference below and shows its
-- own parameter box for it (type the value there, e.g. supply_chain_project_stg
-- or supply_chain_project_prod) — no CREATE WIDGET needed here, that command
-- is notebook-only and errors in the SQL editor.

-- COMMAND ----------

CREATE CATALOG IF NOT EXISTS IDENTIFIER(:catalog);

-- COMMAND ----------

CREATE SCHEMA IF NOT EXISTS IDENTIFIER(:catalog || '.bronze');
CREATE SCHEMA IF NOT EXISTS IDENTIFIER(:catalog || '.silver');
CREATE SCHEMA IF NOT EXISTS IDENTIFIER(:catalog || '.gold');

-- COMMAND ----------

CREATE VOLUME IF NOT EXISTS IDENTIFIER(:catalog || '.bronze.raw_files');

-- COMMAND ----------

-- Sanity check — should show 3 schemas
SHOW SCHEMAS IN IDENTIFIER(:catalog);
