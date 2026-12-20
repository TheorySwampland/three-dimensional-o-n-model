# 单流访问的径向上界与两个荷的指数约束

采用[反射停止](foldcharge.md)的三维最近邻零场铁磁 XY 记号。先取自由边界热力学极限，固定 $\beta=\beta_\chi$。令
$$
 s=3-\limsup_{R\to\infty}\frac{\log X_R}{\log R},\qquad
 q_-=\liminf_{r\to\infty}\frac{-\log k(r)}{2\log r},\qquad
 q_+=\limsup_{r\to\infty}\frac{-\log k(r)}{2\log r}.
$$
由[反射尺度估计](../os/reflection.md)有 $1\le s\le 3/2$。定义
$$
 F(s)=\frac{3-s^2}{2-s}=2-\frac{(s-1)^2}{2-s}.
$$
本页证明
$$
 \boxed{\qquad s\le q_-\le F(s),\qquad
 q_+\le\min\left\{2,\frac{3-s}{s}F(s)\right\}.\qquad}                \tag{1}
$$
这里 $s\le q_-$ 由 $k\le g^2$ 和 $g(r)\lesssim X_r/r^3$ 得到，$q_+\le 2$ 是[全部荷的逐点下界](../infrared/sector.md#全部荷的逐点下界)的已有结论。新上界在 $s>1$ 时对 $q_-$ 给出严格小于二的结论，在 $s=3/2$ 同时压到 $q_-=q_+=3/2$。若两个轴向幂指数存在，写 $g(r)=r^{-1-\eta+o(1)}$，$k(r)=r^{-2q+o(1)}$，则
$$
 1+\eta\le q\le 2-\frac{\eta^2}{1-\eta}.
$$
确实，由[位置比较](../infrared/scale.md)，$g$ 的幂指数此时等于 $s$。这些限制仍允许 $s=3/2$。证明中不使用临界指数存在性。

## 共线时也可用反射

记 $H_{ij}(y)=\langle z_i z_j\bar z_y^2\rangle$，$r=\min(|i-y|_\infty,|j-y|_\infty)$，$m(r)=\lfloor r/4\rfloor$。对任何 $i,j,y$，有
$$
 \boxed{\quad
 0\le H_{ij}(y)\le
 \min\{G(i-y)G(j-y),C g(m(r))\sqrt{k(m(r))}\}.\quad}                    \tag{2}
$$
第二条上界允许 $y$ 恰在 $i,j$ 连线中间，两端距 $y$ 的比可以任意大。它本身在任意正逆温度下成立。

平移使 $y=0$，写 $G_a=G(a)$。当 $r<4$ 时直接用 $g(0)=k(0)=1$。其余情形用[背景矩阵式 (2)](../switch/background.md#同时对所有端点的矩阵不等式)和[三角式](../infrared/chain.md#三角式与一段路径)。具体地，$G_a>0$，存在 Hilbert 空间向量 $v_a$ 使
$$
 \frac{H_{ab}(0)}{G_aG_b}=1-\langle v_a,v_b\rangle
 =\tfrac12\|v_a-v_b\|^2+\tfrac12(1-\|v_a\|^2)+\tfrac12(1-\|v_b\|^2).
$$
右端后两项都非负。对任意长为 $n\ge1$ 的链 $p_0=i,p_1,\ldots,p_n=j$，用向量差的 Cauchy–Schwarz 得
$$
 H_{ij}(0)\le n\sum_{a=1}^n
  \frac{G_iG_j}{G_{p_{a-1}}G_{p_a}} H_{p_{a-1}p_a}(0).                  \tag{3}
$$

设 $m=m(r)\ge1$。在达到 $|i|_\infty$ 的有符号坐标方向选轴点 $u$，即 $u=\operatorname{sgn}(i_k)m e_k$，对 $j$ 同样选 $v$。第一步从 $i$ 去 $u$，末步从 $v$ 去 $j$。若 $u=v$，中间无需步子。若 $u,v$ 正交，经过 $u+v$。若 $u=-v$，取垂直于 $u$ 的另一个轴点 $w$，$|w|_1=m$，依次经过 $u+w,w,w+v$。每个中间点 $p$ 的一范数至多 $2m$，故
$$
 G_p\ge g(2m)\ge\max(G_i,G_j).
$$
所以 (3) 的每个比值至多一，链长至多六。相邻两点 $a,b$ 有共同的一个有符号坐标至少为 $m$。在该坐标的 $m/2$ 处反射，荷二外腿 $\bar z_0^2$ 与其余两腿 $z_a z_b$ 分居两侧。前者反射范数平方为 $k(m)$，后者的每条跨面二点腿至多 $g(m)$，用[荷四点配对界](../sector/matching.md)得范数平方至多 $2g(m)^2$。反射 Cauchy–Schwarz 代回 (3) 即得 (2)。

## 保留停止深度的有限尺度界

下文 $R\ge64$，记 $a_R=\lfloor R/16\rfloor$，$b=3Re_1$。有
$$
\begin{aligned}
g(3R)\le {}&
 C g(R)\sum_{r=0}^{\lfloor R/2\rfloor}(1+r)^2
  \min\{g(r)g(2R),\ g(m(r))\sqrt{k(m(r))}\}\\
&+ C R^2 g(a_R)\sum_{d=0}^{2R}g(d)
   \min\left\{\frac{1+d}{R}g(2R),\ \sqrt{k(a_R)}\right\}.             \tag{4}
\end{aligned}
$$
常数对 $R$ 一致。仍取[反射停止](foldcharge.md)的普通 $0$ 到 $b$ 开迹及每面两个独立折叠参数，按首次失败的点 $y$ 和面 $P$ 分类。在每个固定的 $y,P$ 上都能使用该文深层估计给出的 $4g(2d)H_{0b}(y)$，$d=d_P(y)$。包括 $d=0$，此时直接用[反射停止的式 (4)](foldcharge.md) 中的访问恒等式，$g(0)=1$。当 $|y|_\infty=r\le R/2$，有 $2d\ge R$，代入 (2) 得第一行。

当 $r>R/2$，$m(r)\ge a_R$，$g,k$ 轴向不增。由 (2) 得 $H_{0b}(y)\le Cg(a_R)\sqrt{k(a_R)}$。同时当 $d\le R/8$，用停止点前一层的差分估计，每个 $y,P$ 的质量还至多为
$$
 C g(2d)g(\lfloor R/4\rfloor)g(2R)(1+d)/R .
$$
在 $d>R/8$ 时用 $H_{0b}(y)\le g(\lfloor R/2\rfloor)g(2R)$ 也有此界，调大常数即可。两个界可以逐点取小，因为它们控制的是同一个停止事件。在每面每层至多 $C R^2$ 个点，得到第二行。取热力学极限时只用固定 $R$ 下有限多个格点关联。

## 半径的选择

任意预定 $t>0,\lambda>0$，对于每个充分大的实数 $L$，可在
$$
 L^t\le R\le L^{t+\lambda}
$$
内找到整数 $R$ 满足 $g(a_R)\le C_{t,\lambda}g(3R)$。事实上，这个区间有至少 $c\lambda\log L$ 个比值为 $128$ 的连续尺度，且后一尺度的 $a_R$ 至少是前一尺度的 $3R$。若全部比较都失败，则从 $g\le1$ 开始，相乘给最后的 $g(3R)\le C_{t,\lambda}^{-c\lambda\log L}$。固定足够大的 $C_{t,\lambda}$ 就违反[临界下界](../infrared/scale.md) $g(3R)\gtrsim R^{-2}$。这是本证明用到临界性的地方。

以下只取这样的 $R$，把 (4) 除以 $g(3R)$，两行外部的 $g(R)$、$g(a_R)$ 均可消去。任取 $1<\sigma<s$，有
$$
 g(j)\le C_\sigma(1+j)^{-\sigma}.
$$
这是 $s$ 的定义与 $g(j)\lesssim X_j/j^3$ 的推论。若 $s=1$，(1) 由已有的 $q_+\le2$ 即得，无须选取 $\sigma$。

## 第二行的估计

假设在所选尺度有 $\sqrt{k(a_R)}\le C R^{-q}$，$q>F(\sigma)$。注意 $F(\sigma)\ge 3-\sigma\ge\sigma$，第一处差为 $(\sigma-1)(3-2\sigma)/(2-\sigma)$。可略减 $q$ 保持严格大于 $F(\sigma)$ 并使 $q<2$。置 $D=R^{1+\sigma-q}\in[1,R]$，用 $d\le D$ 和 $d>D$ 分开，消去外部 $g$ 后 (4) 第二行至多为
$$
 C\left[R^{1-\sigma}D^{2-\sigma}+R^{2-q}D^{1-\sigma}\right]
  = C' R^{3-\sigma^2-(2-\sigma)q}=o(1).                                \tag{5}
$$

## 指数下极限

若 $q_->F(s)$，取 $\sigma<s$ 充分接近 $s$ 并取 $F(\sigma)<q<q_-$。于是 $\sqrt{k(j)}\lesssim(1+j)^{-q}$ 对全部 $j$ 成立。用 (5) 后只剩 (4) 第一行。消去外部 $g$ 后，求和项受可和序列 $C(1+r)^{2-\sigma-q}$ 控制，又因 $g(2R)\to0$ 逐项趋零。支配收敛给出矛盾。

## 指数上极限

若 $q_+>(3-s)F(s)/s$，可选 $1<\sigma<s$ 和 $q_0<q_+$ 使
$$
 q_0>\frac{3-\sigma}{\sigma} F(\sigma).
$$
再取 $t,\lambda$ 满足 $(3-\sigma)/\sigma<t<t+\lambda<q_0/F(\sigma)$。在一列 $L\to\infty$ 上有 $\sqrt{k(L)}\le L^{-q_0}$，沿此列按上文选 $R$。因 $t>1$，有 $a_R\ge L$，故 $\sqrt{k(a_R)}\le R^{-q_0/(t+\lambda)}$。由 (5) 第二行消失。消去第一行外部的 $g$ 后，对 $r<4L$ 用第一种上界，其余用第二种及 $k$ 单调性，得到
$$
 C\left[R^{-\sigma} L^{3-\sigma}+ L^{-q_0} R^{3-\sigma}\right]=o(1).
$$
这里 $t\sigma>3-\sigma$，且 $q_0>(t+\lambda)F(\sigma)\ge (t+\lambda)(3-\sigma)$。再有矛盾，证毕。
