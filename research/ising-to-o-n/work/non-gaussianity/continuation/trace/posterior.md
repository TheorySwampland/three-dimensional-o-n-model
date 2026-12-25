# 从单层的振幅信息量排除双层余迹

**研究推导，待复核。** 取[双层极点](../planes/pressure.md#假设与尺度)的 $N=3,4$、三维方窗、二点平方尾条件和单层四阶亏损趋零假设。下面给出一个只用**单层正磁场**的充分条件。通过它可以消去[空间磁化稿](../modes/flat.md#跨层二点的全部非主特征值)尚未控制的全部余迹。尚未从临界格点证明该条件。

## 单层实验

沿用 $Y,K,v,M,d,\eta=d^{1/4},W,U,D,F$ 的记号。所有振幅条件先在充分大的有限偶周期图上作。亦即先在端点态选择方窗和归一化，再按每个窗把周期图取到足够大，同时逼近所用的固定窗矩及有界连续测试。可以在这些有限图上重新计算 $K,v,\eta$，令重新计算的 $\eta$ 与原值比趋于一。因为每个固定窗的主特征值简单、亏损严格正，且图的大小可随窗任意加快，所用的[投影极点估计](../../../dimer-hit/projected.md#记号与结论)、[矩阵极限](../planes/pressure.md#矩阵极限)和秩一主项均可随窗作这种对角逼近。具体只需相应矩、配分及其零附近导数达到趋零的绝对误差，弱极限用可数确定族，有限矩阵的逐项上下界可将常数略放宽。以下给出的**额外条件**只需在一条如此选择的对角列上满足。全图指这张有限图，不将给定窗内振幅后的两块角度当成独立的。

在内部空间选一块 $J$，其维数 $k$ 和正交补 $I$ 的维数 $m$ 都至多二。$N=3$ 时任选 $k=1,2$ 之一，$N=4$ 时 $k=2$。令 $e_1\in J$，给单层施加正场
$$
        h M^1,\qquad h=t/\eta,\quad t>0 .
$$
以 $\mathbb P_h$ 表示此时的概率，$\mathbb P_0$ 表示零场。仅观测
$$
 r=(|\operatorname{proj}_J s_i|^2)_{i\text{ 在全图}},
 \qquad
 \ell_t(r)=\frac{\mathbb E_0[e^{h M^1}\mid r]}{\mathbb E_0 e^{h M^1}}.
$$
于是 $\ell_t$ 是此观测的似然比。场在所读块内，换到该块任何单位方向都给相同的似然。以下条件只对**一个**指定块 $J$ 要求。

**结论。** 若对 Lebesgue 几乎处处固定 $t>0$ 有
$$
       \boxed{\qquad \eta\ell_t(r)\ \longrightarrow\ 0
                          \quad\text{于 }\mathbb P_{t/\eta}\text{ 概率},\qquad}      \tag{1}
$$
则
$$
  \boxed{\qquad
       \eta^2\mathbb E_W(W-U)\longrightarrow0,\qquad
       \frac{\eta^N}{D^N}\mathbb E_0^{\otimes2}e^W
         \longrightarrow (2\pi)^{-N/2}\int_{\mathbb R^N}F(|u|^2)\,du .
         \qquad}                                                     \tag{2}
$$
此处固定了 $F$ 收敛的子列。第一式还给出[极点稿](../planes/pressure.md#只需余迹在极点尺度下消失)所述的联合极限。条件 (1) 允许似然比在观测后的典型样本上发散。例如相对熵 $\mathbb E_h\log\ell_t=o(\log(1/\eta))$ 即充分，因为 $\mathbb E_h(\log\ell_t)_-\le 1/e$。

再给出不涉及似然比的充分条件。记
$$
  a=(|s_i^1|)_{i\text{ 在全图}},\qquad
  m_h(a)=\mathbb E_h[M^1\mid a].
$$
若对几乎处处固定 $t>0$ 有
$$
       \boxed{\quad
         \operatorname{Var}_{t/\eta}(m_{t/\eta}(a))
                          =o\big(\eta^2\log(1/\eta)\big),
         \quad}                                                       \tag{3}
$$
则 (1) 成立。两种分量数都可只研究给定 $a$ 后的 Ising 符号。

## 投影块给出的罕见事件

在两层独立的原始零场律 $\mathbb P$ 下写 $W=W_I+W_J$，$U=U_I+U_J$，下标指只取相应块的内积。$\mathbb Q_B$ 表示按 $e^{W_B}$ 归一的概率，$\mathbb Q^0_B$ 表示按 $e^{U_B}$ 归一的概率，$B=I,J$。$\mathbb Q$ 表示按全耦合 $e^W$ 归一的概率。令 $R_B=W_B-U_B$。

由[投影极点有限图 (2)](../../../dimer-hit/projected.md#略超临界的余迹)在 $q=1$ 的结论，
$$
 0\le\mathbb E_{\mathbb Q_B}R_B\le C,\qquad
 D_{\rm KL}(\mathbb Q_B\Vert\mathbb Q^0_B)\le C .
$$
且 $\mathbb E_{\mathbb Q_B}e^{-R_B}\le1$，因为把双层同矩张量内积中的空间恒等核换成 $vv^{\mathsf T}$ 只会降低每阶系数。于是 $\mathbb E_{\mathbb Q_B}|R_B|\le C+2$。从而
$$
       \mathbb Q_I\{|\eta^2R_I|>\delta\}\le C_\delta\eta^2 .
                                                                        \tag{4}
$$

记两层的振幅表为 $r,r'$，定义
$$
    L_B(r,r')=\frac{\mathbb E[e^{W_B}\mid r,r']}{\mathbb E e^{W_B}} .
$$
给定这对表后，$I,J$ 两组角度独立。$L_J$ 随这对表逐项递增，$L_I$ 逐项递减，见[两块振幅比较](../planes/pressure.md#两块的联合密度比较)。用 $\mathbb E_{\mathbb Q_I}$ 观察 $I$ 块与表时，再乘 $L_J/c$ 就得到 $\mathbb Q$ 下同一观测的律，其中
$$
 c=\mathbb E L_I L_J
    =\frac{\mathbb E e^W}{(\mathbb E e^{W_I})(\mathbb E e^{W_J})}
       \ge c_0>0 .
$$
下界来自[全耦合主项下界](../planes/pressure.md#矩阵极限)和[投影剖面 (3)](../../../dimer-hit/projected.md#记号与结论)。对任意 $A>0$，因 $L_J\mathbf1_{\{L_J>A\}}$ 仍递增，振幅 FKG 给
$$
 \mathbb E_{\mathbb Q_I}L_J\mathbf1_{\{L_J>A\}}
   \le\mathbb E L_J\mathbf1_{\{L_J>A\}}
   =\mathbb Q_J(L_J>A).
$$
将 $L_J$ 在 $A=b/\eta^2$ 处截断，并用 (4)，得
$$
  \boxed{\quad
  c_0\mathbb Q\{|\eta^2R_I|>\delta\}
         \le C_\delta b+\mathbb Q_J\{\eta^2L_J>b\}.
  \quad}                                                               \tag{5}
$$
这里没有要求余迹事件随振幅单调。若 $\eta^2L_J\to0$ 于 $\mathbb Q_J$ 概率，则先送窗长再令 $b\downarrow0$ 即得 $\eta^2 R_I\to0$ 于 $\mathbb Q$ 概率。全耦合律有内部旋转不变性，因此可换成任意同维的 $I$。将所有坐标 $m$ 维块相加，每个轴出现相同的正次数，得 $\eta^2(W-U)\to0$ 于 $\mathbb Q$ 概率。由[矩阵指数矩及磁化高阶矩](../planes/pressure.md#只需余迹在极点尺度下消失)有一致可积性，再用该文 (8) 即得 (2)。

## 单层实验排除投影块的稀有振幅

有一个局部版本。取任意开集 $O\subset(0,\infty)$，只要求 (1) 在 $O$ 内几乎处处成立。对任意**只看两份振幅表**的事件列 $H_R$，只要 $\mathbb P(H_R)=O(\eta^2)$，则对紧集 $C\subset O$，
$$
 \begin{aligned}
 \mathbb Q_J^0(H_R,\ \eta|M_J|\in C)&\to0,\\
 \mathbb Q_J(H_R,\ \eta|M_J|\in C)&\to0 .
 \end{aligned}                                                      \tag{7}
$$
这里 $M_J$ 为第一层磁化 $M$ 投影到 $J$ 块。第一步用[秩一辅助场积分](../../../dimer-hit/projected.md#临界窗口)并去掉不超过一的差模式因子。令 $\mathbb P_{u/\eta}$ 为单层按向量场 $u\cdot M_J/\eta$ 倾斜的概率，则第一行左侧至多为
$$
 \int_{\mathbb R^k}w_R(u)
         \mathbb P_{u/\eta}^{\otimes2}(H_R,\ \eta|M_J|\in C)\,du,
 \qquad
 w_R(u)=\frac{\pi^{-k/2}\eta^{-k}}{\mathbb E e^{U_J}}
                   e^{-2\psi(|u|/\eta)} ,
$$
其中 $\psi(h)=h^2/2-\log\mathbb E_0 e^{hM^1}$。同一积分的渐近式及实场尾估计给 $w_R$ 一个固定的可积控制函数。具体地 $\eta T_*$ 趋于正有限常数，$\psi(h)\ge h^2/T_*^2$ 于 $h\ge T_*$，$\eta^k\mathbb E e^{U_J}$ 有正的有限极限。

当 $|u|\notin C$ 时由[实场逼近 (1)](../../../dimer-hit/transverse.md#实场定理)，$\eta M_J$ 在此倾斜律下依概率趋于 $u$。当 $|u|\in C$ 且 (1) 成立时，记 $L=\ell_{|u|}(r)\ell_{|u|}(r')$，这是两份表的似然比。对任意 $b>0$，
$$
 \mathbb P_{u/\eta}^{\otimes2}(H_R)
  \le b\eta^{-2}\mathbb P(H_R)
         +\mathbb P_{u/\eta}^{\otimes2}\{\eta^2 L>b\}.
$$
先令窗长趋于无穷再令 $b\downarrow0$ 得零。控制收敛即证第一式。第二式由投影块熵界和二值化不等式
$\mathbb Q_J(H)\log(1/\mathbb Q_J^0(H))\le C+\log2$ 得到。

取 $O=(0,\infty)$ 和 $H_R=\{\eta^2 L_J>b\}$，则 $\mathbb P(H_R)\le\eta^2/b$。由[投影极点 (4)](../../../dimer-hit/projected.md#记号与结论)，$\eta |M_J|$ 在 $\mathbb Q_J$ 下紧且极限在零点无原子，故 (7) 给 $\mathbb Q_J(H_R)\to0$，完成 (5) 所需的输入。

## 在指定的场强区间排除额外质量

只要求 (1) 在开集 $O$ 内几乎处处成立。则[矩阵极限 (2)](../planes/pressure.md#矩阵极限)中的额外质量 $\rho$ 集中在满足下式的 $T$ 上。
$$
 \boxed{\quad
       \sqrt{\operatorname{tr}(\Pi T)}\notin O
             \quad\text{对每个秩 }k\text{ 的正交投影 }\Pi .
 \quad}                                                            \tag{8}
$$
特别若 $O=(0,t_0)$，则额外质量上的 $T$ 的最小 $k$ 个特征值之和至少为 $t_0^2$。这由极小极大原理及投影集合的连通性得到，因为额外质量上 $T$ 非零，即使某投影给出零也可将它稍作转动。

固定 $0\le\varphi\le1$ 连续紧支在 $O$ 中，延零到 $[0,\infty)$。按竖边展开次数定义
$$
 L_J^\varphi(r,r')=
     \frac{1}{\mathbb E e^{W_J}}\sum_{n\ge0}
       \varphi(\eta\sqrt n)
       \frac{\mathbb E[W_J^n\mid r,r']}{n!}.
$$
各系数非负且随表递增，所以 $0\le L_J^\varphi\le L_J$，且 $L_J^\varphi$ 递增。事件 $H_R=\{\eta^2 L_J>b\}$ 也递增。对任意 $I$ 块和表上的 $0\le G_R\le1$，如 (5) 截断得
$$
 \mathbb E_{\mathbb Q_I} G_R L_J^\varphi
     \le b\eta^{-2}\mathbb E_{\mathbb Q_I}G_R
                        +\mathbb E L_J^\varphi\mathbf1_{H_R}.        \tag{9}
$$
若 $G_R=g(\eta^2R_I)$，$g$ 连续且在零附近消失，第一项由 (4) 至多为 $C_g b$。

说明次数权如何换回真实变量。把 $x\mapsto\varphi(\sqrt x)$ 用 $e^{-x}$ 的多项式在 $x\ge0$ 上一致逼近。按系数非负，替换造成的 (9) 两边含 $\varphi$ 部分的误差至多为一致误差乘 $\max(c,1)$。对单项 $e^{-jx}$，加权级数恰为将 $e^{W_J}$ 换成 $e^{e^{-j\eta^2}W_J}$，故相对于原权乘
$\exp((e^{-j\eta^2}-1) W_J)$。在 $\mathbb Q,\mathbb Q_J$ 下此因子二次矩至多一，因竖边系数 $2e^{-j\eta^2}-1$ 最终介于零与一，未归一配分按非负指数级数单调。两律下 $\eta^2W_J$ 分别有非负的子列极限 $\operatorname{tr}(\Pi_J T)$ 与 $|\lim\eta M_J|^2$。因此该因子与 $\exp[-j(\eta^2W_J)_+]$ 的差在 $L^1$ 趋零。后一律下还可把 $(\eta^2W_J)_+$ 换成 $\eta^2|M_J|^2$，由 (4) 对 $J$ 的版本及投影极点的联合收敛即可。

这样，(9) 末项与 $\mathbb E_{\mathbb Q_J}\varphi(\eta|M_J|)\mathbf1_{H_R}$ 相差 $o(1)$，由 (7) 趋零。左端与 $c\mathbb E_{\mathbb Q} g(\eta^2R_I)\varphi(\sqrt{(\eta^2W_J)_+})$ 相差 $o(1)$。沿[联合极限](../modes/rank.md#结论)令窗长趋于无穷，再令 $b\downarrow0$，得到
$$
  \operatorname{tr}\big((1-\Pi_J)(T-VV^{\mathsf T})\big)=0
          \quad\text{在 }\sqrt{\operatorname{tr}(\Pi_J T)}\in O
          \text{ 上几乎必然}.
$$
先对可数稠密的同秩投影及测试取共同满测集，再用开性与连续性。若某投影满足区间条件，则其邻域上等式都成立。由于 $T-VV^{\mathsf T}\succeq0$，其像必须同时包含于这一邻域内每个投影的像，因而只能为零。由[额外质量的秩](../planes/pressure.md#额外质量的秩)知 $\rho$ 不可能满足此事，证得 (8)。

## 条件 Ising 磁化与信息量

给定 $a$，同轴符号服从 Ising 铁磁图，边强为原边强乘 $a_i a_j$，与其余坐标独立。外场仅改变同轴符号。因此从 $a$ 抽取 $r$ 的条件概率核不随 $h$ 变化，即使 $k=2$ 也成立。写
$$
  p(h)=\log\mathbb E_0 e^{h M^1},\quad
  p_a(h)=\log\mathbb E_0[e^{h M^1}\mid a].
$$
则 $p_a'(h)=m_h(a)$，$p_a''(h)$ 为同一读数在给定 $a$ 后的方差。由数据处理和 Ising 的 GHS 不等式，
$$
 \begin{aligned}
 \mathbb E_h\log\ell_t
  &\le \mathbb E_h[p_a(h)-p(h)]\\
  &\le h p'(h)-p(h)-\tfrac12 h^2\mathbb E_h p_a''(h)\\
  &= h p'(h)-p(h)-\tfrac12 h^2 p''(h)
            +\tfrac12 h^2\operatorname{Var}_h(m_h(a)).
 \end{aligned}                                                       \tag{6}
$$
第二步用 $h p_a'(h)-p_a(h)=\int_0^h s p_a''(s)\,ds\ge h^2p_a''(h)/2$，因为磁窗系数非负且 $p_a''$ 递减。最后一行用全方差。由[实场累积量 (1)](../response/ising.md#单层与实场)有 $|p^{(4)}(s)|\le C d$ 在整个实轴成立。故末行前三项的绝对值至多 $C d h^4=C t^4$，因零点处的二次项精确相消且奇次导数消失。于是 (3) 推出 (1)。

**剩余缺口。** 无条件全方差只给 $\operatorname{Var}_h(m_h(a))\le p''(h)=1+O_t(\eta^2)$，离 (3) 还有差距。即便只为排除余迹，仍需证明 (1) 或其它足够的尾界。反过来，若精确主项失败，可沿某条子列使 (5) 中某个固定阈值的投影似然尾保持正底。上述转移于是强制单层振幅在强场下保留显著信息。即使得到精确压力剖面，仍须独立排除单层亏损趋零，方能解决非高斯性。
