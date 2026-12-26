# 每个净荷分位数的过隙与原扇区能量

**研究推导，待复核。** 三维最近邻 XY，取 $\beta_\chi$ 自由态，不要求全格距极限。采用[有限窗](finite.md)的自由横截面、无界曲率纪录 $T=\mathcal T_R$、体窗尺度 $a_3=\sqrt{X_R/R^3}$。给定 $0<h\le h_*$，写

$$
 h_* = \frac{c_0 A_3(T)}{R^3 a_3},\qquad
 D=D(h)=\frac{h R^3a_3 T}{A_3(T)} .
$$

$c_0$ 足够小。若改用[全格距](tilt.md)假设，也可以直接取 $a_3$ 换作 $a_R$，$A_3(T)$ 换作 $T^{1-\theta}$。用[割面](flow.md)的记号 $B_{v,h}$、$b_{v,h}$、$Q$、$J$、$V$、$S$，$m$ 为完整第二能级隙。无纵场的扇区能量为 $E_j$，$d_j=E_j-E_{j-1}$。

## 不同整数的互异过渡点

给定 $0<\epsilon<1/2$。存在常数 $0<a<b$ 和含至少 $cT$ 个连续正整数的集合 $\mathcal I_R\subset[cT,CT]$，与 $h$ 无关。对每个 $\tau\in[\epsilon,1-\epsilon]$，每个 $j\in\mathcal I_R$ 均有唯一
$v_j=v_j(h,\tau)\in[a/R,b/R]$ 满足
$$
                 \|\mathbf1_{Q\ge j} b_{v_j,h}\|^2=\tau .
$$
$j$ 增加时 $v_j$ 严格增加，且对充分大纪录，
$$
 \boxed{\qquad
  \sum_{j\in\mathcal I_R}\big[R m(v_j,h)\big]^2\le C_\epsilon D(h),
  \qquad
  R|v_j(h,\tau)-d_j|\le C_\epsilon D(h).
 \qquad}                                                         \tag{1}
$$
第一式使用完整能隙而无截断。第二式在 $D(h)\ll1$ 时特别有用。每条过渡曲线在 $h>0$ 实解析，连续延至 $h=0$ 处原第 $j$ 个临界偏移 $d_j$。并有
$$
 \sum_{j\in\mathcal I_R}\int_0^{h_0}
       [R m(v_j(h,\tau),h)]^2\,\frac{dh}{h}
       \le C_\epsilon D(h_0),\qquad 0<h_0\le h_* .                 \tag{2}
$$
例如 $h=(R^3X_R)^{-1/2}$ 给 $D\le C\sqrt T$，可要求割面净荷在 $j$ 两侧各占一半。此时至少 $cT$ 个**互异偏移**同时满足 $R m\le C T^{-1/4}$。若有全格距假设，上界换为 $C T^{-(1-\theta)/2}$。这里平分的是两个相邻半轴。固定奇偶平分仍见[反向缝](fixed.md)，其计数允许重数。

## 单调性与整数误差

