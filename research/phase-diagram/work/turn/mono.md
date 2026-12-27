# 三分量时按所测轴换两种分块

研究推导，待复核。取[同向场整星](pin.md)的有限图和记号，$N=3$，$m_f=E X_f$，设
$$
                 D_i(f)=\operatorname{Cov}(X_f,X_i^2-Y_i^2).
$$
只需 $h_i+\sum_j J_{ij}\le B$。则
$$
 \boxed{\quad
 f_i E X_i+h_i\partial_{h_i}m_f+
      \sum_j J_{ij}\big(\partial_{J_{ij}^X}m_f
                       -2\partial_{J_{ij}^Y}m_f\big)
                  \le C_B D_i(f)/q_i .
      \quad}                                                       \tag{1}
$$
左边四类项逐项非负，因而还控制 $2q_i|\partial_{q_i}m_f|$。这里 $D_i(f)$ 是**实际二阶矩对场的导数**，保留了[一访估计](pole.md)中未用到的相消。两份非负场之间的[解析截断](../approach/star.md)因而在三分量时不再需要。

## 只付一根实轴

选一根轴 $T$，取 $T=X$ 或 $T=Y$。置 $a=T_i^2/q_i$，其它点的同一比例表记为 $w$。前者取 $F=X_f$，后者取 $F=-X_f$。令
$$
     g(a,w)=E[F\mid a,w],\qquad
     P_a=\mathcal L(w\mid a),\qquad \phi(a)=P_a g(a,\cdot).
$$
给定表后，$T$ 上是符号图，余下两轴构成圆周。非负同轴场只落在含 $X$ 的块。符号图有场时把场接到长度一的额外点，测磁化等于测到该点的符号二点。$g$ 随全表逐点不减，$T=Y$ 时这是因为余块的 $X_f$ 随余块各长度不减。$P_a$ 满足格条件，随 $a$ 按似然比序递增，故 $\phi$ 不减。以上只用[同向场整星的条件序](pin.md#固定本点两块长度)。

将两份条件对数配分写成 $I(a,w)$（符号）及 $C(a,w)$（圆周），与先验分开。$I_a=\partial_a I$ 和 $C_a=\partial_a C$ 都随 $w$ 不减。若只在本点把实轴长度乘 $e^{t/2}$，令 $R(a)$ 为给定 $a$ 时 $\phi$ 的 $t$ 导数，取于零。符号部分改为在 $e^t a$ 处计算，圆周不动。两种分块都给出
$$
   0\le R(a)=a\left(P_a\partial_a g+
                     \operatorname{Cov}_{P_a}(g,I_a)\right)
                                \le a\phi'(a).
$$
确实 $T=Y$ 时 $\partial_a g=0$，$T=X$ 时圆周不进入 $g$。右边只多一个非负的条件协方差。

小端可直接积分。对 $a\ge1/2$，固定 $b=1/4$，有
$$
             R(a)\le C_B\big(\phi(a)-\phi(b)\big).                  \tag{2}
$$
一方面，[单点符号估计 (1)、(4)](../dilation/star.md)给
$$
       0\le \partial_a g(a,w)\le C_B(g(a,w)-g(b,w)),\qquad
       \partial_{w_j}\partial_a I(u,w)\ge c_B\partial_{w_j} I_a(a,w)
                                  \quad (b\le u\le a).
$$
这里平方长度实际为 $q_i a$，乘 $q_i$ 的链式因子相同。额外场点不需强度上界。另一方面，$L=dP_b/dP_a$ 一致有正底，因本点作用总模有界。因此由两块的格条件，
$$
       \partial_{w_j}(1-L)
          =L\int_b^a \partial_{w_j}(I_u+C_u)(u,w)\,du
                            \ge c_B\partial_{w_j} I_a(a,w).
$$
用 $P_a$ 的正关联可把 $R(a)$ 的协方差除去 $a$ 后上估为
$C_B(P_a-P_b)g(a,\cdot)$。连同第一项即得 (2)，因为
$$
  P_a(g(a)-g(b))\le\phi(a)-\phi(b),\qquad
          (P_a-P_b)g(a)\le\phi(a)-\phi(b).
$$
两个不等式分别用 $P_a g(b)\ge P_b g(b)$ 和 $P_b g(a)\ge P_b g(b)$。

## 解开本点比例

设 $\nu$ 为 $a$ 的边缘，密度与 $a^{-1/2}$ 一致可比。按递增函数的阈值分解，记 $D=\operatorname{Cov}_\nu(a,\phi)$，有
$$
   \int_0^{1/2} a\phi'(a)d\nu(a)
       +\int_{1/2}^1(\phi(a)-\phi(b))d\nu(a)
       +\int|\phi-\nu\phi|\,d\nu\le C_B D .
$$
事实上阈值 $s$ 的协方差与 $\sqrt{s}(1-s)$ 可比，两侧条件均值之差有固定正底，前两项的积分核分别至多为 $C\sqrt s\,\mathbf1_{s\le1/2}$ 与 $C(1-s)\mathbf1_{s\ge b}$。故 $\nu R\le C_B D$。恢复边缘时新增 $\operatorname{Cov}_\nu(\phi,a P_a I_a)$ 也由同一上界支付，因为 $aP_a I_a$ 一致有界。

取 $T=X$ 时，$q_i D=2D_i(f)/3$，所测两倍导数正是 (1) 中的前三类项。取 $T=Y$ 时，$q_i D=D_i(f)/3$，所测两倍导数为 $-\sum_j J_{ij}\partial_{J_{ij}^Y}m_f$，由横向旋转同理可取 $Z$。各项的符号也可直接在未固定 $a$ 的全表上用相同的正关联和符号相关不等式。合计证 (1)。

若 $h^-\le h^+$ 逐点排序，$\Delta$ 表两场之差，对 $f=h^+-h^-$ 沿直线积分得
$$
  0\le\sum_j J_{ij}\Delta E(X_iX_j-2Y_iY_j)
                \le (C_B/q_i)\Delta E(X_i^2-Y_i^2).                 \tag{3}
$$
$X$ 键的变化非负，$Y$ 键的变化非正。各处的场可以同时改变。证明依赖一块是一根实轴且另一块至多是圆周，对四分量未作此强度的推断。
