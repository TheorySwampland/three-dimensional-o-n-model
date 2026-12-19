# 正场贯穿路的加权访问与刚度上界

取三维最近邻 XY 模型的 $\beta_\chi$。记 $G$ 是全格零场自由态点积，$g(d)=G(de_1)$，$X_d$、$Y_d$ 是半径 $d$ 的立方体、中央坐标平面内点积和。沿用[正场层](layer.md)的记号，$T=\mathcal T_R$ 是原标准自由侧壁柱的固定端曲率，$r=\lfloor R/16\rfloor$，$W=W_{\lfloor r/8\rfloor}$ 是小立方体的全正边界中心磁化。正场 $h>0$ 的全格读数记为 $M=M(h)$、$\chi=M/h$、横向二阶矩长度 $\xi$、$\rho(h)=h M\xi^2$ 及 $Q(h)=h M\xi^3$。定义
$$
 \mathcal B_R(a)=1+\sum_{\substack{d=2^j\le R\\j\ge0}}
 g(d)\min\{a d,\ X_{4d}[1+\log_+(a d/X_{4d})]\}.
$$

## 有限尺度结论

令 $R$ 充分大。取 $h=0$ 时约定 $M=0$，$S=R^2 W^2/T$，没有纪录条件。也可取任意 $0<h\le1$，此时要求 $T$ 为历史纪录且 $R\rho(h)\le c_0 T$，$c_0>0$ 取[正场层 (3)](layer.md)中的常数，令
$$
 S=\min\{R^2W^2/T,\ W/(Rh)\}.
$$
对 $1\le s\le r/8$，有
$$
 \boxed{\quad S\ge c,\qquad
 Y_s\le C s^2 (W+M)^2+C S\mathcal B_R(S).\quad}                        \tag{1}
$$
此式没有关于 $Q$ 或临界指数的假设。例如若 $g(d)\le C_\alpha d^{-2+\alpha}$，$1/2\le\alpha\le1$，则对 $a\ge c$，
$$
 \mathcal B_R(a)\le C_\alpha
 \begin{cases}
  \log^2(2+a),&\alpha=1/2,\\
  a^{2-1/\alpha}, & 1/2<\alpha<1,\\
  a(1+\log_+(R/a)),&\alpha=1 .
 \end{cases}                                                            \tag{2}
$$
其中 $\alpha=1$ 由临界红外界成立。也可直接代入实际的 $g(d),X_{4d}$。

## 二阶矩体积有界的推论

另设[二阶矩体积](../lee/volume.md) $Q(h)$ 在 $0<h\le1$ 有界。写 $D=\log(2+T)$。在 $T$ 创纪录且充分大时，令 $\ell=\lfloor R/T\rfloor$，$A=T^{4/3}D^{1/3}$。则
$$
 \boxed{\quad A\le C\mathcal B_R\!\left(\frac{X_\ell}{\ell A}\right).\quad}       \tag{3}
$$
结合 (2)，在相应点态上界以及 $Q$ 有界的条件下，每个 $R$ 有
$$
 \boxed{
 \begin{array}{ll}
 T^4 D\le C\log^6(2R),&\alpha=1/2,\\[2pt]
 T^{4\kappa+(2+\alpha)(\kappa-1)}D^{\kappa+2(1-\alpha)(\kappa-1)}
   \le C_\alpha R^{3(2\alpha-1)},&1/2<\alpha<1,\quad\kappa=3-1/\alpha,\\[2pt]
 T^{11}D^2\le C R^3\log^3(2R),&\alpha=1 .
 \end{array}}                                                           \tag{4}
$$
常数允许依赖所假定的界。特别是仅假设 $Q$ 有界就有 $T\lesssim R^{3/11}\log^{1/11}(2R)$，由末式分 $T\le R^{1/4}$ 与 $T>R^{1/4}$ 即得。上述各式仍未证明 $T$ 一致有界。

## 同时控制首达前的所有层宽

在 $Q_{4r}\setminus Q_r$ 中，内外固定边界对应场 $u,v$。取[正场层 (4)](layer.md)的 $D_*$、$w=h\mathbf1_{D_*}$、$K=K_{u+v+w}$，$T_h=u^\mathsf T K v\gtrsim T$。记 $F_l$ 为半径 $l$ 的立方体边界，$A_l=\sum_{z\in F_l}(Ku)_z$ 在 $F_l\subset D_*$ 上定义，其余置零。该文给出
$$
 \sum_l A_l\le C R L,\qquad L=ST/W .
$$
在 $7r/4\le l\le9r/4$ 内选一个整数 $l$，使每个整数 $d\ge0$ 同时满足
$$
 \sum_{k=0}^d A_{l-k}\le C(d+1)L.                                      \tag{5}
