# 单点磁化是所有外角变量的齐次 Pick 函数

**有限图推导，待复核。** 铁磁 XY 普通格点任意，允许一批独立的角标签 $a$，每一枚标签通过任意非负场 $h^a$ 接到普通点。所有场都写成这样的标签。记 $H=\sum_a h^a$，$m_i=E_H X_i$，$K_H(i,j)=E_H Y_iY_j$ 是全对齐图中的量。给标签角 $\theta_a$，令 $z_a=e^{\mathrm i\theta_a}$，对普通点 $i$ 写
$$
     F_i(z)=E_z e^{\mathrm i\theta_i},\qquad
                   c_a=(K_H h^a)_i .
$$
可以添加固定不动的正背景标签，角度取零。多条边可接同一标签。以下 $i$ 固定。

## 半平面及端角差的权

$F_i$ 有同时延拓到上半平面乘积的全纯版本，在那里
$$
             \boxed{\qquad \Im F_i(z)\ge0,\qquad
                 F_i(\lambda z)=\lambda F_i(z) . \qquad}            \tag{1}
$$
齐次式在两边有定义时使用。各实正位置均可延拓通过，取非负实值。在全体 $z_a=1$ 处，
$$
                  F_i(\mathbf1)=m_i,\qquad
                  \partial_a F_i(\mathbf1)=c_a,\qquad
                  \sum_a c_a=m_i.
$$

对任意 $0\le\theta_a<\pi$，记 $M=F_i(z)$。则有
$$
 \boxed{\begin{gathered}
       |M-m_i|^2
            \le 2\,\Im M\sum_a c_a\tan(\theta_a/2),\\
           0\le m_i-\Re M\le\sum_a c_a\tan(\theta_a/2),\qquad
            0\le\Im M\le 2\sum_a c_a\tan(\theta_a/2).
        \end{gathered}}                                            \tag{2}
$$
共同反号可换到下半圈，按相应的绝对值理解。特别远端所有角只要在 $[0,\pi-\delta]$，其余各角均保持零，单点第一色缺损便至多为这组端的指定响应乘 $\cot(\delta/2)$。不计所有零角场相互之间和它们同这组端的接触费用。各点的权在同一张全对齐图上计算。

## 添一枚趋零的外端

对固定非零复标签值，依通常复化写标签边权
$$
  \exp\left\{\frac{J}2\left(\frac{z_j}{z_a}+\frac{z_a}{z_j}\right)\right\}
$$
并对内部点作普通圆周积分。所得配分 $Z$ 在全部非零复标签上全纯。由[逐边稳定逼近](../../walsh/finite/site.md#单点条件角的正分式)，当所有标签在开上半平面时无零。确实有限逼近清分母后为正线性形式乘积的指定系数，仍实稳定。极限局部一致，且全取 $\mathrm i$ 的值由共同旋转等于全正配分，故 Hurwitz 排去恒零情形。带插入 $e^{\mathrm i\theta_i}$ 的分子同样全纯。共同变号数的齐次性由每枚内部点的 Fourier 守恒直接得到，也可从整圈共同转动后用解析唯一性。不含端激励的分量给 $F_i=0$。

在 $i$ 另接标签 $r$，强度 $2\epsilon>0$。对固定旧标签和 $\tau$ 在上半平面的紧集内取 $r=\epsilon\tau$。要提取微小根时不直接用指数边，而只将**这条新边**改用一次稳定因子
$$
                     (1+\epsilon z_i/r)(1+\epsilon r/z_i) .
$$
与旧图各边的稳定逼近一起清分母、提取系数后仍有同一无零性。送旧图逼近到极限，除以原配分再乘 $\tau$，得到
$$
             (1+\epsilon^2)\tau+F_i(z)
                               +\epsilon^2\tau^2 E_z e^{-\mathrm i\theta_i}.
$$
在 $\Im\tau>0$ 没有零点。$\epsilon\downarrow0$ 的极限是 $\tau+F_i(z)$，仍无零，故 $\Im F_i(z)\ge0$。这里使用一次因子是为了在 $r$ 与边强同阶时没有高次负幂。正实标签处配分由非负 Fourier 展开为正，插入的分子也非负。最后对真实角求导，得 $\partial_{\theta_a}F_i|_0=\mathrm i (K_H h^a)_i$，即 (1) 后的公式。

## 逐个标签带权的边界不等式

先设 $m_i>0$。对上半平面乘积中的 $z,z'$ 有
$$
     \frac{|F_i(z)-F_i(z')|^2}
          {\Im F_i(z)\Im F_i(z')}
           \le \max_a\frac{|z_a-z'_a|^2}{\Im z_a\Im z'_a}.         \tag{3}
$$
确实用每个坐标各自的半平面自同构转到单位盘，令 $z'$ 对应全零，再将输出也作相同归一。沿一条取到最大模的复直线用 Schwarz 引理。由伪双曲距离的公式及单调变换即得 (3)。非常数时 (1) 在内部严格为正，全常数时齐次性只允许零。

固定所有 $\Im z_a>0$，令 $d_a=|z_a-1|^2/\Im z_a$，$z'_a=1+\mathrm i\epsilon d_a$。由导数公式
$$
        \Im F_i(z')=\epsilon\sum_a c_a d_a+O(\epsilon^2).
$$
乘回 (3) 的分母并送 $\epsilon$ 到零得
$$
              |F_i(z)-m_i|^2\le \Im F_i(z)\sum_a c_a d_a .
$$
对单位圆上的 $z_a=e^{\mathrm i\theta_a}$，$d_a=2\tan(\theta_a/2)$。零角取角度趋零即可。右端给以 $m_i+\mathrm i\sum c_a\tan(\theta_a/2)$ 为心、半径 $\sum c_a\tan(\theta_a/2)$ 的圆盘。再用[完全对齐上界](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)即得 (2)。$m_i=0$ 时插入分子在全一为零，各 Fourier 系数非负故恒零。

## 任意长度的同色正背景

设给定点集 $A$ 的所有真角位于 $[0,\pi-\delta]$，在 $A$ 外施加任意非负纵场 $w$，再增加 $v\ge0$。则逐份真表 $a$ 有
$$
 \boxed{\qquad 0\le
   \log\frac{d(\mu_{w+v})_A}{d(\mu_w)_A}(+)
    -\log\frac{d(\mu_{w+v})_A}{d(\mu_w)_A}(a)
            \le \cot(\delta/2)\int_0^1 v^{\mathsf T} K_{h_t+A} A\,dt .
                      \qquad}                                      \tag{4}
$$
这里 $h_t=w+t v$，$A$ 作为硬端的相位导数理解。上界直接将 (2) 沿 $t$ 积分。注意横向核随 $t$ 下降，不能直接用末时刻的指定混合曲率来上盖这个积分。若 $v$ 逐点至多为 $w$ 的固定倍数，则右侧至多是该倍数乘 $\cot(\delta/2)$ 和 $A$ 与原场中增量支撑部分的指定混合曲率。
