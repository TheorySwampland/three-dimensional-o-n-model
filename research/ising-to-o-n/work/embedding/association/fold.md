# 冻结外部振幅后的局部折叠

取三维最近邻零场 XY 铁磁，$\beta>0$，全对齐边界磁化为零。记 $Q_n=[-n,n]^3\cap\mathbb Z^3$，$m_n^+$ 是 $Q_n$ 全对齐外角时的中心磁化，$\pi$ 是[唯一平移不变态](../../continuity/state.md)。固定任一极端 Gibbs 态 $\eta\ne\pi$。本页给出[两轴折叠](../../ising-ii/prism/quadrant.md)的局部版本。可在任意有限区域内进行，外部无需在某个更远处另设边界。

沿用[两色条件核](split.md)，记
$$
 X_i=r_i\sigma_i,\qquad Y_i=u_i\tau_i,\qquad u_i=\sqrt{1-r_i^2}.
$$
给定全部振幅和符号尾后，两色为独立的 Ising 核 $K_X,K_Y$。另取对应冻结耦合的正边界极限 $P_X,P_Y$。记
$$
        f(r)=r_0 P_X(\sigma_0),\qquad
        g(r)=u_0 P_Y(\tau_0),\qquad q=\eta(fg)>0.                     \tag{1}