$$
这是单侧极大不等式。具体地，每个坏点选一个违反 (5) 的区间，从最长者起贪心保留不相交的区间，三倍放大覆盖所有坏点。坏点数至多为 $3\sum A_l/(C L)$，取大常数即可。

按[正场层](layer.md)的横向核开路取概率律 $\mathbb P$，起点权 $u$、终点权 $v$，归一化 $T_h$。记 $i$ 为首达 $F_l$ 的位置，$\tau$ 为该步。时刻 $n$ 在位置 $z_n$，当前参数 $p^n$，$\mathcal F_n$ 表示该步取标记之前的资料。令
$$
 U_f(n)=\sum_y K_{p^n}(z_n,y)p_y^n f_y,\qquad
 b_n=U_v(n)/W .
$$
这里 $K_{p^n}$ 取场 $p^n(u+v+w)$ 与两端同时降权的边。对 $n\le\tau$ 有 $0<b_n\le1$。由[正场层的访问估计](layer.md)，$F_l$ 上总访问数期望至多 $C W A_l/T_h\le C S$，故 $S\ge c$。令 $\mathcal I$ 为 $n<\tau$ 且 $1\le l-|z_n|_\infty\le\lfloor r/4\rfloor$ 的时刻。式 (5) 与同一访问估计给出
$$
 \mathbb E\#\{n\in\mathcal I:\ l-|z_n|_\infty\le d\}\le C S d
 \quad(d\ge1).                                                         \tag{6}
$$

换终点的比值 $U_{\mathbf1_{F_l}}(n)/U_v(n)$ 停于 $\tau$ 是非负鞅，因 $\tau$ 之前两个递推都没有局部停止项，共同跳步权约去。初值的期望为 $A_l/T_h\le C L/T$。故由鞅最大不等式，在概率至少 $3/4$ 的事件上同时有
$$
 U_{\mathbf1_{F_l}}(n)\le C S b_n \qquad (n\le\tau).
$$
可先停在有界步数再取极限。在[正场层 (7)–(8)](layer.md)中保留单点删减上界里的实际距离 $G(i-z_n)$，不把距离压缩到法向。于是上述事件上有
$$
 Y_s\le C s^2(W+M)^2+C S\left(1+\sum_{n\in\mathcal I} b_n G(i-z_n)\right).
                                                                            \tag{7}
$$

## 对首达点附近的访问求矩

采用[零场桥的有序矩](visit.md)的方法。对任意确定的半径 $2d$ 立方体 $B$，当 $n\in\mathcal I$ 且 $z_n\in B$ 时，
$$
 \mathbb E\!\left[\sum_{j\in\mathcal I,\ j>n}
       \mathbf1_{z_j\in B}\,\middle|\,\mathcal F_n\right]
       \le C X_{4d}/b_n.                                                 \tag{8}
$$
事实上对 $y\in B\cap D_*$，每次抵达 $y$ 时的原后缀权至多 $C p_y^j W$，改在 $y$ 立即停止的权至少 $c p_y^j$，局域比较对任意已削弱状态成立。把各个后缀改在 $y$ 停止，给定 $\mathcal F_n$，所有这些停止路的权和至多 $K_{p^n}(z_n,y)p_y^n$。故该点访问次数的条件期望至多
$$
 C W K_{p^n}(z_n,y)p_y^n/U_v(n).
$$
由 $2K_{p^n}(z_n,y)\le G(y-z_n)$，对 $y$ 求和即得 (8)。其间允许走出 $D_*$ 后再返回。

归纳得对每个整数 $k\ge1$，
$$
 \mathbb E\!\left[
 \sum_{n<j_1<\cdots<j_k,\ j_m\in\mathcal I}
  \prod_{m=1}^k b_{j_m}\mathbf1_{z_{j_m}\in B}
          \,\middle|\,\mathcal F_n\right]\le(C X_{4d})^k/b_n .
$$
末尾的条件矩分母与当前乘积中的 $b_{j_1}$ 相消，再用 (8)。

令 $V_d=\sum_{n\in\mathcal I,\ |z_n-i|_\infty\le d} b_n$。展开 $e^{tV_d}-1$，按首个选中时刻 $n$ 分类。此时 $n$ 必为 (6) 的候选，后续选中点都在 $z_n+Q_{2d}$ 内。用 $e^{t b}-1\le2t b$（$0\le b,t\le1$），选 $t=c/X_{4d}$，按上述条件矩对后续选中点求几何级数，连同首个因子至多 $C t$。因此
$$
 \mathbb E e^{t V_d}\le1+C t S d,\qquad
 \mathbb E V_d\le C\min\{S d,\ X_{4d}[1+\log_+(S d/X_{4d})]\}.
