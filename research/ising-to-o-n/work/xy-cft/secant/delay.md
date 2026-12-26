# 角接触从直边尺度到圆盘尺度的延迟

**条件定理，研究推导待复核。** 取三维自由 XY 在 $\beta_\chi$ 的[共同角胞平均](../modular/mean.md)。假设[一列长前缀](../selection/prefix.md#选择前缀)满足 $P_{k_i}\lesssim k_i$，此条件现由[全尺度压强](../cofinal/bound.md)保证。这里在整段前缀上同时放大对数尺度和负对数角度。一个距角顶 $l$、开角参数为 $h$ 的接触，在直边上按 $l$ 计，在圆盘上按 $l/h$ 计。两者在放大后的坐标中有精确的测度关系，包括随格距缩小得比任何幂都慢的角。

## 两张表

置 $K_h(l)=K(\pi-h,l)$，$0<h\le b_0=2^{-24}$，用[直线端](line.md)的记号。$K_h(l)$ 对 $h$ 不减，对 $l$ 不增。对 $h$ 取右连续代表，$\mathrm d_h K_h(l)$ 为相应的正 Stieltjes 测度。事实上给定根的有限截断，在方向平均后对 $h$ 连续，直线通过另一格点只排除零测转角。无限读数是递减极限，故上半连续，连同单调性即右连续。$h=0$ 处无质量，由[角的总积分](corner.md#局部式)及 $l K_h(l)\lesssim h$ 即知。

令 $T=T_i$，$R_i=e^T$。末端仍在[原选取区间](../selection/prefix.md#选择前缀)中，下文加进若干可用费用。对每个固定的小二进角 $b\le b_0$，把两套非负权按所示坐标取像，
$$
 \begin{array}{c|c|c}
  \text{测度}&\text{权及范围}&\text{坐标}\\ \hline
  \kappa_{i,b}
     &T^{-1} l\,\mathrm d_h K_h(l)\,dl,\quad
                         1\le l\le R_i,\ 0<h\le b
     &(u,v)=T^{-1}(\log l,\log(1/h))\\
  \jmath_{i,b}
     &(2T)^{-1}J_\infty(e^t,\theta)\,d\theta\,dt,\quad
                         0\le t\le T,\ 0<\theta\le b
     &(\tau,v)=T^{-1}(t,\log(1/\theta)).
 \end{array}                                                        \tag{1}
$$
将第一行在**取极限之前**分为两份 $\kappa_{i,b}^\le,\kappa_{i,b}^>$，分别限制于 $u+v\le1$ 和 $u+v>1$。在共同子列上先令 $i\to\infty$ 取弱极限，再沿二进 $b\downarrow0$ 取递减极限。所得记为 $\kappa^\le,\kappa^>,\jmath$，另记 $\kappa=\kappa^\le+\kappa^>$。使用[前缀恒等式](../selection/prefix.md#选择前缀)及[方环和作功分解](../selection/work.md#前缀上的三项分解)的 $\alpha,j_0,p_*,n_*,x,y,f(0+)$。则
$$
 \boxed{\begin{gathered}
        \operatorname{supp}\kappa\subset\{0\le v\le u\le1\},\qquad
        \jmath=\Phi_\#\kappa^\le,\qquad \Phi(u,v)=(u+v,v),\\
        \|\kappa\|=\alpha,\qquad
        \|\kappa^\le\|=\|\jmath\|=j_0/2,\qquad
        \|\kappa^>\|=p_*/2,\\
        x-y=n_*+2\|\kappa^>\|,\qquad
        x-f(0+)=n_*+2\|\kappa\| .
 \end{gathered}}                                                     \tag{2}
$$
$\kappa^>$ 可在 $u+v=1$ 留下质量，故不能从合并后的极限仅用开半平面把两份再拆开。$v=0$ 的质量也是原来先取格距极限、再缩角才得到的量。

## 截断与末端

[角的一阶矩](../selection/polygon.md#结论)和[直臂总量](../modular/sweep.md#直臂)给 (1) 两行的质量共同上界。可在 $[0,1]\times[0,\infty]$ 上对角选列。第一行在 $v\ge u+\delta$ 的质量趋零，因为 $l K_h(l)\lesssim h$，故至多为
$$
       \frac CT\int_1^{R_i} e^{-\delta T}\frac{dl}l .
$$
第二行甚至在 $2v\ge\tau+\delta$ 的质量趋零。确实 $0\le h(D_r,z)\lesssim 1/r$，[直臂](../modular/sweep.md#直臂)含圆盘且在过根的支撑半平面内，故 $J_\infty(r,\theta)\lesssim r\theta$。这证明两行都不在无穷处留质量。

用 $m_b(T)=\int_0^{R_i}l K_b(l)\,dl$。第一行总质量与 $m_b(T)/T$ 相差 $O(1/T)$。由 $m_b$ 关于 $b$ 单调，在 $[b/2,b]$ 和 $[b,2b]$ 用 $A_b$ 的割线夹逼，得到 $\|\kappa\|=\alpha$。第二行总质量用[原来的角测度](../selection/prefix.md#选择前缀)在 $[0,b)$ 和 $[0,b]$ 的两侧界，给出 $\|\jmath\|=j_0/2$。

对任意整数 $M\ge1$，把下列读数加到末端选择中，
$$
   Q_M(t)=
      \int_{\substack{l\ge1,\ 0<h\le b_0\\
          |\log l+\log(1/h)-t|\le M}}
             l\,\mathrm d_h K_h(l)\,dl .
$$
它是[可用费用](corner.md#局部式)。从 $0$ 积至 $k\log2$ 后，每一对最多算 $2M$ 长度，且 $l\le 2^k e^M$，故总和至多为 $C_M P_k$。令 $Q_M(T_i)=o(T_i)$ 对所有固定 $M$ 成立，同时要求[直线端公式 (1)](line.md#孤立圆角的直线端保留了多少角信息)中的 $L(T_i)=o(T_i)$。由此
$$
      \kappa_{i,b_0}\{|u+v-1|\le M/T_i\}=o(1).                     \tag{3}
$$
这个要求只控制放大前的固定宽度。它没有排除放大后恰落在 $u+v=1$ 的极限质量。

## 在两个上端截角

以下 $0\le\tau\le1$，$R=e^{\tau T}$，$0<c\le b_0$，$s=\log(1/c)/T$。缩写 $\kappa_i=\kappa_{i,b_0}$，$\jmath_i=\jmath_{i,b_0}$。要比较的量为
$$
 \begin{aligned}
    J_i(\tau,s)&=\jmath_i\{\tau'\le\tau,\ v\ge s\},\\
    K_i(\tau,s)&=\kappa_i\{u\le\tau,\ v\ge s\},\\
    H_i(\tau,s)&=\kappa_i\{u\le\tau,\ v\ge s,\ u+v>\tau\}.
 \end{aligned}
$$
证明目标是
$$
                    J_i(\tau,s)=K_i(\tau,s)-H_i(\tau,s)+o(1).      \tag{4}
$$
这里有两套误差量词。

* 对 $s$ 在任一固定 $[s_1,s_2]\subset(0,\infty)$，误差在 $(\tau,s)$ 上的 $L^1$ 范数趋零，在 $\tau=1$ 上对 $s$ 的 $L^1$ 范数也趋零。
* 对 $c$ 固定为二进角，先取 $i$ 的上极限，再令 $c\downarrow0$。误差在 $\tau$ 上的 $L^1$ 范数和 $\tau=1$ 的绝对值都趋零。这一步负责 $v=0$。

### 圆弧读数

用[孤立圆角 (1)](cap.md#孤立的圆角)，$E_c(\tau T)/(c T)$ 在上述两套量词下等于 $J_i(\tau,s)+o(1)$。具体地，记 $m=\tan(c/2)$，将[半径变分的 $\Delta_c$](../modular/fillet.md#公式)折到半段，得
$$
  \frac{\Delta_c(e^t)}{2c}
    =\frac{2m}{c}\int_0^{c/2}
       \left(1-\frac{\tan(\theta/2)}m\right) W_c(t,\theta)\,d\theta .
$$
$W_c$ 是[单肩读数](../modular/solo.md#误差)，换成 $J_\infty/2$ 只付 $C U_{2c}$。故所需误差的绝对值至多为
$$
 \frac CT+
 \frac CT\int_0^T\left[
     U_{2c}(t)+c^2(X+Y)(t)
          +\int_0^c\frac{\theta}{c} J_\infty(e^t,\theta)\,d\theta
                 \right]dt .                                       \tag{5}
$$
负时间一段用单点界和 $X(t)\lesssim e^t$。第一种量词中，$ds=-dc/(cT)$，由[单肩角带的和](../modular/solo.md#误差)以及
$\int_{\theta}^{b_0}(\theta/c)\,dc/c\le1$，总误差为 $O(1/T)$。第二种量词中，各二进角的右侧除首项以外对角度求和一致有界。取共同子列使每个固定角的代价有极限，和有界即得缩角结论。

### 尖角读数

$A_c(\tau T)/(c T)=K_i(\tau,s)+o(1)$。因为角平均少读的权恰为 $h/c$，另有 $l<1$ 的 $O(1/T)$。如 (5) 最后一项，积分或按二进角求和即可。此处及下文对固定角带的代价，均允许把原列再作可数次对角提取。

### 直线端读数

下面用[两根支线的夹逼 (3)、(4)](line.md#两根支线的夹逼)证明
$$
            \frac1{c T}\int_0^c B_{R,a}\,da
                     =H_i(\tau,s)+o(1).                            \tag{6}
$$
先固定充分小的 $\eta>0$。在上界中用 $B_{R,c}$。将 $1\le l\le R$ 切为 $d\le l\le2d$ 的二进段，最后一段允许截短。各段用 $h=d/(\eta R)$ 或 $c$ 中的较小者。按直线端 (4) 的误差，所付合计至多为
$$
         C\eta\sum_{\substack{d\text{ 为二进幂}\\1\le d<\eta cR}}
                            L(\log(d/\eta))\ \lesssim\ \eta P_{k_i} .
$$
常数不依赖 $\eta$。所取的 $L$ 用[角的局部式](corner.md#局部式)中的相邻尺度上盖，所以每个单位对数区间的上确界也有同阶前缀界。求和取点相隔 $\log2$，全部位于 $[0,T_i]$ 内。由 $h\le l/(\eta R)$，所得上界为
$$
       \kappa_i\{u\le\tau,\ v\ge s,\ u+v\ge \tau-M_\eta/T\}
                   +C\eta+O(1/T),
$$
取 $M_\eta$ 为大于 $3+3|\log\eta|$ 的整数。

下界用 $(1-\eta)B_{R,\eta c}$。对每个 $l$ 在直线端 (3) 中取 $h=\eta\min(c,l/R)$，则 $D_h\le\eta l$。由于 $K_h$ 随距离不增，可将下界改为 $K_h((1+\eta)l)$。换变量 $l'=(1+\eta)l$，保留 $1\le l'\le R$，再把角降至 $\eta\min(c,l'/R)/(1+\eta)$。由此所得下界为
$$
       \frac{1-\eta}{(1+\eta)^2}
       \kappa_i\{u\le\tau,\ v\ge s+M_\eta/T,\ u+v\ge \tau+M_\eta/T\}.
$$
这里从 $l=0$ 开始读 $B$，所取的 $l'$ 范围没有端点损失。

比较两式，角和尺度边界以外只付 $C\eta+O(1/T)$。在 $|u+v-\tau|\le M_\eta/T$ 的薄层，对 $\tau$ 积分时由 Fubini 得 $O(M_\eta/T)$，$\tau=1$ 用 (3)。在 $s\le v\le s+M_\eta/T$ 的薄层，第一种量词中同样对 $s$ 积分；第二种量词中即 $c e^{-M_\eta}\le h\le c$，每一点只属于有界多个这样的二进角带。按固定整数 $M_\eta$ 和二进 $c$ 同时取极限，角带质量的极限之和有限。故先用两套量词、再令 $\eta\downarrow0$，证明 (6)。

代入[直线端 (1)](line.md#孤立圆角的直线端保留了多少角信息)即得 (4)，该式所余 $L(\tau T)/T$ 由前缀上界和选末端时的要求处理。

## 合并两个坐标

对第一种量词，可先重取子列使 (4) 在几乎处处 $(\tau,s)$ 和末端几乎处处 $s$ 成立。对 $0<\tau<1$，右端的测度恰为 $\kappa_i^\le\{u+v\le\tau,\ v\ge s\}$，对 $\tau=1$ 直接用已分好的 $\kappa_i^\le$ 在 $v\ge s$ 的质量。此处上标 $\le$ 仍在原测度上按 $u+v\le1$ 分割。除至多可数条有原子的坐标线外，弱极限可直接通过。对任一固定小角表中的 $b$，当 $s>0$ 时 $e^{-sT_i}$ 终将小于 $b$，故可以先用 $\kappa_{i,b}^\le,\jmath_{i,b}$，再把 $b$ 缩到零。这样证出两边在 $v>0$ 的矩形读数相同，包括时间上端的可能质量。

对第二种量词，固定 $c$ 后左端是 $\jmath_{i,c}$ 的时间分布函数，右端是 $\Phi_\#\kappa_{i,c}^\le$ 的时间分布函数。它们在几乎处处内部点收敛，在 $\tau=1$ 读总质量。于是缩角后两时间边缘完全相同。扣掉已证明的 $v>0$ 部分，得到 $v=0$ 的等式。这证明 (2)。两侧都没有将弱极限的边界点按需要重新分配。

特别地，若 $j_0=0$，那么 $\kappa$ 只能留在 $u\ge1/2$ 且 $v\ge1-u$ 的部分。若 $p_*=0$，则全体角接触都能在同一条前缀内到达圆盘尺度。这两个陈述各自只排除一种损失。

另由[反角阶梯的转矩比较](../selection/torque.md#在已选前缀上的后果)，在所述前缀条件下有 $\alpha=0$，因而 (2) 的两张极限测度实际都为零。该论证不需要先取得本页的输运关系。由[逐档几何费用 (11)](../selection/bootstrap.md#闭口与局部求和)另有方环闭口的增长率 $n_*=0$。
