-- Выполните один раз в Supabase → SQL Editor → Run
ALTER TABLE products
ADD COLUMN IF NOT EXISTS badges text[] NOT NULL DEFAULT '{}';

COMMENT ON COLUMN products.badges IS
  'Коды бейджей на карточке (макс. 2): fresh, delicacy, premium, smoked_cold, smoked_hot';