先取固定 $h>0$。割面律在每个整数上严格为正，由 Fourier 坐标的严格正性。对任意 $v'>v$，新律随机大于等于旧律按 $e^{(v'-v)Q}$ 指数倾斜后的律。事实上在[割面实根逼近](flow.md#绕数的有限图比较)中，单独偏移本面给出后者，在其它面也增加偏移只会增大每个有序 Bernoulli 参数。固定整数的尾概率和指数倾斜后尾概率在去逼近时都收敛。故
$$
 \partial_v\Pr_{v,h}(Q\ge j)
 \ge \operatorname{Cov}_{v,h}(Q,\mathbf1_{Q\ge j})
 \ge \Pr_{v,h}(Q\ge j)\Pr_{v,h}(Q<j)>0 .                          \tag{3}
$$
第二步在两个半轴上的条件均值至少相差一。正场下简单首投影实解析，故每个过渡点局部唯一并随 $h$ 实解析。

令 $k_\tau(v)$ 为满足 $\Pr_{v,h}(Q\ge k)\ge\tau$ 的最大整数 $k$。对 $k=k_\tau$ 的两侧极限同有
$$
        |k-J|\le C_\epsilon\min(V,\sqrt V).                          \tag{4}
$$
确实，$\Pr(Q\ge k)$ 和 $\Pr(Q\le k)$ 都至少为 $\epsilon$，给出平方根界。当 $V<\epsilon/16$，必有 $|k-J|\le1/4$，于是
$|J-k|\le\mathbb E(Q-k)^2=V+(J-k)^2$，得线性界。按 (3) 和点质量严格为正，$k_\tau$ 每次只升一格。

取[平均荷区间](flow.md#读回压强)的固定 $a,b$。该论证给出与 $h$ 无关的常数 $c_1,C_1$，使
$$
 c_1 T\le J(a/R)\le J(2a/R)\le C_1 T,
 \qquad (C_1+1)T\le J(b/(2R))\le J(b/R)\le C_b T .
$$
这里先固定 $b$，再选 $c_0$。由[谱矩](flow.md#读回压强)
$$
 0\le S\le C_bD/R,\qquad m^2J'\le S,\qquad mV\le S,\qquad
                   2V^2\le S J'                                    \tag{5}
$$
可在首尾两个小区间各取一点使 $V\le C_b\sqrt{DT}$。由 (4)，分别在这两点有 $k_\tau\le C_1 T+O_\epsilon(\sqrt T)$ 和 $k_\tau\ge(C_1+1)T-O_\epsilon(\sqrt T)$。故取 $\mathcal I_R$ 为 $[(C_1+1/4)T,(C_1+3/4)T]$ 内整数即可。

## 平方隙和

在 $[a/R,b/R]$ 由[次能级斜率](slope.md)和 (4)，置 $M=Rm$，则
$$
     |(M^2)'|\,|k_\tau-J|
           \le C_\epsilon R M(1+\sqrt V)\min(V,\sqrt V)
           \le C_\epsilon R M V\le C_\epsilon RD .                  \tag{6}
$$
为把边界项也控制到同一量级，用 $|V(v')-V(v)|\le|J(v')-J(v)|$。这可由[三切口](triple.md)在两个面重合时读出，也可直接在上面的有序 Bernoulli 参数上用 $|p(1-p)-q(1-q)|\le|p-q|$ 再取极限。由已选的某一点 $V\le C_b\sqrt{DT}$ 及 $J$ 的上下界便有全区间 $V\le C_bT$。在 $J/T$ 经过 $[C_1+1/16,C_1+1/8]$ 和 $[C_1+7/8,C_1+15/16]$ 时，由 (5) 的 $\int M^2\,dJ\le C_b D$ 各选一点使 $M\le C_b\sqrt{D/T}$。由 (4)，这两点仍包住全部所需的过渡点。两端均有 $M^2 |k_\tau-J|\le C_\epsilon D$。在其间用 (6) 分部积分，得
$$
  \sum_{j\in\mathcal I_R} M(v_j)^2
      \le\int M^2\,dk_\tau
      \le\int M^2\,dJ+C_\epsilon D\le C_\epsilon' D .
$$
这给出 (1) 第一式。$D(h)$ 正比于 $h$，再积分即为 (2)。

## 撤去纵场

在 $v=v_j(h,\tau)$，写 $b_*=b_{v,h}$、$\lambda=\lambda_{v,h}$，记 $P_-=\mathbf1_{Q<j}$，$P_+=\mathbf1_{Q\ge j}$，$b_\pm=P_\pm b_*/\|P_\pm b_*\|$。有
$$
      1-\frac{\langle b_\pm,B_{v,0}b_\pm\rangle}{\lambda}
                          \le S/\epsilon .                            \tag{7}
$$
固定 $b_*$，$\langle b_*,B_{v,s} b_*\rangle$ 对实 $s$ 凸，因为中间是乘算子 $e^{sX}$。在 $s=h$ 值为 $\lambda$，导数由首值微分为 $\lambda S/h$。故降到零的损失至多 $\lambda S$。又 $B_{v,0}$ 与 $Q$ 对易且 $\|B_{v,0}\|\le\lambda$，所以把总损失按半轴拆开，两项都非负，各除以半轴质量即得 (7)。

若 $D/R$ 小于只依赖 $b,\epsilon$ 的固定常数，(7) 说明 $v k-E_k$ 在每个半轴的上确界与全体最大值之差都至多 $C_\epsilon D/R$。由[整数凸性](../../large-charge/mass.md)，当 $v>d_j$，左半轴最大值在 $j-1$，右半轴至少可取 $j$。当 $v<d_j$ 则反过来。遂有 $|v-d_j|\le C_\epsilon D/R$。若 $D/R$ 不小，仍有 $v\le b/R$ 和 $d_j\le C_b/R$，后者来自[纪录谱窗](../../lee/spectrum.md)的整数倍上界及凸性，因为 $j\le C_bT$。这完成 (1)。

以上给出必要的连续过渡路径。它没有给出正场下完整第二能级的反向下界，也没有把 $h=0$ 的单荷矩阵元下界提升至能排除无界纪录的量级。
