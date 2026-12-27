# 由内返和有号报告直接得到二荷相对秩一

研究推导，待复核。取[真实两平面无序带 (A)](interior.md#结论)，用[普通历史](history.md#结论)的符号。固定 $0<\tau<\min(\epsilon,1/4)$ 及前面各页的好参数。记
$$
    R_i=2^i,\quad x_i=\log_2 X_{R_i},\qquad
       J_i=\max_{0\le t\le i}\big[(1+\tau)(i-t)-x_i+x_t\big],
       \qquad d_R=b_R/g_R .
$$
有界的 $J_i$ 给 (H)。在任一趋于无穷的二进档区间上等权取根，区间的长度也趋于无穷，允许起点固定。按[磁场的平移表](../../../ising-to-o-n/work/non-gaussianity/selection/return.md#用磁场律作为表中坐标)取经验极限，保留下文所列读数及全部整数平移。下面所有断言都在经验极限几乎处处。只对满足两件事的样本给出结论。

* $J_0<\infty$。
* 以格点普通磁方差归一的活动磁场极限高斯。

这些样本可能有零概率。本页未先假定它们不存在。

## 结论

取任何实现这样一张典型表的格点根列，记 $R$ 为该列的二进半径，$\mathcal G$ 为以 $g_R$ 为单位的真实极限核，$a(u)=\int\mathcal G(y)u(y)\,dy$。普通端窗均为有界、分片连续、支撑紧含于 $\mathbb R^3\setminus\{0\}$。用[给定表的二次型](filter.md#给定半径后的二荷读数也容许有号磁报告)
$$
 D_{a,R}(u,v)=\frac1{R^6 b_R g_R}
      \sum_{y,z}u(y/R)v(z/R)\,E_a[P_0^2\bar P_y\bar P_z]
$$
其中 $E_a$ 的 $a$ 是全部半径表。在下文 $a(u)$ 只表示真实极限普通行。固定 $f\ge0$ 具有 $a(f)=1$。有常数 $0<A<\infty$ 与
$$
       \boxed{\begin{aligned}
          \lambda D_{a,R}(u,v)&\longrightarrow A\,a(u)a(v),\\
          \lambda\left|D_{a,R}(u,v)-a(u)a(v)D_{a,R}(f,f)\right|
                                             &\longrightarrow0 .
         \end{aligned}}                                             \tag{1}
$$
这里 $A$ 暂依赖表的样本，不为其指定一个普适数。第二条绝对误差在给定半径的角图里算，须用[根附近局部化](focus.md#结论)和[条件有号报告](filter.md#结论)。第一条可以直接对真实模型使用[弱二荷的报告](../../../ising-to-o-n/work/non-gaussianity/blocktilt/survival.md#结论)得到，文中统一按条件版证明。不需要先构造二荷场的联合洛伦兹延拓。

另有[历史包络](#保留在平移表中的量)中的非负增量 $v$，在每个这样的样本上
$$
                v_i=0\quad(i\in\mathbb Z) .                         \tag{2}
$$
沿一列向内返回 $k\to\infty$，先固定 $k$ 取格距极限，
$$
                      \lim_k\lim_R d_{2^{-k}R}/d_R=1 .             \tag{3}
$$

## 保留在平移表中的量

置 $\rho=3-\tau$，
$$
   U_i=\max_{0\le t\le i}2^{-\rho(i-t)}u_{R_t},\qquad
   B_i=\max_{0\le t\le i}2^{-\rho(i-t)}b_{R_t},\qquad
   V_i=\max_{0\le t\le i}\log_2(U_t/B_t),\quad v_i=V_i-V_{i-1}
$$
其中 $u_R=X_R/R^3$，$v_0$ 在原格可取零。$v_i$ 非负有界，由两个包络的相邻倍率。若 $J_i\le M$，则
$$
        \big|V_i+\log_2 d_{R_i}\big|\le C_M .
                                                                    \tag{4}
$$
事实上 $g_{R_i}\asymp_M U_i\asymp_M u_{R_i}$，$b_{R_i}\asymp_M B_i$，按[两类历史 (1)](history.md#结论)。对 $t\le i$，取 $s\le t$ 达到 $U_t$。则 $X_{R_l}/X_{R_s}\le 2^{-\tau(s-l)}$ 于 $l\le s$，故 $g_{R_s}\asymp u_{R_s}$，用[普通历史的较弱版本](port.md#真实半径下任意弱端向未动盒内部的行比较)。由[任一小端的包络界 (4)](history.md#适用于两块不等强的格点输入)，
$$
                  d_{R_i}\lesssim_M B_s/g_{R_s}\lesssim B_t/U_t .
$$
取最大即得 (4)。

在平移表中加入 $J_i,v_i$、$V_i+\log_2 d_{R_i}$、$g_{R_i/2}/g_{R_i}$ 以及轴核和各个 $D_{R_i}(u,v)=\lambda D_{a,R_i}(u,v)$，先对有理盒阶梯测试的可数稠密族使用，非紧坐标取紧化。经验极限平稳，因为区间长度趋于无穷。在 $J_0<\infty$ 的样本上，固定档移位后的 $J$ 也有界，(4) 给出由所有这些读数确定的固定倍率 $d$ 之比，有限且严格正。由[所有朝向下界](azimuth.md#结论)、[三点上界](history.md#适用于两块不等强的格点输入)及分离位置紧性，根列上 $D_R$ 的极限给出对称型 $D$，在离根有正距的紧区由 $L^1$ 窗控制。格胞平均的约定不影响此处。对任一非零非负正体积窗 $f$，$D(f,f)>0$，只须留下窗内互离的两枚子集。$\mathcal G$ 在穿孔域正、连续、$\mathcal G(y)\gtrsim 1/|y|$ 于原点附近，且 $\mathcal G(y)\lesssim |y|^{-(2-\tau)}$，由[普通历史](history.md)和[轴向预测](mirror.md#放大固定倍数)。

取平移表的典型返回列 $k_l\to\infty$，使整体向内平移 $k_l$ 后趋于原样本，Poincaré 复返对可数基给出。记 $\delta_l=2^{-k_l}$，$h_l=\lim_R g_{\delta_l R}/g_R$。对每个固定的有界窗 $v\ge0$，$a(v)=1$，令
$$
              w_l(y)=\delta_l^{-3}v(y/\delta_l),\qquad
                   \psi_l=w_l/a(w_l).
$$
则
$$
 \begin{gathered}
        a(w_l)=h_l(1+o_l(1)),\qquad
           D(\psi_l,\psi_l)
                 =(D(v,v)+o_l(1))\, e_l,\\
        e_l=\lim_R d_{\delta_l R}/d_R
                  =2^{\,V_0-V_{-k_l}+o_l(1)},\qquad
         V_0-V_{-k}:=\sum_{j=-k+1}^0 v_j .
 \end{gathered}                                                       \tag{5}
$$
$\psi_l$ 在其自身尺度的体积单位是 $O(1/h_l)$，且支撑上 $\mathcal G\asymp h_l$，常数不读 $l$。这些结论只对返回列使用，固定倍率取格距极限后再取返回列的极限。最后一式由 (4) 的校正量一同返回。

## 一批逐步靠近二荷根的报告

给固定正窗 $u,v$，$a(u)=a(v)=1$。对大整数 $m$，从 (5) 挑 $m$ 个返回档，彼此间隔任意大，最早所选的 $l$ 也趋于无穷。以下将这批 $\psi_l$ 重新编号为 $\psi_1,\ldots,\psi_m$。记
$$
      \eta(y)=\mathcal G(y)\sum_l\psi_l(y),\qquad
             \gamma=m^{-3/4},\qquad
       c^+=\sqrt{\gamma\eta}/\mathcal G,\quad c^-=\sqrt{\gamma\eta}.
$$
每一档 $\eta$ 的质量为一。按[向内小球](../../../ising-to-o-n/work/non-gaussianity/frame/fan.md#相隔很远的尺度)的计算，在 $L^2(\eta\,dy)$ 中考虑核
$$
     C(y,z)=\tfrac12\mathcal G(y-z)
                         \big(\mathcal G(y)^{-1}+\mathcal G(z)^{-1}\big).
$$
同一档的绝对行和有统一上界。事实上由 $J_{-k_l}$ 有界，
$$
      \mathcal G(y-z)\lesssim h_l(|y-z|/\delta_l)^{-2+\tau}
$$
在该档上成立，而 $\eta$ 密度至多 $C\delta_l^{-3}$。不同档可令 $|C(y,z)-1/2|\le m^{-3}$，只须逐次把较小一档移至足够接近零。普通卷积 $\mathcal G u$ 在所选支撑上与一的差也可取至多 $m^{-3}$。因此
$$
       C=\tfrac12\mathbf1\otimes\mathbf1+E,\qquad
              \sup_y\int |E(y,z)|\eta(z)\,dz\le C_0 .
$$
由对称性，$1+\gamma C$ 有统一正底。对报告权 $c^\pm$，上一页所需 $\Gamma$ 正是这个算子在乘 $\sqrt\eta$ 后的等距变换，其余正交补取恒等。

于是 $T u=u-\theta\nu$，其中
$$
   \theta\nu
    =\frac{\gamma \eta}{2\mathcal G}\,(1+\gamma C)^{-1}\mathcal G u ,
   \qquad a(\nu)=1.
$$
按[秩一反演的最大模估计](../../../ising-to-o-n/work/non-gaussianity/blocktilt/horizon.md#向外取许多互离的球)，逐点有
$$
       \theta\in(0,1),\quad 1-\theta\asymp(m\gamma)^{-1},\qquad
        \nu=(1+O(\gamma))\,\frac1m\sum_l\psi_l .                     \tag{6}
$$
确实将 $\mathcal G u$ 先换为常数一，只损 $O(m^{-3})$ 的一致绝对误差。常数一先经 $1+(\gamma/2)\mathbf1\otimes\mathbf1$ 的逆变成 $(1+m\gamma/2)^{-1}$，再作误差 $\gamma E$ 的 Neumann 展开，乘子为 $1+O(\gamma)$。因 $\gamma=o(1/(m\gamma))$，式中 $\theta$ 严格小于一。若只需非负分片连续输入，以上逆作用仍产生分片连续密度，或在固定 $m$ 后用格胞平均。可以为任意两份固定 $u$ 同时选定一批报告，使 (6) 适用。

## 正号、零方向与内返

对每个固定 $m$，[有号报告 (1)](filter.md#结论)给 $D(u-\theta\nu,u-\theta\nu)\ge0$。又 $D(u-\nu,u-\nu)\le0$，用同页 (2)。故
$$
       0\le D(u-\theta\nu,u-\theta\nu)
              \le (1-\theta)\{D(u,u)-\theta D(\nu,\nu)\} .          \tag{7}
$$
$D$ 逐元非负且在 $a=1$ 的仿射空间上二次型凹。由 (6) 得
$$
           D(u,u)\ge(1-o(1))\,\frac1m\sum_l D(\psi_l,\psi_l).       \tag{8}
$$
若 $\sum_{j\le0}v_j=\infty$，则 (5) 中 $e_l\to\infty$，违反 (8)。所以过去的总和有限。若某一 $v_j>0$，则每次充分好的返回都在任意远的过去复制一处至少 $v_j/2$ 的增量，仍矛盾。这同时处理正负 $j$，得 (2)。代回 (5)，得到 (3) 及 $D(u,u)\ge D(v,v)$。交换 $u,v$，全部 $a=1$ 的正窗得到同一常数 $A>0$。齐次性与极化给 (1) 第一式。

## 条件表上的绝对误差

在 (7) 的格点版本用 (1)、(2) 两条[条件报告结论](filter.md#结论)，得
$$
      \lim_R \lambda
         [D_{a,R}(u,u)-\theta D_{a,R}(\nu,\nu)]_-=0 .
$$
这里 $m$ 固定，除以 $1-\theta$ 无妨。由已证的确定性极限，括号内带号均值趋于 $(1-\theta)A$，故绝对值均值的极限亦为 $(1-\theta)A$。对 $u$ 和 $f$ 选择同一批报告，各自 $\theta\nu$ 对 $\sum\psi_l/m$ 有相对 $o(1)$ 的误差，逐元非负的 $D_{a,R}$ 所致绝对误差均值先送格距、再增加 $m$ 也趋零，因每份参考窗在 $D$ 上的值恰为 $A$。于是
$$
             \lim_R\lambda |D_{a,R}(u,u)-D_{a,R}(f,f)|=0 .
$$
先齐次化，再用正窗之和的极化，最后拆正负部，即得 (1) 的第二式。
