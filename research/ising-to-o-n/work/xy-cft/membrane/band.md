# 有空间余量时任意代数的模带解析性

**研究推导，待复核。** 本页只用正能量平移、Tomita 式和[预解的图单调性](graphlog.md#两个正交投影的共同部分)。可用于三维最近邻自由 XY 在 $\beta_\chi$ 任一磁聚点的[物理网](../armmotion/boost.md)。不要求光面或平直参考代数。内积第二槽线性，记 $K_N=-\log\Delta_N$。

## 小时间内仍在同一侧

设 $N$ 在平移不变的真空 $\Omega$ 上标准，$U(t)=e^{itA}$ 保真空，$A\ge0$。设 $X$ 为收缩且
$$
              U(t)XU(-t)\in N \qquad (|t|<d).
$$
对 $0<\rho<1/2$，有
$$
        t\longmapsto\Delta_N^\rho U(t)X\Omega
               \quad\text{在复圆盘 }|t|<c_\rho d
                         \text{ 有范数至多 }C_\rho\text{ 的全纯延拓}. \tag{1}
$$
特别任意 $m$ 阶零点导数的范数至多 $C_\rho m!(c_\rho d)^{-m}$。不要求 $U(t)$ 保持 $N$。

用 $P_n$ 记 $\log\Delta_N$ 在 $[n,n+1)$ 的谱投影，$n\in\mathbb Z$。在 $|z|<d$ 内拼接两份向量
$$
   F_n(z)=
   \begin{cases}
       P_n\Delta_N^\rho U(z)X\Omega,&\Im z\ge0,\\
       P_n\Delta_N^{\rho-1/2}J_N U(\bar z)X^*\Omega,&\Im z\le0 .
   \end{cases}
$$
下式的 $J_N$ 反线性，两式在各自半盘全纯，连续到实轴，在实轴的值由 Tomita 式相同。因此拼接后在整盘全纯。上半盘的范数至多 $e^{\rho(n+1)}$，下半盘至多 $e^{(\rho-1/2)n}$，实直径上可同时使用两界。在半径 $d/2$ 的任一半圆盘中，从 $|z|\le c_\rho d$ 读曲边的调和测度可一致取到小于 $\min(\rho,1/2-\rho)$。这是因为缩放后调和测度在直径中心连续且为零。用两常数定理，必要时先同单位向量配对，得
$$
         \|F_n(z)\|\le C e^{-c'_\rho|n|}\qquad (|z|\le c_\rho d).
$$
按 $n$ 求和给 (1)。

## 一次平移可夹住两张切口

现在取空间法向平移 $T(a)$。设 $N_1\subset N_2$ 均标准，满足
$$
                N_2\subset T(h)N_1T(-h),\qquad h>0 .                \tag{2}
$$
令 $X\in N_1,\ Y\in N_2'$ 为收缩。给 $X$ 一份余量 $d_X$，意为在欧氏长度小于 $d_X$ 的任意实**时空**平移下，$X$ 仍在 $N_1$。$Y$ 的余量 $d_Y$ 同样针对 $N_2'$。没有额外余量则取零。令
$$
           c_X=\min(1,\sqrt{h/d_X}),\qquad
           c_Y=\min(1,\sqrt{h/d_Y}),
$$
零余量的因子取一。则
$$
       \boxed{\quad
           |\langle Y\Omega,(K_{N_2}-K_{N_1})X\Omega\rangle|
                                      \le C c_X c_Y .
            \quad}                                                  \tag{3}
$$
矩阵元由[交叉谱 (2)](../selection/score.md#一份交叉读数)给出。该结论对 $\{z<g_i(x)\}$ 的两份下图，$0\le g_2-g_1\le h$，不依赖底图的高度或斜率。若只有平面支撑的几何距离，只须取它的固定小倍数作上述时空余量，由[水平投影](../armmotion/boost.md#水平投影与物理网)即可。

写 $R_s(N)=s/(s+\Delta_N)$，$Q_s=R_s(N_2)-R_s(N_1)\ge0$。若 $d_X\ge 16h$，则 $Q_s[X\Omega]$ 由
$$
      (1-R_s(N_1))[X\Omega]-(1-R_s(N_1))[T(-h)X\Omega]
$$
上盖。每个二次式可将 $\Delta_{N_1}^\rho$ 留在两端，中间的 $\Delta_{N_1}^{1-2\rho}/(s+\Delta_{N_1})$ 的范数至多 $s^{-2\rho}$。对两端向量的差，用 (1) 得到 $C_\rho h/d_X$ 的上盖。确实纯空间法向单位向量可写成两个正时向 $(1,\pm e_z/2)$ 之差，沿两段实线依次移动，每个中间位置仍有固定比例的实平移余量；两个时向生成元均非负。取 $\rho=1/8,3/8$，得到
$$
             Q_s[X\Omega]\le
                   C c_X^2\min(s^{-1/4},s^{-3/4}).                 \tag{4}
$$
若 $d_X<16h$，用 $1-R_s(N_1)$ 在内槽上的直接上盖 $\min(1,1/s)$ 已够。转向 $N_2'\subset N_1'\subset T(-h)N_2'T(h)$，对外槽有相同估计，$s$ 改为 $1/s$。对两个上盖取乘积平方根，沿 $ds/s$ 积分即得 (3)。只用有限位移的夹逼 (2)，不要求 $T(a)$ 对每个中间 $a$ 产生嵌套。

## 还可保留各槽的四分之一模小量

对给定的 $0<\epsilon<1$，若 $d_X\ge16h$，取
$$
        m_X=\sup_{|a|<d_X/2}
             \|\Delta_{N_1}^{1/4}U(a)X\Omega\|,
$$
其中 $a$ 为时空平移。若 $d_X<16h$ 则只取零位移的读数。$Y$ 同理使用 $N_2'$。有
$$
         |\langle Y\Omega,(K_{N_2}-K_{N_1})X\Omega\rangle|
                  \le C_\epsilon c_X c_Y(m_X m_Y)^{1-\epsilon}.      \tag{5}
$$
事实上在 (4) 取 $\rho=(1\pm\epsilon/2)/4$。由谱插值，实位置的两端范数至多 $m_X^{1-\epsilon/2}$。在每条短时向段上由 (1) 也有任意阶导数上盖 $C_l d_X^{-l}$。故一次导数上盖可取 $C_\epsilon m_X^{1-\epsilon}/d_X$，只需在固定小比例的余量内以步长 $c_l d_X m_X^{(1-\epsilon/2)/l}$ 作 $l$ 点插值，选 $l$ 足够大。若 $m_X=0$ 则 $X=0$。对于小余量端，直接在 $1-R_s(N_1)$ 中作同样谱插值，无需导数。外槽同理，仍有可积幂差。这给出 (5)。所选余量可主动减小，故用[小盘读数](quarter.md#只向一侧留下小片)时只要在相应余量的一半内保持所要求的分离即可。
