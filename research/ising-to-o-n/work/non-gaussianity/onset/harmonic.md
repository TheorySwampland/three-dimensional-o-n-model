# 不同条数的平行角桥在同一处的占时矩阵

**研究推导，待复核。** 取有限零场铁磁 XY 图，顶点平方半径 $q\ge0$ 任意。固定 $i,k$，记
$$
      C_n(q)=\widehat{z_i^n\bar z_k^n},\qquad
      z_v=\sqrt{q_v}e^{\mathrm i\theta_v},\qquad C_0=1,\quad F=C_1 .
$$
取一格点 $j$，包括 $i,k$ 本身。对 $n$ 条同表 $i\to k$ [指定角桥](../traceaxis/active.md#普通链的绝对时间)的未归一测度 $\Pi_n$，置
$$
   D_n=n!V_n(j)=n!\int\sum_{\alpha=1}^n T_j(P_\alpha)\,d\Pi_n,
   \qquad D_0=0 .
$$
这里 $\Pi_n$ 的质量是 $C_n/n!$。可对 $j$ 取任何非负加权和，右端的时间同时加权。

## 带标记的差

在任一张同奇偶正整数表上，有
$$
  \boxed{\qquad
      \big[C_b D_a-C_aD_b\big]_{m,n}\succeq0,\qquad
                 a=(m+n)/2,\quad b=|m-n|/2 .
       \qquad}                                                     \tag{1}
$$
例如，
$$
              |F D_2-C_2D_1|^2\le D_3D_1 .                        \tag{2}
$$
这保留了标记，且没有分离条件。与[带标记的二臂到三臂](../fock/ratio.md#加入一条平行臂)相比，还存在相消项 $C_2D_1$。

先取任意 $q'\le q$。把两张表记为两张角图，其耦合为 $K_{uv}=J_{uv}\sqrt{q_uq_v}$ 和相应的 $K'_{uv}\le K_{uv}$。以 $A_n,B_n$ 记不含标签半径的两份矩，故 $C_n(q)=h^n A_n,\ C_n(q')=l^n B_n$，$h=\sqrt{q_i q_k}\ge l=\sqrt{q'_i q'_k}$。有
$$
                    [A_a B_b\pm A_b B_a]_{m,n}\succeq0 .
$$
事实上用两份独立均匀角 $\alpha,\delta$ 生成两份均匀角 $\alpha-\delta,\alpha+\delta$，耦合的合并指数在每条边上为
$$
 (K_{uv}+K'_{uv})\cos\nabla_{uv}\alpha\cos\nabla_{uv}\delta
     +(K_{uv}-K'_{uv})\sin\nabla_{uv}\alpha\sin\nabla_{uv}\delta .
$$
展开即为同一实函数在两组角上的乘积之非负和。以 $2\cos(m(\alpha_i-\alpha_k))\cos(n(\delta_i-\delta_k))$ 及对应的正弦乘积测试，积化和差给出所示两矩阵。正弦乘积对应减号，矩阵指标同奇偶使两张原图中只出现整数荷。展开在固定图上绝对可积。

恢复半径。可设 $h>0$，置 $t=l/h$。两个矩阵 $[t^b\pm t^a]$ 都半正定。取独立单位方差、均值零的实变量 $\xi_n$，从 $Y_0=\xi_0$ 起令 $Y_n=\sqrt t\,Y_{n-1}+\sqrt{1-t}\,\xi_n$。协方差是 $t^b$，去掉起点变量的贡献便是 $t^b-t^a$，加一份则得 $t^b+t^a$。于是
$$
 \begin{aligned}
  C_a(q)C_b(q')-C_b(q)C_a(q')
    &=\tfrac12 h^{(m+n)/2}
      \big[(t^b+t^a)(A_aB_b-A_bB_a)\\
    &\hspace{31mm}+(t^b-t^a)(A_aB_b+A_bB_a)\big]
 \end{aligned}
$$
是半正定矩阵的逐项积之和。这里 $0^0=1$。

最后取根闭迹 $P:j\to j$，$q'=q-T(P)$，用[根闭迹的时间衰减](../traceaxis/active.md#时间衰减)，
$$
              \int[C_a(q)-C_a(q')]\,d\mu^q_{jj}(P)=D_a.
$$
确实先读 $a$ 臂再读根闭迹时，后者的质量恰为 $q_j$ 减去诸臂在 $j$ 的总时间。将两图的矩阵按根闭迹积分即得 (1)。

## 只余一个比例区间

在 $0\le q\le1$，考察 $F D_2>0$ 的表。由 (2) 有 $D_1>0$，置
$$
               \tau=\frac{F D_2}{C_2D_1},\qquad
               e=\frac{D_3}{F^5 D_2}.
$$
则
$$
  \boxed{\qquad
        \frac{(\tau-1)^2}{\tau}
                  \le e\,\frac{F^4}{C_2}\le e .
        \qquad}                                                     \tag{3}
$$
末步用同表的[双角比较](../slow/angle.md#有限图) $C_2\ge F^4$，含半径时仍成立。因此若三臂所需估计亏了固定幂，二臂与一臂**按各自质量归一后的总时间均值**之比反而以幂速度趋一。这比要求三臂和二臂的归一化命中率可比要弱，后者在[多通道图](../fock/ratio.md#归一化的平行臂命中率没有常数比较)上会失败。

具体地，对 $0<\delta<1$，只要 $|\tau-1|\ge\delta$ 就有 $F^5 V_2\le 6\delta^{-2} V_3$。当 $\tau\in[1/2,2]$ 时，可以把待证量 $F^5 V_2$ 以 $F^4 C_2 V_1$ 代替，只差绝对常数。这里 $2V_1=\widehat{z_j^2\bar z_i\bar z_k}$ 已是无路径限制的同号角矩。此范围内，(1) 仍未证明三臂下界。
