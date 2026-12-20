# 振幅自适应的 Ising 屏蔽场

沿用[单轴输运](palm.md#振幅及其互补的输运恒等式)。固定试验根 $i$ 和读数点 $x$，可取 $i=x$。写 $r_j=\sqrt{t_j}$，$u_j=\sqrt{1-t_j}$，$T_{ij}=K_Y(\tau_i\tau_j)$。第一色磁化加权的 $\nu_j$ 总质量至多一，各 $\nu_j$ 下第二色均只有一个态。下面给出允许屏蔽场随环境改变的梯度不等式。特别是权 $\nu_j$ 随求和点改变时，仍然可以只付一次屏蔽代价。

## 场的构造

取有限盒 $D\ni x$，在其中的第一色 Ising 图上用 $J_{jl}=\beta r_jr_l$。第一色盒外邻点取振幅一和全正号，因而给内点一个场
$$
          b_l=\beta r_l\,\#\{v\sim l:v\notin D\}.
$$
固定 $0<\epsilon<\min(1/4,1/(24\beta))$。取 $[0,1]$ 上的光滑函数 $\rho$，满足
$$
      0\le\rho\le2\epsilon,\quad -1\le\rho'\le0,\quad
                 \rho'(r)=-1\quad(0\le r\le\epsilon).
$$
例如以一个介于零一的光滑函数从 $r$ 向一积分，令它在 $[0,\epsilon]$ 上为一，在 $[2\epsilon,1]$ 上为零。

设 $a_l$ 为给定的非负基场，每个 $a_l$ 是有限振幅的逐坐标递减函数。为方便使用导数，先取关于 $r,u$ 具有光滑延拓的函数，只要求沿 $u=\sqrt{1-r^2}$ 递减。用下式在 $D$ 内定义实际附加场，
$$
         \boxed{\qquad
                h_l=a_l+\beta\sum_{j\in D:\,j\sim l}\rho(r_j)h_j .
                \qquad}                                              \tag{1}
$$
因矩阵行和至多 $12\beta\epsilon<1/2$，Neumann 级数给出唯一解，$a\le h$ 且 $\|h\|_\infty\le2\|a\|_\infty$。每个 $h_l$ 仍逐坐标递减，特别有
$$
              \partial_{r_j} h_l\le-\beta h_j
                  \qquad(j\sim l,\ r_j<\epsilon,\ j,l\in D).
$$
这里及以下对 $r_j$ 的微分同时改变 $u_j$。

## 逐环境的梯度

以 $m_l,C_{kl}$ 记 $D$ 内总场 $b+h$ 下的均值和截断协方差。记 $M_l$ 为同一振幅环境下**全图原第一色正边界核**的符号均值。令
$$
             P_j=C_{xj}+\sum_{l\in D:\,l\sim j}r_j r_l C_{xl}.
$$
则有
$$
 \boxed{\qquad
       (\partial_{r_j} m_x)_+\le C_\beta P_j,\qquad
       M_j P_j\le C_\beta\sum_{l\in D:\,l=j\text{ 或 }l\sim j}
                                      M_l C_{xl}\quad(j\in D).
       \qquad}                                                       \tag{2}
$$
第一式的 $\epsilon$ 取为只依赖 $\beta$ 的固定数。对 $j\notin D$，正部为零。

确实，在固定总场时
$$
       \partial_{J_{jl}} m_x
           \le m_l C_{xj}+m_j C_{xl}.
$$
这是 Ising GHS 的三点式，也可从[同向场逐项最小](sandwich.md#两份不同场)得到，因 $C_{jl}$ 对任意非负外场坐标的导数都非正。用 $\partial_{r_j}b_j\le6\beta$ 和 (1) 后的场导数界，
$$
 \partial_{r_j} m_x
   \le 12\beta C_{xj}
      +\beta\sum_{l\sim j,\,l\in D}
             (r_l m_j-\mathbf1_{\{r_j<\epsilon\}}h_j)\,C_{xl}.
$$
当 $r_j<\epsilon$ 时，给定其它符号得
$m_j\le \tanh(h_j+6\beta r_j)\le h_j+6\beta r_j$。括号至多为 $6\beta r_jr_l$。当 $r_j\ge\epsilon$ 时，括号至多为 $r_jr_l/\epsilon$。这正是 (1) 的用途。第二式用
$M_l\ge M_j\tanh(\beta r_j r_l)\ge M_j r_jr_l\tanh\beta$。

对任何点集 $S\subset D$，若非负权 $w_j$ 满足
$$
             h_l\tanh h_l\ \ge\ \kappa w_j
          \qquad(j\in S,\ l\in D,\ l=j\text{ 或 }l\sim j)
$$
则
$$
           \sum_{j\in S}M_j w_j P_j
                       \le (C_\beta/\kappa) M_x.                     \tag{3}
$$
由 (2) 只需证明 $\sum_l M_l h_l\tanh h_l C_{xl}\le M_x$。在任意更大的图上，原正边界产生的场作[屏蔽不等式 (1)](screen.md)的 $H$，另把 $h$ 在 $D$ 外延零。只加 $h$ 时大图的协方差逐项支配 $C$。事实上给定 $D$ 外符号后，内部场的绝对值至多为 $h+b$。故每份条件协方差逐项支配 $C$。两条件均值也作为外符号的递增函数正关联。用全协方差公式即得比较。送大图到无穷，就证明了 (3)。这里没有假定带正场的协方差会随边强增加而逐项增加。

## 同时使用不同的磁化权

对上面的 $S,w$，允许它们可测地依赖有限振幅。先假定 $w$ 有界连续，$\mathbf1_{\{j\in S\}}$ 可用逐点收敛的连续函数从下逼近。若屏蔽条件对每个环境成立，则
$$
    \boxed{\qquad
      \sum_{j\in D}\nu_j\left(\frac{w_j}{r_j}P_j\mathbf1_{\{j\in S\}}\right)
         \le\frac{C_\beta}{\kappa}\,
                 \nu_x(1/r_x)
         \le\frac{C_\beta'}{\kappa}.
           \qquad}                                                  \tag{4}
$$
事实上在[取极限前](palm.md)的 $\nu_{j,n}$ 下，$r_j$ 直接消去，只留相同振幅律乘 $M_j/m_n$，故逐样本应用 (3) 即得。各 $\nu_{j,n}$ 的 $r_j$ 小取值满足
$$
         \nu_{j,n}(r_j^{-1}\mathbf1_{\{r_j<d\}})\le C_\beta d
              \qquad(0<d<1/2)
$$
对每个固定 $j$ 及充分大的 $n$ 成立。给定其余振幅，原单折叠律在该点相对先验的密度上下有界，$M_j$ 随 $r_j$ 不减。故左边不超过常数倍 $d\,\nu_{j,n}(1)$，只需把分母中的磁化平均限制在 $r_j\ge1/2$。由此截断传极限，再用单调逼近即得 (4)。右端的 $\nu_x(1/r_x)$ 保留了真正的磁化权，即使标记极限中 $M_x$ 有零原子也适用。

## 对远端使用第二色二点

取任意更大有限盒 $V\supset D\cup\{i\}$，在 $V$ 内对第二色取外振幅一和全正符号，以 $w_j$ 表示该核的 $\tau_i\tau_j$ 期望。则
$$
                  T_{ij}\le w_j,\qquad
             w_j\downarrow T_{ij}\quad(V\uparrow\mathbb Z^3)
$$
在每个 $\nu_j$ 下成立。第一项可用给定外符号后的[两侧比较](sandwich.md)，第二项用同一比较和第二色唯一性。取 $S\subset D$ 为确定的待屏蔽点集。令
$$
     v_l=\kappa\sum_{j\in S:\,j=l\text{ 或 }j\sim l} w_j,\qquad
                  a_l=2\sqrt{v_l+\delta}+2(v_l+\delta)
$$
其中 $\delta>0$ 可任意小。则 $a_l\tanh a_l\ge v_l$，且 $a$ 随第一色振幅递减。对任意光滑递增函数 $\psi:[0,1]\to\mathbb R$ 有
$$
 \boxed{\begin{aligned}
   \nu_i\big(\psi(m_x(t))-\psi(m_x(1-t))\big)
      &\le \frac{C_\beta}{\kappa}\|\psi'\|_\infty\\
      &\quad+C_\beta\sum_{j\in D\setminus S}
          \nu_j\left(u_i u_j T_{ij}\,\psi'(m_x)\frac{P_j}{r_j}\right).
 \end{aligned}}                                                      \tag{5}
$$
其中 $m_x(1-t)$ 要把整个场构造和盒内的第一色系统同时交换两根轴。

确实，对 $F=\psi(m_x)$ 使用[输运式 (7)](palm.md#振幅及其互补的输运恒等式)。先用 $r_j=\sqrt{t_j+\epsilon'}$ 和 $u_j=\sqrt{1-t_j+\epsilon'}$ 正则化后再送 $\epsilon'\downarrow0$。每一固定盒下各项连同 $u_j$ 因子的导数由 $C(1+1/r_j)$ 支配，常数在此处可依赖盒子和场，(4) 中的可积性足够。于是可直接对未正则化的版本作链式微分。舍去所有负项，以 (2) 控制正部，再对 $S$ 使用 (4) 即得 (5)。也可将第一项改为
$$
           \frac{C_\beta}{\kappa}\nu_x\!\left(
                                      \psi'(m_x)/r_x\right),
$$
因为 (3) 可以在两端同时乘同一个非负连续振幅函数。

还有一个保留小场的版本。对所有点使用 $v_l$，即求和范围取整个 $D$。取 $0<d\le1$，将基场设为
$$
         a_l=d\,\tanh\!\left(\frac{2\sqrt{v_l+\delta}
                                         +2(v_l+\delta)}d\right).
$$
则 $\|h\|_\infty\le2d$。对某个绝对常数 $c>0$，任意满足 $w_j<d^2/\kappa$ 的点 $j$ 和 $l=j$ 或其邻点，均有 $a_l\tanh a_l\ge c\kappa w_j$。这是 $\tanh z\ge(\tanh1)\min(z,1)$ 的直接推论。故 (5) 仍成立，最后一行改为
$$
          C_\beta\sum_{j\in D}
          \nu_j\left(\mathbf1_{\{w_j\ge d^2/\kappa\}}\,
                  u_i u_j T_{ij}\,\psi'(m_x)\frac{P_j}{r_j}\right).
$$
这里先对开集 $\{w_j<d^2/\kappa\}$ 使用 (4)。可先固定 $D$，令 $V$ 增大，再送 $\delta$ 到零，各项用固定有限个坐标的连续性和 (4) 的可积性通过。交换两轴的左端也有极限，因为全正边界二点在任一环境下均有递减极限，该极限此时不要求来自唯一态。

以上给出按指定区域或按实际二点大小划分的估计。在小场版本中令 $D\uparrow\mathbb Z^3$ 和 $d\downarrow0$，原方向的 $m_x$ 趋于该冻结图的最大态磁化，交换后的 $m_x$ 趋零。第一项用最大态的上下界及逐盒固定窗紧性，第二项用唯一性。这一步没有给出最后所写的未屏蔽和式的统一控制，不能直接从 (5) 排除正磁化。
