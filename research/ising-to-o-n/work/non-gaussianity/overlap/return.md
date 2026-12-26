# 两个近点之间的高首越按出行半径计费

**研究推导，待复核。** 沿用[首越两侧的对数费用](cut.md)及[两条外段](../stair/outer.md)的记号。先在有界度、边强有界的有限零场铁磁球面图上，$N=3,4$。保留两条外段的共同余表 $q$。当中段要先远行再折返时，使用一枚真实的一访和原二荷之间的双角 Cauchy。这一步同时保留原先两根之间的近距离衰减和远处的二荷衰减。

## 二荷乘一访

取 $i,j,x$ 两两不同，$r=q_iq_j$，所有端腿含实际半径。写
$$
  K_q(i,j)=\langle z_i^2\bar z_j^2\rangle_q,\quad
  H_x^q(i,j)=\langle z_x^2\bar z_i\bar z_j\rangle_q,\quad
  M_i=\langle z_i^3\bar z_j\bar z_x^2\rangle_q,\quad
  M_j=\langle z_j^3\bar z_i\bar z_x^2\rangle_q .
$$
则
$$
       \boxed{\qquad K_q(i,j) H_x^q(i,j)\le\sqrt{r M_i M_j}.\qquad}  \tag{1}
$$
事实上给定平面振幅 $p_v=|z_v|$ 后，记条件 XY 角荷矩为 $c(A)$。任意整数荷表 $A,B$ 有
$$
       c(A)c(B)\le\sqrt{c(A+B)c(A-B)} .