$$
计算时只在 $\mathcal F_n$ 已知位置 $z_n$ 后指定立方体，没有提前条件化首达点。由 $G(i-z_n)\le g(|i-z_n|_\infty)$ 按二进壳相加，(7) 中加权和的期望至多 $C\mathcal B_R(S)$。取其不超过四倍期望且满足 (7) 的记录，即证 (1)。

在 (2) 的假设下 $X_{4d}\lesssim d^{1+\alpha}$。函数 $x\mapsto x(1+\log_+(a d/x))$ 随 $x$ 不减。对 $d^\alpha\le a$ 在壳和中用 $C d^{2\alpha-1}[1+\log(a/d^\alpha)]$，其余用 $C a d^{\alpha-1}$。求和给出 (2)。

## 两个正场尺度

现假定 $Q$ 有界并取一个充分大的纪录，故 $T\to\infty$ 时 $R\to\infty$。由[临界零剩余刚度](../continuity/onset.md)与[主文 (7)](proof.md)有 $T=o(R)$。选两个场 $h,h_*$ 满足
$$
 hM(h)=(c_1 T/R)^3,\qquad
 h_*M(h_*)=C_0 T/(R^3 D^2).
$$
先固定 $c_1$ 充分小、$C_0$ 充分大。两场均趋零，由正场磁化连续、递增可选。第一场使 $R\rho(h)=c_1 T Q(h)^{2/3}\le c_0 T$，故可用 (1)。第二场使
$$
 W\le C M(h_*).
$$
确实，取 $R'=\lfloor\lfloor r/8\rfloor/5\rfloor$，由[软硬混合扭角 (4)](arm.md)在 $R'$ 处应用一臂上界，用 $W\le W_{5R'}$、$\mathcal T_{R'}\le T$ 及 $t/\log^2(2+t)$ 随 $t>0$ 不减即可。

记 $b=\lfloor R(D^2/T)^{1/3}\rfloor$，有 $b/\ell\asymp(T D)^{2/3}$。由 $Q$ 有界，$\xi(h)\lesssim\ell$，$\xi(h_*)\lesssim b$。故至少一半横向行和在相应半径的大常数倍内，由横向核至多为 $G/2$ 及体积和倍增，
$$
 M^2\le C X_\ell/\ell^3,\qquad
 W^2\le C X_b/b^3\le C X_\ell/(\ell^2 b).
$$
末步用[滑动红外界](../infrared/scale.md)。取 $s=\lfloor\epsilon\ell\rfloor$，由同一红外界及坐标压缩，
$$
 Y_s\ge c X_s/s\ge c\epsilon X_\ell/\ell,\qquad
 s^2(W+M)^2\le C\epsilon^2 X_\ell/\ell .
$$
固定 $\epsilon>0$ 充分小，再取 $T$ 充分大，令 $s\le r/8$。代入 (1) 吸收末项。写 $Y=X_\ell/\ell$，得到
$$
 Y\le C S\mathcal B_R(S),\qquad
 c\le S\le\frac{W M}{R hM}\le C\frac{Y}{T}\sqrt{\ell/b}\le C Y/A .
                                                                            \tag{9}
$$
利用 $\mathcal B_R(Ca)\le C\mathcal B_R(a)$（$C\ge1$）与单调性即得 (3)。

在幂律上界下，$W^2\le C b^{-2+\alpha}$，故还有
$$
 S\le C T^{-1}\sqrt{Y\ell^\alpha}\,(T D)^{-(2-\alpha)/3}.               \tag{10}
$$
若 $1/2<\alpha<1$，则 $Y\le C S^\kappa$。对 $S^\kappa$ 用 (9) 中的 $S$ 上界 $2-\kappa$ 次方及 (10) 的 $2(\kappa-1)$ 次方，得到
$$
 Y\le C Y\ell^{\alpha(\kappa-1)}
  T^{-\kappa}(T D)^{-[\kappa+2(1-\alpha)(\kappa-1)]/3}.
$$
两边消去 $Y$，立方并代入 $\ell\le R/T$ 即得 (4) 中式。若 $\alpha=1/2$，直接由 (2)、(3) 用 $\log(2+R)$ 控制对数。若 $\alpha=1$，取 $\kappa=2$，只需在上式右侧多乘 $\log(2R)$，因 (2) 与 $S\ge c$。一般 $R$ 可取其前缀内的纪录最大值，因 (4) 各右端均随半径不减。

临界性用于 $T=o(R)$、红外比较与 $\alpha=1$ 的输入。若 $Q$ 有界，(3) 在任何无界纪录上都强迫加权访问壳和至少按 $T^{4/3}\log^{1/3}(2+T)$ 增大。尚无足够小的壳和上界，也没有从临界性推出 $Q$ 有界。
