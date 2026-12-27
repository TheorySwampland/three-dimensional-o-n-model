# 各色均为偶次的局部单项式有二荷盒矩

**研究推导，待复核。** 在[真实端口的远处协方差](portface.md)中，对局部实色单项式还可估计任意固定阶的中心化盒矩。实色单项式内各色的次数可以任意大，常数只看支撑直径和待估的矩阶。以下三维最近邻 $N=3,4$，原温度的偶周期磁化率端点先取热力学极限。

## 结论

取一份实坐标单项式 $P$，每色的标号数都是偶数，所有位置在原点的固定半径 $L$ 以内，重复位置允许。令 $P_x$ 为整体平移，$P_x^\circ=P_x-\mathbb E P_x$。$w$ 是支于半径 $h$ 格盒的任意实权。写 $Y_h^{(2)}=\sum_{Q_h}\langle z_0^2\bar z_x^2\rangle$。则每个固定 $p\ge2$ 有
$$
    \boxed{\qquad
          \Big\|\sum_x w_x P_x^\circ\Big\|_p
                     \le C_{p,L}\sqrt{Y_h^{(2)}}\,\|w\|_{\ell^2} .
          \qquad}                                                   \tag{1}
$$
特别 $|w|\lesssim h^{-3}$ 时右侧至多 $C_{p,L}/h$，在[二荷纪录](appell.md#所需的估计)上还有 $C_{p,L} b_R(R/h)^\rho$ 的界，$h\le R$。这用四腿比较、红外上界及 $2\rho<3$。可先将 $p$ 加大到偶整数。

## 全部腿同色

选两块各至多二维，令 $X,Z$ 为不同块各一根轴。以 $H$ 表 $P$ 的任意偶数枚标号，$H^X$ 表这些标号均用 $X$ 色所得的单项式。先看 $w\ge0$。令
$$
           U=\sum_x w_x H_x^X,\qquad V=\sum_x w_x H_x^Z.
$$
给出第一块的平方长度表 $a$ 后，两者条件独立。条件均值 $u,v$ 分别递增、递减，由[块内角比较](../../os/vector/cluster.md#振幅单调差与正链权)和第一轴余弦的非负展开即知。用 $a$ 的正关联，$\|u^\circ\|_p\le\|u^\circ-v^\circ\|_p$，因为 $\mathbb E|u^\circ-t v^\circ|^p$ 对 $t\ge0$ 的导数非负。又
$$
             U-u=\mathbb E[U-V\mid U,a]-\mathbb E[U-V\mid a].
$$
故 $\|U^\circ\|_p\le3\|U-V\|_p$，也控制 $\|U-u\|_p$。

把 $X,Z$ 换成两根新轴的和与差，各除以 $\sqrt2$。$H^X-H^Z$ 的展开只含每种新色都是奇数枚的项。给出新坐标的绝对值后，按每点两色的次数奇偶把各项归并。同一位置设新坐标绝对值为 $r,t$，原有 $m$ 枚标号。给定两色奇偶 $a,b\in\{0,1\}$，此点二项式展开的绝对和满足
$$
  2^{-m/2}\sum_{\substack{j\equiv a\ (2)\\m-j\equiv b\ (2)}}
                     \binom mj r^j t^{m-j}\le C r^a t^b .
$$
确实 $r,t\ge1/8$ 时由 $r+t\le\sqrt2$ 即得。若有一个较小，$(r+t)/\sqrt2\le 9/(8\sqrt2)<1$，抽出 $r^a t^b$ 后的二项式至多乘 $C(1+m)^2$，该幂可由余下的几何衰减吸收。故归并后每种奇偶表只需保留每点每色至多一枚标号，系数以 $C_L$ 上控，表数也有固定上界。

将 $p$ 份展开相乘。给定绝对值后，各色符号是独立的铁磁 Ising，每项符号矩非负。因此系数逐项放大后，可回到只含这些保留标号的原图实色矩。将每份剩余的两色各腿用[移动实标签](../twoplane/current.md#移动单个实标签)沿有界步数移到相应的 $x$，再去掉偶对。后一步仍用条件符号矩非负及绝对值至多一。上界是每份在 $x$ 各留一枚新色的矩乘 $C_{p,L}$。对全部 $x$ 求和再用[二荷盒矩 (1)](../../large-charge/tensorhardy.md#结论)，得到所需同色估计。

## 混色标号

更一般地，$P$ 是两块单项式 $A,B$ 的积。给定 $a$ 后，$A,B$ 分别只读一块角。在每个二维块内按[余弦分解](portface.md#先给两块半径)展开。一维块保留符号积。对单个角和余弦，记其含半径的条件均值为 $u_\lambda$，另一块同样用 $v_\nu$。均在 $[0,1]$ 内，随 $a$ 的单调方向相反。给定 $a$ 后 $P$ 的条件均值是 $u_\lambda v_\nu$ 的有号和，系数绝对值恰是全部换用相应第一轴的展开系数。

### 条件均值

令 $U_x,V_x$ 是各块标号全部用所在块第一轴时的条件均值。则 $U_x-V_x\pm\mathbb E[P_x\mid a]$ 均递增。确实每项有 $u_\lambda-v_\nu\pm u_\lambda v_\nu$ 递增，按绝对系数相加即可。因而用[有序包络 (2)](../cascade/tree.md#用正关联控制任意局部函数)的同一证明，
$$
  \left\|\sum_x w_x\mathbb E[P_x^\circ\mid a]\right\|_p
       \le2\left\|\sum_x |w_x|(U_x^\circ-V_x^\circ)\right\|_p .
$$
两项各用上节的同色估计及 Jensen。

### 条件涨落

取同一 $a$ 的两份独立第一块角。对任意 $p$ 份含半径余弦，差的乘积有非负条件均值。确实角取 $\alpha+\gamma,\alpha-\gamma$，两份独立均匀角的参考测度由独立均匀 $\alpha,\gamma$ 推出。每项差为 $-2\sin L(\alpha)\sin L(\gamma)$ 乘半径因子，边作用为 $2J_{ij}\sqrt{a_i a_j}\cos(\alpha_i-\alpha_j)\cos(\gamma_i-\gamma_j)$。展开指数只留完全相同的两个实积分之积，$p$ 为偶数。符号块的同一结论由[两份不同场](../../embedding/association/sandwich.md#两份不同场)取共同零场，在乘积差中用和差变量展开即得。

给定 $a$ 和第二块，取第一块独立副本，将 $A_x$ 换成 $A'_x$。则
$$
   \left\|\sum_x w_x B_x(A_x-\mathbb E[A_x\mid a])\right\|_p
         \le\left\|\sum_x w_x B_x(A_x-A'_x)\right\|_p .
$$
右边的 $p$ 次矩可以逐项把 $w_x B_x$ 换成 $|w_x|$，角展开的系数换成绝对值。于是只留第一轴的标号差，其范数由三角及同色估计控制。第二块的剩余涨落
$\sum_x w_x\mathbb E[A_x\mid a](B_x-\mathbb E[B_x\mid a])$
同理。合并得到 (1)，常数对 $P$ 的次数一致。
