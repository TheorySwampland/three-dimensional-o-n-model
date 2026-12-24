# 净流二阶增量与三键累积量的联合矩阵

研究推导，待复核。以下在任意有限连通 XY 铁磁图上成立，边强 $J_e>0$。非负同向场可当作到共同鬼点的键。普通边定向一次，用 $e$ 同时表示起点减终点的一单位荷，约定净流出为正。记 $C_d=\cos(d\cdot\theta),S_d=\sin(d\cdot\theta),c_d=\langle C_d\rangle$，荷表总和为零。下面把[相关相位](phase.md)中的净流二阶增量与[三键响应](hadamard.md)放在同一正半定矩阵中，并保留附加荷的交叉项。

## 任意多份荷移动

固定荷 $p$。用 $\mathbb E_a$ 表示权 $\prod_e I_{|n_e|}(J_e)$、散度为 $a$ 的物理整数净流 $n$ 的期望。记

$$
 u_a=\mathbb E_a n,\quad C=\mathbb E_0 nn^{\mathsf T},\qquad
                   D=\mathbb E_p nn^{\mathsf T}-C .
$$

取任意多个荷表 $d$，定义一个以荷表为列的矩阵 $L$ 和实对称矩阵 $W$，

$$
       L_{\cdot,d}=\frac{c_d c_{p+d}}{c_p}(u_{p+d}-u_d),\qquad
       W_{d,f}=\frac{c_{p+d+f}c_{d-f}}{c_p}.
$$

则

$$
            \boxed{\qquad
          \begin{pmatrix}D&L\\ L^{\mathsf T}&W\end{pmatrix}\succeq0 .
                          \qquad}                                    \tag{1}
$$

特别取入 $d=0$，令 $m_d=c_d c_{p+d}/c_p$，有

$$
  \left|v^{\mathsf T}(L-u_p m^{\mathsf T})a\right|^2
   \le v^{\mathsf T}(D-u_pu_p^{\mathsf T})v\,
                 a^{\mathsf T}(W-mm^{\mathsf T})a                   \tag{2}
$$

对实边表 $v$ 和实荷系数表 $a$ 成立。右边第一个因子是两种物理净流**协方差**之差，第二个因子也是半正定的二次型。

