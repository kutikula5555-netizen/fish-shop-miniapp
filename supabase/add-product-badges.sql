-- Выполните один раз в Supabase → SQL Editor → Run
ALTER TABLE products
ADD COLUMN IF NOT EXISTS badges text[] NOT NULL DEFAULT '{}';

COMMENT ON COLUMN products.badges IS
  'Коды бейджей (макс. 2): exclusive, premium, delicacy, smoked_cold, smoked_hot, dried, chilled, fresh';