$$
由[双角 Gram 式 (3)](../../infrared/sharpness/flow.md#平方恒等式)，取两份系数向量的下标为 $A+B,A-B$，对其内积作 Cauchy。取 $A=2i-2j$，$B=2x-i-j$。两边乘入物理半径因子后，左边比右边多 $p_i p_j\le\sqrt r$。每份含半径的条件矩都非负且对振幅递增，由圆周 Ginibre 得到。因此用[两块振幅 FKG](../../os/vector/cluster.md#振幅单调差与正链权)把两个条件均值的乘积放大到同一次振幅抽样下的乘积，再对右边用 Cauchy 即证 (1)。

令 $\Pi_{ij}$ 为指定 $w\to i$ 和 $j\to f$ 两条外段的未归一联合桥测度，初始平方半径一，$q$ 为它们的共同末图。可带任意 $[0,1]$ 外段筛选。则
$$
 \boxed{\quad
  \int \frac{K_q(i,j)}{r^2}\frac{H_x^q(i,j)}{q_x}\,d\Pi_{ij}
  \ \le C\,G(w,i)G(j,f)G(i,j)
                         \sqrt{K(i,x)K(j,x)} .
  \quad}                                                            \tag{2}
$$
由 (1) 及 Cauchy，只须证明
$$
    \int\frac{M_i}{r^{3/2}q_x}\,d\Pi_{ij}
          \le C G(w,i)G(j,f)G(i,j)K(i,x)
                                                                    \tag{3}
$$
及互换 $i,j$ 与 $w,f$ 的式子。

先不带逆幂。在初图把 $j\to f$ 的两腿放在平面以外的一根实轴 $X=\sqrt2s^3$ 上，$w\to i$ 的两腿用 $\bar z_w,z_i$。用实际时间接回，放开筛选，有
$$
     \int M_i\,d\Pi_{ij}
          \le \langle X_j X_f z_i^4\bar z_j\bar z_x^2\bar z_w\rangle
          \le G(j,f)\langle z_i^4\bar z_j\bar z_x^2\bar z_w\rangle .
$$
第一步只保留指定接法，第二步是两块反序。平面上正荷全在 $i$，由[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)先从 $w$ 再从 $j$ 各抽一次，留下 $K(i,x)$，即得所需上界。对 $M_j$ 则把 $w\to i$ 放在空轴。两式分别把一条外段放在与三荷同号的根上，因而都保留同一个 $G(w,i)G(j,f)$。

恢复逆幂时，给定全部桥、边数与配对，补入 $M_i$ 的三条桥在 $i,j,x$ 三点分别至少有三次、一次、两次接合。每点还留有空槽参数 $N/2$，足以支付 $3/2,3/2,1$ 的三个逆矩。具体同[末表逆幂 (3)](interval.md#先固定数目的旧桥)，按单纯形矩付三点总接合数的固定幂，再同时将三根初始平方半径放大到 $e$ 吸收。此图上重复上述比较，用[两根恢复 (1)](interval.md#撤掉两根的平方半径)或[积分半径导数 (8)](../traceaxis/slope.md#积分两侧的导数)将每个固定次数的结果换回原图。后一方式也适用于额外改动的星不在两根上。由此得 (3)，从而得 (2)。

## 把中段的远行留下

取三维最近邻零场 $N=3,4$，在[偶周期磁化率端点](../../continuity/endpoint.md)处先取热力学极限。高度 $H$ 满足 $|H(v)-H(u)|\le C_H|v-u|_\infty$，常数固定。在周期图只需以下蕴含，在所用大盒内从 $i$ 走至 $H\ge b$ 时，若 $b-H(i)\ge d$，必先走出 $i$ 的半径 $c d$ 盒，$c>0$ 固定且可取小。取 $d\ge C L$，$C$ 足够大，$L\le|i-j|_\infty<2L$。给两外段以后中段 $\mu_{ij}^q$ 命中 $\{H\ge b\}$ 的质量记作 $R_{q,b}$。若 $b-H(i)\ge d$，则
$$
             R_{q,b}\le \frac{C'}d
               \sum_{cd/2\le |x-i|_\infty\le cd} H_x^q(i,j)/q_x .
$$
因为到达必须经过该环带的至少常数倍 $d$ 个异点。对每个 $x$，只上控整条中段命中 $x$ 的质量。由[命中条件下的 Beta 律 (7)](../traceaxis/slope.md#同一点的时间分布)，它正是 $(1+N/2)H_x^q(i,j)/(2q_x)$。没有断言被要求远行的路径仍有同样的停留律。

结合 (2)，得
$$
 \boxed{\qquad
   \int R_{q,b}\frac{K_q(i,j)}{q_i^2q_j^2}\,d\Pi_{ij}
        \le C G(w,i)G(j,f)G(i,j)\,d^2 b_{\lfloor c' d\rfloor}^2 .
       \qquad}                                                      \tag{4}
$$
这里 $b_l^2$ 为初图二荷轴值，$c'>0$ 可减小，使用两根到环带距离至少 $c'd$ 及轴向上界。两侧先在有限周期上用相应关联，固定 $R,d$ 再取热力学上极限。

## 慢增长下只剩小距离

设 $x=\limsup_{L\to\infty}\log_L X_L=1$，$X_L$ 为初图磁二点盒和。此处的 $x$ 不再表示插入位置。于是 $p=1$，且对任意 $\epsilon>0$，
$$
   G(i,j)\lesssim_\epsilon L^{-2+\epsilon},\qquad
                    b_{\lfloor c'd\rfloor}^2\lesssim_\epsilon d^{-4+\epsilon}.
$$
见[轴值与盒和](../../large-charge/tensorhardy.md#轴值和盒内和)和[二荷下界](../twoplane/current.md#结论)。取[宽纪录](../twoplane/regular.md#结论)上的两根非负光滑体窗 $w,f$，位于固定倍数盒内，权为 $R^{-3}/\sqrt{g_R}$ 乘母窗，要求 $G(w,f)$ 有固定正下界。则 $G(w,i),G(j,f)\lesssim\sqrt{g_R}\lesssim_\epsilon R^{-1+\epsilon}$。用 $\mathbb P$ 记普通桥概率，$Q=Q_{CR}$。任取固定 $0<\delta<1$，存在 $c_\delta>0$，使得
$$
 \boxed{\quad
 \frac1R\int_{-CR}^{CR} db\,
   \mathbb E_{\mathbb P}\int_{t<u_b<s}
    \mathbf1_{\{i,j\in Q,\ i\ne j,\
            \max(|i-j|_\infty,b-H(i))\ge R^\delta\}}
       D(t,s)\,dt\,ds \lesssim R^{-c_\delta}.
 \quad}                                                             \tag{5}
$$
约定 $|H(i)|\le C'R$ 于 $Q$，$D(t,s)$ 用两外段留下的表，$u_b$ 为首越入步。允许 $H$ 为真格面高度或由独立波形先给定的有界 Lipschitz 扰动。

为证，对 $l=|i-j|_\infty\in[L,2L)$、$b-H(i)\in[d,2d)$，$d\ge C L$ 的二进档，按两外段切开。(4) 的左边正是这对位置在命中下所付费用，第一条外段限在首越前。共有 $O(R^3 L^3)$ 对，每对可用的高度长度至多 $d$。于是单档除以 $R$ 后至多
$$
                          C_\epsilon R^\epsilon L/d .               \tag{6}
$$
余下分两类。$l\ge R^{\delta/2}$ 且 $b-H(i)\le l^{1+\kappa}$ 时直接用[分离档 (1)](cut.md#结论)，其中 $\kappa>0$ 按 $\delta/2$ 选取。若 $l\ge R^{\delta/2}$ 而高度差更大，(6) 给 $L/d\lesssim R^{-\kappa\delta/2}$。若 $l<R^{\delta/2}$，则 $b-H(i)\ge R^\delta$，同样由 (6) 付 $O(R^{-\delta/2})$ 的比例。取足够小的 $\epsilon$ 并对二进档求和，即证 (5)。

(5) 在给定高度窗及大盒内消去了所有固定幂尺度的费用，不限制中段实际往返多少次。由[同点导数](../stair/outer.md#先扣两外段)同点项无正费用。目前仍须控制 $l$ 与 $b-H(i)$ 同时为 $R^{o(1)}$ 的部分，不能把 (5) 的右侧直接对 $\delta\downarrow0$ 求和。