在[三个定向数](normal.md#三个定向数)式 (2) 的无向编号重数 $k$ 上，内积取权 $w_k/(Z^2c_p)$。记 $N_a(k)$ 为散度 $a$ 的定向数。令 $P_d=N_{p+2d}$；令 $j_e$ 是所有散度 $p$ 的定向在边 $e$ 上的净流之**和**，没有除 $N_p$。则 $P_d$ 的 Gram 矩阵是 $W$。为算 $\langle j_e,P_d\rangle$，两列定向分别取 $p$ 和 $p+2d$，前一列是物理净流之和，后一列是物理净流之差。故物理两份的散度是 $p+d,-d$，给出 $L_{e,d}$。两列均取 $p$ 时，两份物理净流的散度是 $p,0$，后一份均值为零，因而 $\langle j_e,j_f\rangle=D_{ef}$。这证明 (1)。去掉单位向量 $P_0$ 的投影得 (2)。不应先把 $N_p=0$ 的记录从 $W$ 中删掉再沿用上述等式。

## 对真键取奇差

令 $g_e=c_e$，
$$
  A_{ef}=\langle C_e C_f\rangle,\quad H_{ef}=A_{ef}-g_e g_f,\qquad
  h_e=\langle C_p C_e\rangle/c_p-g_e,\qquad
  B_{ef}=\langle C_p C_e C_f\rangle/c_p-A_{ef}.
$$

记三阶矩阵
$$
         K_{ef}=B_{ef}-g_e h_f-g_f h_e
                =\frac{\langle(C_p-c_p)(C_e-g_e)(C_f-g_f)\rangle}{c_p}.
$$

用 $\odot$ 表示逐项积，$\operatorname{diag}(h)$ 表示以 $h$ 为对角的矩阵。则

$$
 \boxed{\quad
 \begin{pmatrix}
 D-u_pu_p^{\mathsf T} & -C\operatorname{diag}(h)\\
 -\operatorname{diag}(h)C &
 H\odot D-C\odot K+
        \operatorname{diag}\big(J_e(g_e B_{ee}-A_{ee}h_e)\big)
 \end{pmatrix}\succeq0 .
 \quad}                                                             \tag{3}
$$

特别，对角改动的 $B_{ee}$ 可用二次谐波的归一响应 $\operatorname{Cov}(C_p,C_{2e})/(2c_p)$ 代入。这个矩阵里第三阶项与真空整数净流二点逐项相乘，其符号取决于边向。不可去掉这个因子直接读成三阶累积量矩阵的界。

证明时用 (1) 的向量，令 $U_e=(P_{-e}-P_e)/2$，再置 $V_e=J_e U_e-g_e j_e$。记 $I_{ef}=\langle S_e S_f\rangle$，$I'_{ef}=\langle C_p S_e S_f\rangle/c_p-I_{ef}$。对边相位求一、二阶导有

$$
 \begin{aligned}
   c_p u_{p,e}&=J_e\langle S_p S_e\rangle,\\
   C_{ef}&=\delta_{ef}J_e g_e-J_e J_f I_{ef},\\
   D_{ef}&=\delta_{ef}J_e h_e-J_e J_f I'_{ef}.
 \end{aligned}
$$

将 $W$ 中四个乘积合并，得到

$$
         \langle U_e,U_f\rangle= I_{ef} B_{ef}-A_{ef}I'_{ef}.
$$

具体地，$c_{e-f}=A_{ef}+I_{ef}$ 配 $(c_{p+e+f}+c_{p-e-f})/(2c_p)=A_{ef}+B_{ef}-I_{ef}-I'_{ef}$，再减去把 $f$ 换为 $-f$ 的乘积后除以二。

对于混合项，利用 $I_{l-1}(J)-I_{l+1}(J)=2l I_l(J)/J$，将 $n_f$ 从带荷和式换成两个移荷项，得

$$
 \frac{c_{p-f}u_{p-f,e}-c_{p+f}u_{p+f,e}}{2c_p}
     =\frac{\mathbb E_p n_e n_f}{J_f}-\delta_{ef}(g_f+h_f).
$$

同式在 $p=0$ 给 $-g_f u_{f,e}=C_{ef}/J_f-\delta_{ef}g_f$。代入 $L$ 后有

$$
        \langle j_e,J_f U_f\rangle=g_f D_{ef}-h_f C_{ef},\qquad
        \langle P_0,J_f U_f\rangle=g_f u_{p,f}.
$$

故 $V_f$ 与 $P_0$ 正交，和 $j_e$ 的内积为 $-h_f C_{ef}$。最后用

$$
  \langle J_e U_e,J_f U_f\rangle=
       A_{ef}(D_{ef}-\delta_{ef}J_e h_e)
                  +(\delta_{ef}J_e g_e-C_{ef}) B_{ef}
$$

展开 $\langle V_e,V_f\rangle$，就是 (3) 的右下块。取 $j_e-u_{p,e}P_0,V_f$ 的 Gram 矩阵即证。

## 为什么引入多个荷表

在 $p=x-y$ 和 $d=y-j$ 时，(1) 的单列给

$$
  \frac{G_{xj}^2G_{yj}^2}{G_{xy}}
       (v\cdot(u_{x-j}-u_{y-j}))^2
                  \le v^{\mathsf T}Dv\ c_{x+y-2j}.
$$

这里 $G_{xy}=c_{x-y}$。多列时可保留 $G_{jk}c_{x+y-j-k}$，也可用 (2) 减去投影。后者左边的向量是电流对三段荷移动不满足可加性的误差。若 $v$ 是梯度，该误差和右边第一个因子都为零。因而本式直接控制的是环流，梯度方向仍须另找输入。单个靠近 $j$ 的键和单列的量级与[四腿行列式](../../../ising-to-o-n/work/infrared/sharpness/charge.md)中二荷损失相近。

这里净流的总对角增量确实可在假设温带内支付。逐份无向总重数对 $e$ 上 $k_e$ 个编号的平均方向用 Cauchy，$D_{ee}$ 不超过给定总表的平方响应再乘 $k_e$ 后的平均。在全图齐次紧温带和普通 $p=x-y$ 下，可只对 $k_e\le \log^2 R$ 使用这一比较。另一部分在 $O(R^3)$ 个指定键上之和小于任意负幂。事实上带荷物理流和真空各自在一键上总重数的指数矩由把该键增为固定倍数后的配分比控制，至多 $C/G_{xy}$。在假设温带上 $|x-y|\asymp R$ 有 $1/G_{xy}=O(R^{3/2})$，见[二点倒数和](../../../ising-to-o-n/work/infrared/inverse.md#结论)。因此由[温度积分](route.md#选择尺度)，对几乎处处温度在二进半径上有 $\sum_{e\subset Q_{2R}}D_{ee}\lesssim_\beta(1+\log R)^5$，先在充分大自由盒上计算再送盒极限。