$$
正性来自[每点非零](split.md#必要条件)。以下 $0$ 表示格点原点，在配分下标中则表示使用实际条件核。

## 有限区域的四个配分

对有限 $W\subset\mathbb Z^3$，留在外面的数据为
$$
        \mathcal G_W=\bigcap_{l:Q_l\supset W}
                  (\mathcal R_{W^c}\vee\mathcal F_{Q_l^c}).
$$
$\mathcal R_A$ 读 $A$ 的振幅，$\mathcal F_A$ 读完整自旋。删去所有接触 $W$ 的边，对改后的两色 Ising 规格，分别取两种核。

* 下标 $0$ 取 $K_X,K_Y$ 按删边权分别重加权后的核 $K_X^{0,W},K_Y^{0,W}$。
* 下标 $+$ 取删边后的正边界极限 $K_X^{+,W},K_Y^{+,W}$，等于 $P_X,P_Y$ 按同样的删边权重加权后的核。

这四个核都只读 $\mathcal G_W$。第一项可在删边图上用逐盒外符号更新读取，内点此时是独立公平符号。第二项只读 $r_{W^c}$，重加权公式由有限盒正边界取极限。由于 $W$ 有限，删边前后律等价。

令 $t_i\in[0,1]$ 是 $i\in W$ 的新振幅，$t_i=r_i$ 于其余各点，$v_i=\sqrt{1-t_i^2}$。只计接触 $W$ 的无向边，置
$$
 H_X(t)=\beta\sum_{ij}t_it_j\sigma_i\sigma_j,\qquad
 H_Y(t)=\beta\sum_{ij}v_iv_j\tau_i\tau_j,\qquad
 a_s(t)=K_X^{s,W}(e^{H_X(t)}),\qquad b_s(t)=K_Y^{s,W}(e^{H_Y(t)}).
$$
以 $\rho_W$ 为独立的单点振幅先验之积。对 $s,t'\in\{0,+\}$ 定义
$$
 Z_{s t'}(W)=\int a_s(t)b_{t'}(t)\,d\rho_W(t),\qquad
 R(W)=\frac{Z_{00}(W)Z_{++}(W)}{Z_{+0}(W)Z_{0+}(W)}.                  \tag{2}
$$
用 $\lambda_{s t'}^W$ 表示按被积权归一的振幅律。需要自旋时，在给定新振幅后独立取两份核，分别按 $e^{H_X(t)}, e^{H_Y(t)}$ 重加权。各配分皆保留原来的有限尺度归一，不含任何只在 $W$ 外的边能量。

其中 $\lambda_{00}^W$ 正是 $\eta$ 下给定 $\mathcal G_W$ 的内振幅律。事实上，在删边后的自旋律下，$W$ 内振幅独立于其它数据，给定全部振幅及符号尾后的删边核可只读 $\mathcal G_W$，见[有限振幅改动](annulus.md#有限个振幅读数与原尾)。将两色权乘回并归一即得。另三种选择一般不等于原来的条件期望，但给定 $W$ 外的完整自旋时，$W$ 内仍服从普通 XY 更新，因为各删边核在 $W$ 内均是与外部独立的公平符号，乘回的两色能量之和正是 XY 能量。

## 局部交比

若 $Q_n\subset W$，则逐环境有
$$
 \boxed{\qquad 0<R(W)\le1,\qquad
      R(W)\,\eta(fg\mid\mathcal G_W)\le (m_n^+)^2 .\qquad}            \tag{3}
$$
因而在任一嵌套的确定穷竭上，若 $Q_{n(W)}\subset W$ 且 $n(W)\to\infty$，几乎必然
$$
        \limsup_W \frac{R(W)}{(m_{n(W)}^+)^2}\le\frac1q .              \tag{4}
$$

证明如下。写 $\lambda=\lambda_{++}^W$，$A=a_0/a_+$，$B=b_0/b_+$。则 $\lambda$ 满足 FKG 格条件，$A$ 递减，$B$ 递增。有限盒时正是[折叠的两色比较](../../ising-ii/prism/quadrant.md#同一盒两种符号)。无限图上取大盒，$+$ 核用全正外符号，$0$ 核用实际外符号。各核在固定窗的极限存在，删边后亦然。$a_s,b_s$ 只读有限多个符号的概率，所以各比较逐点保留。

$f,g$ 在本次改动后的值 $f(t),g(t)$ 由正边界极限读取，分别递增、递减。因此
$$
 \begin{aligned}
 R(W)&=\lambda(AB)/(\lambda(A)\lambda(B))\le1,\\
 R(W)\lambda_{00}^W(fg)
   &=\frac{\lambda((Ag)(Bf))}{\lambda(A)\lambda(B)}
     \le\lambda_{0+}^W(g)\lambda_{+0}^W(f).
 \end{aligned}
$$
右侧最后两项正是相应联合律的 $Y_0$ 与 $X_0$ 期望。在两律中分别给定 $Q_n$ 外完整自旋，由[任意外角与全对齐角比较](../../continuity/order.md#正边界的极端性与四单位电荷)，每一项均至多为 $m_n^+$。这一步允许 $W$ 外的振幅全被固定。由 $\mathcal G_W\subset\mathcal F_{W^c}$，在嵌套穷竭上的交是原自旋的平凡尾，逆鞅给 (4)。

不取嵌套时还有对形状一致的概率结论。对所有确定 $W\supset Q_n$，
$$
 \eta\left|\eta(fg\mid\mathcal G_W)-q\right|
 \le\eta\left|\eta(fg\mid\mathcal F_{Q_n^c})-q\right|\longrightarrow0 .
$$
若按已读的外部数据选择区域，且对每个可能的 $W$，选中它的事件属于 $\mathcal G_W$，上述结论仍成立。确实在各个选择事件上先用条件 Jensen，再相加，右边不变。这里要求所有候选区域都含同一个 $Q_n$。

## 固定内孔

对固定有限 $D$，在 $Q_n\setminus D\subset W$ 且 $W\cap D=\varnothing$ 时，将 (3) 中的 $m_n^+$ 换成一个仅依赖 $D,\beta,n$ 的数 $a_D(n)\to0$ 即可。于是沿确定嵌套穷竭 $W\uparrow D^c$，几乎必然有
$$
           \limsup_W\frac{R(W)}{a_D(n(W))^2}
                      \le \frac1{\eta(fg\mid\mathcal R_D)}<\infty .
                                                                    \tag{5}
$$
这里 $n(W)\to\infty$，且 $Q_{n(W)}\setminus D\subset W$。

只需说明中心均值的一致估计。给定 $Q_n$ 外自旋，此时两种重建律在 $Q_n$ 内是固定 $D$ 上振幅的 XY 更新。事实上删去接触 $W$ 的边后，在补集仍有两色各自的 Ising 规格。给定 $D$ 外的符号，其在 $D$ 上的条件权就是剩余的有限边权。乘回接触 $W$ 的边后得到所述更新。

在普通 $Q_n$ 条件律中先更新固定的 $D$，将内振幅取定值 $t_D$ 后，对 $D$ 内符号积分，得到关于外邻点与 $t_D$ 的连续密度因子。分母为普通的 $D$ 更新分母。这个密度因子在紧参数上有严格正的统一下界。分子若插入中心坐标，则得到同样连续且在外部共同反号下为奇的函数。若中心不在 $D$，把中心坐标乘在密度因子外即可。普通 $Q_n$ 更新在任意外角下的任一局部聚点都在共同反号下不变，这是零磁化时的[整体旋转不变性](../../lee/phase/exterior.md#对-gibbs-态的推论)。由紧性，包括所有 $t_D\in[0,1]^D$ 的上述中心均值一致趋零。用其绝对值上确界加 $1/n$ 即可定义 $a_D(n)$。在 (5) 中，条件域的交由[有限振幅的尾交换](annulus.md#有限个振幅读数与原尾)恰为 $\mathcal R_D$，再用 $fg>0$ 即得。

[内孔配分比](hole.md)说明如何消去外部代价的共同部分。这里没有从 (3) 推出任意外角的唯一性。
