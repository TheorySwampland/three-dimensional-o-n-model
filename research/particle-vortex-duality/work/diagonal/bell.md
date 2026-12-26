# 宽平面波下的磁通方差与角响应

**研究推导，待复核。** 接[局部标量 Hessian](remainder.md#结论和次序)，取其 $a,g,t_h,m,B,n_0,V,N_\psi,\psi,b$，同一固定物理内盒及 $N>h$。细面协方差写为 $\Sigma$，$P$ 为恰当形式投影。取
$$
      w_{q,x,i}=b_i\psi((x-z)/n_0)e^{imq\cdot(x-z)},\qquad
      v_q=D_1w_q,\qquad B_s=s^{-1/2}\mathcal Q_s,\quad
                               s=5^{N-h}.
$$
复窗均取实部与虚部两个方差之和。用星号识别面和对偶键，下式保留了投影的精确二次型。

## 结论

在每层 $t_h=2Be^2/a$ 用共同容许周期和配平中心，取任一相应热力学聚点。对任一 $A\in C_c^\infty(\mathbb R^3\setminus\{0\})$，
$$
 \boxed{\quad
 \int A(q)\frac{(B_s^*v_q,(P-\Sigma)B_s^*v_q)}{g^2m N_\psi}\,dq
  =\int A(q)|\Pi_T(q)b|^2\Pi_1(|q|^2)\,dq
             +O_{A,\psi}(B^{-1})+o_B(1).
 \quad}                                                             \tag{1}
$$
$\psi$ 非零，$|b|\le1$。$o_B$ 在任一预定的充分大紧段和全部 $N>h$ 中随 $h\to\infty$ 一致。左边的 $\Sigma$ 只需周期聚点，不要求该质量在这一细层只有一份态。下文用到水平为 $h$ 的标量条件积分，**不**把左边换为已取连续极限的读数。

## 分部积分保留的平方

取[额外冻结标量的角变分 (4)](../gauge/defect.md#额外冻结标量)。令 $E$ 表离散无孔事件，$D_w$ 为含纯角守卫的总负对数沿 $U\exp(i\tau g w)$ 的一次导数，$D$ 内标量以外都已固定。令 $O_w=(X_h,D_1w)$，处处取真粗面，$k_D$ 如[局部标量 Hessian](remainder.md#结论和次序)。这两个读数都对 $w$ 线性，复方向取线性延拓。则
$$
 \begin{aligned}
  \mathbb E\mathbf1_E\Re(\overline{O_w} D_w)
       &=\mathbb P(E)\|D_1w\|^2,\\
  \mathbb E\mathbf1_E |D_w|^2
       &=\mathbb P(E)(w,H_s w)+g^2 k_D(w)+o_B(g^2m V).
 \end{aligned}                                                       \tag{2}
$$
这里 $w=w_q$，在 $q$ 紧集一致。写 $H_s$ 为纯 Maxwell 粗键 Hessian。第一式在 $E$ 上以主支读取真面。第二式角乘子的额外二阶导数按[平坦乘子的矩](../current/patch.md#两种角乘子)取任意高幂，支撑有 $O(V)$ 个站仍可吸收。可在有限环面内用局部坐标直接定义任意实频率。

由[纯角的变分式 (8)](../current/heavy.md#纯角能量的长波归一)，$C_s=B_s P B_s^*$，
$$
 \begin{aligned}
       0\le \|D_1 w\|^2-(D_1w,C_s D_1w)
             &\le(w,H_s w)-\|D_1 w\|^2\\
             &\le C\|\nabla D_1w\|^2\le C_{A,\psi}\,m^4 V .
 \end{aligned}
$$
因 $m=\sqrt{2B}g$，固定紧段上 $m^4 V=o_B(g^2 m V)$。用 $\mathbb P(E^c)$ 小于任意幂和真面次高斯性，展开一次平方即得
$$
 \begin{aligned}
 (D_1w,C_s D_1w)-\mathbb E|O_w|^2
    &=g^2 k_D(w)-\mathbb E\mathbf1_E|D_w-O_w|^2+o_B(g^2m V).
 \end{aligned}                                                       \tag{3}
$$
左边在热力学极限就是 (1) 分子，因 $X_h=B_s X_N$，有限支模板的纯角项按[折回和](projection.md#有限环面)收敛。第一项在 (1) 中所给的贡献已由[剩余方差 (1)–(2)](remainder.md#结论和次序)算出。主频换最近周期频率时，先固定 $h,N$ 送体积，有限支内所有误差都消失。平面波迹的频率估计在固定紧频带一致，故可对 $q$ 积分。

## 只在频带上拼接局部估计

令 $\mathcal R(w)=\mathbf1_E(D_w-O_w)$。对中心 $y$ 在内盒、$\chi$ 固定光滑紧支，沿用[局部平方估计 (6)](../gauge/defect.md#回到无标记的局部观测)，
$$
       \mathbb E|\mathcal R(\chi(m(\cdot-y)))|^2
                      \le C_\chi g^4 m^{-4}+o_B(g^4 m^{-4}).        \tag{4}
$$
这一步只有局部尺度 $m^{-1}$，去掉该处的 $\sqrt m$。说明所需的一致性。

* 内部变分只读略小于 $I$ 的同一固定物理盒，所有中心至其外仍有固定物理余量。无孔表取同一 $E$，外围标量冻结在同一 $D^c$。用[真实微分比较](../gauge/smooth.md#结论)将含 $g$ 的角导数换为无折叠表的导数，去掉 $D$ 外标量的误差为 $C_B g^{-C}e^{-c m/a}$。这些估计和真实粗面、标量的[失败概率](../guard/half.md#结论)都对每个 $N>h$ 有效。
* [实角与低频观测 (2)–(3)](../gauge/observation.md#结论)的证明只在上述固定盒内引入纵向高斯和条件高斯源。源的二阶界 (7) 使用真粗面的次高斯性及离散 Dirichlet 逆，随后在原增广律上将局部作用舍入至[辅助角积分](../gauge/auxiliary.md#有低频观测的角积分)，用[条件角导数估计](../gauge/score.md#结论)。舍入仍只用前项相同的有限层比较，另两项都是粗格上的不等式。因而无需先送 $N$。尤其不调用将真面换为连续磁通的步骤。
* 常数在共同紧支的光滑有界族上一致。条件角导数证明将每个分量乘在同一紧支梯度上，只用[乘子的两阶差](../gauge/score.md#梯度方程与加权源)及支撑半径。纯角导数差亦只用两阶差。角坐标替换前的点界依赖测试上确界。

取一份实光滑紧支 $\xi$ 使 $\sum_{j\in\mathbb Z^3}\xi(x-j)=1$。令 $M=\lceil1/m\rceil$，$z_j=z+Mj$，拆成
$$
 \begin{aligned}
   w_q&=\sum_j e^{imq\cdot(z_j-z)}\,w_{j,q},\\
   w_{j,q}(x)&=\chi_{j,q}(m(x-z_j)),\\
   \chi_{j,q}(u)&=b\,\xi(u/(mM))\,
             \psi((z_j-z)/n_0+u/(m n_0))e^{iq\cdot u}.
 \end{aligned}
$$
只取可能非零的 $O_\psi(m^3 V)$ 项。$m n_0\to\infty$，故在 $q$ 紧集上，$\chi_{j,q}$ 连同至四阶 $q$ 偏导属于上述有界族。固定中心对 $j,k$，积分
$$
       \int e^{imq\cdot(z_j-z_k)} A(q)
                \mathbb E[\mathcal R(w_{j,q})
                        \overline{\mathcal R(w_{k,q})}]\,dq .
$$
对相位用 $(1-\Delta_q)^2$ 分部积分，其余各导数以 (4) 和 Cauchy–Schwarz 估计。所得模至多
$$
       C_{A,\psi}(1+|j-k|)^{-4}
                   \big(g^4 m^{-4}+o_B(g^4m^{-4})\big).
$$
对两中心求和，(3) 中第二项的积分绝对值至多
$C_{A,\psi}g^4 V/m+o_B(g^4V/m)$。除以 $g^2 m N_\psi$ 后就是 $O_{A,\psi}(1/B)+o_B(1)$。至此得 (1)。这一步没有把两枚局部条件读数的协方差假定为小量。支撑大于 $m^{-1}$ 后，逐个频率直接用三角不等式会多损失一次块数。
