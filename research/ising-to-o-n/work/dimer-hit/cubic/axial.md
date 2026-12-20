# 小总场中的纵向正关联

## 结论

取任意有限图，单位球面自旋 $s_i\in S^{N-1}$，$N\ge5$。无场权为 $\exp(\sum_{i<j}J_{ij}s_i\cdot s_j)$，其中 $J_{ij}\ge0$。用 $X,Y$ 表示两个正交坐标。沿第一轴加任意实场 $h$，包括不同点的场强变号，记
$$
 \begin{aligned}
 Z(h)&=\mathbb E_0\exp\left(\sum_k h_k X_k\right),&
 R&=\|h\|_1/\sqrt N,\\
 H_{ij}(h)&=\operatorname{Cov}_h(X_i,X_j),&
 K_{ij}(h)&=\mathbb E_h[Y_iY_j],&
 G_{ij}&=K_{ij}(0)=g_{ij}/N .
 \end{aligned}
$$
这里 $g$ 为无场点积二点。存在绝对常数 $c,C>0$，使得
$$
 \boxed{\quad
 |\partial_{h_k}H_{ij}(h)|\le \frac{C e^{C R^2}}{\sqrt N}G_{ij},
 \qquad |H_{ij}(h)-G_{ij}|\le C R^2 e^{C R^2} G_{ij}.
 \quad}                                                               \tag{1}
$$
因此 $\|h\|_1\le c\sqrt N$ 时 $H_{ij}\ge G_{ij}/2$。常数与图、边权、外场点数及相距多远无关。特别地，对零场图上的共同端点 $b$，若 $\sum_j J_{bj}\le c\sqrt N$，则
$$
 \operatorname{Cov}(s_b\cdot s_i,s_b\cdot s_j)
       \ge \frac1{2N}\,g_{ij}^{\setminus b}.                          \tag{2}
$$
这是钉住 $b$ 后用 (1)。上标表示删点自由图。本文用任意 $C$ 表示可能逐行增大的绝对常数。

## 横向链与单点旋转

对任意有限零场图，$S=\sum_i h_i s_i$ 旋转不变且长度不超过 $L=\sum_i|h_i|$。球面第一坐标先验记作 $\nu_N$，其偶矩给
$$
 1\le Z(h)\le e^{L^2/(2N)},\qquad
 \int e^{t x}\,d\nu_N(x)\le e^{t^2/(2N)} .
$$
若钉住某点 $s_k=f$，$f$ 的第一坐标为 $x$，则分解成沿 $f$ 及正交补两部分，后者仍有 $N-1$ 维共同旋转对称。因此
$$
 e^{-L|x|}\le\mathbb E_0[e^{S^X}\mid s_k=f]
               \le e^{L|x|+L^2/(2(N-1))}.                            \tag{3}
$$
这两个比较可直接用于所有把边权换为 $p_i p_j J_{ij}$、场换为 $p_i h_i$ 的残余图，$0\le p_i\le1$。

下文用[球面配对的逐步积分](../../continuity/return.md#带标号的球面积分)。在 $Y_i Y_j$ 的未归一化读数中，追踪两个 $Y$ 标号之间的链。场方向与 $Y$ 正交，故标号只能沿普通边移动或与另一个标号配对。取任意给定的路径和衰减参数，剩下的是上段形式的图的配分函数，路径系数非负且不含 $h$。在有限图上也可以先将所有指数展开，按同色偶矩配对，再取出标号所在的链，所得就是同一公式。各项对绝对值求和时可用将 $h$ 换成 $|h|$ 后的指数级数控制。应用无场配分比较即得
$$
             G_{ij}\le Z(h)K_{ij}(h)\le e^{R^2/2}G_{ij}.               \tag{4}
$$

还需要一个带测试的版本。对连续 $F\ge0$，
$$
 \mathbb E_h[Y_iY_j F(X_k)]
 \le G_{ij}\sup_{0\le p_i\le1}
         \mathbb E_{0,p}\left[e^{\sum_l p_l h_l X_l} F(p_kX_k)\right].
                                                                         \tag{5}
$$
右边的 $\mathbb E_{0,p}$ 是边权 $p_i p_jJ_{ij}$ 的零场均值。确实，先取 $F$ 为多项式，追踪 $Y$ 时与 $X$ 因子不能配对，$X$ 读数只随同点的衰减参数一起缩放。除以原来的 $Z(h)\ge1$ 即给 (5)，再用多项式一致逼近。特别取 $F(x)=|x|$，Cauchy–Schwarz 给上界 $G_{ij}e^{R^2}/\sqrt N$。

现令 $M_i(x)=\mathbb E_h[X_i\mid X_k=x]$。有
$$
 |M_i(x)-M_i(0)|\le
          \frac\pi2 g_{ik}\,|x|\exp\left(2L|x|+\frac{L^2}{2(N-1)}\right).
                                                                         \tag{6}
$$
若 $i=k$ 直接成立。否则取 $s_k=f=x e_X+\sqrt{1-x^2}e_Y$，令 $m_i$ 为此时的向量均值，则 $M_i(x)=m_i\cdot e_X$。将 $f$ 以单位角速度在该平面转动，得到
$$
 \left|\frac{dm_i}{d\theta}\right|\le
          \frac{m_i\cdot e_Y}{\sin\theta},\qquad x=\cos\theta.
$$
同[两端旋转](angle.md#两个方向的均值)的证明，此处第一轴的场可变号。具体地，用任一垂直坐标 $Z$ 的横向核 $T$，Ward 等式给
$m_i\cdot e_Y=\sin\theta\sum_j J_{kj} T_{ij}$，导数模由[算子范数支配](../../ising-ii/lorentz.md#共同余维二时的全矩阵上界)至多为右边的和。

对分子 $m_i\cdot e_Y$ 的未归一化积分，从 $Y_i$ 沿标号链走到钉住点 $k$，在那里停止，得到因子 $\sin\theta$。其余仍是钉 $f$ 的衰减图，不对 $k$ 作衰减。在零场下同一读数为 $g_{ik}\sin\theta$。故由 (3)，
$$
 0\le\frac{m_i\cdot e_Y}{\sin\theta}
        \le g_{ik}e^{2L|x|+L^2/(2(N-1))}.
$$
从 $x=0$ 积分并用 $|\arcsin x|\le\pi |x|/2$，证得 (6)。

## 实导数的估计

在原场下，$X_k$ 的任意固定 $p\ge1$ 阶范数至多 $C_p e^{C_p R^2}/\sqrt N$，由零场球面矩和 Cauchy–Schwarz 直接得到。由 (3)、(6) 还有
$$
 \|M_i(X_k)-\mathbb E_h X_i\|_p
 \le C_p e^{C_p R^2}\,g_{ik}/\sqrt N .                               \tag{7}
$$
例如先用两倍到 $M_i(0)$ 的距离，再用 $X_k$ 的密度相对 $\nu_N$ 至多 $e^{L|x|+L^2/(2(N-1))}$。剩下的 $|x|^p e^{(2p+1)L|x|}$ 由球面 $2p$ 阶矩和指数矩控制。

给定 $X_k=x$ 后，条件纵向协方差 $H_{ij}(x)$ 满足
$$
 |H_{ij}(x)|\le K_{ij}(x)=\mathbb E_h[Y_iY_j\mid X_k=x] .
$$
这是[带单点对数凹权的支配](../../ising-ii/lorentz.md#任意分量数的协方差支配)，在 $k$ 处乘 $\exp[-n(X_k-x)^2]$ 后令 $n\to\infty$。内点的条件期望连续即足够。注意此处只条件化 **一个坐标**，不同于 (6) 中为读取条件均值而固定整个 $s_k$。

以 $\bar X_l=\mathbb E_h X_l$ 记均值，有
$$
 \partial_{h_k}H_{ij}
 =\mathbb E_h\left[(X_k-\bar X_k)\left\{
 H_{ij}(X_k)+(M_i(X_k)-\bar X_i)(M_j(X_k)-\bar X_j)
 \right\}\right].
$$
第一项由 (4)、(5) 至多 $C e^{C R^2}G_{ij}/\sqrt N$。第二项由三次 Hölder 不等式和 (7) 至多
$C e^{C R^2}g_{ik}g_{jk}/N^{3/2}$。用[零场传递](../pin.md)的 $g_{ik}g_{jk}\le g_{ij}$ 即得 (1) 的第一式。只用这条导数估计沿射线积分就已得到 $c\sqrt N$ 的正性区。

## 逐坐标复化与二次误差

为改进原点附近的误差，记整函数
$$
 Q(z)=Z(z)\partial_i\partial_j Z(z)-\partial_i Z(z)\partial_j Z(z).
$$
不需要 $Z$ 在复域无零点。对实 $h$ 和任意一个纯虚方向，有
$$
               |Q(h+\mathrm i t\mathbf e_k)|\le C e^{C R^2}G_{ij}
                         \qquad(t\in\mathbb R).                      \tag{8}
$$
令 $x,x'$ 为实场下 $X_k$ 的两次独立抽样。展开 $Q/Z(h)^2$ 后对 $x,x'$ 条件化，得到
$$
 \mathbb E\left[e^{\mathrm i t(x+x')}\left(
 H_{ij}(x)+\tfrac12[M_i(x)-M_i(x')][M_j(x)-M_j(x')]\right)\right].
$$
取绝对值，用条件支配、(4)、(7) 与零场传递，得到 (8)。

对两点 $k,l$，实 $u,v$，记 $B=|u|+|v|$。在竖带 $0\le\Re z\le1$ 考虑
$$
 Q\left(h+2\mathrm i zu\mathbf e_k+2\mathrm i(1-z)v\mathbf e_l\right)
       \exp\left( C_0 B^2 (z-1/2)^2/N\right) .
$$
两条边界上都只有一个纯虚坐标，实部场的总强度至多 $L+2B|\Im z|$。由 (8)，取 $C_0$ 为足够大的绝对常数，两侧模至多 $C e^{C(R^2+B^2/N)}G_{ij}$。带内有界，因为 $Q$ 在实部场方向仅有指数增长，$B>0$ 时新因子给高斯衰减，$B=0$ 显然。用三线定理在中线得到
$$
   |Q(h+\mathrm i u\mathbf e_k+\mathrm i v\mathbf e_l)|
         \le C e^{C(R^2+B^2/N)}G_{ij}.
$$
因此在任意两个坐标的半径 $\sqrt N$ 复圆盘上有同阶上界。Cauchy 估计给
$|\partial_k\partial_l Q(h)|\le C e^{C R^2}G_{ij}/N$，重合时用一元式。$Q$ 在零点偶，$Q(0)=G_{ij}$，沿射线积分两次，再用 $1\le Z(h)^2\le e^{R^2}$，得到 (1) 第二式。

相同论证可在任意固定多个坐标上重复。将纯虚方向分为两组，逐步用三线定理，常数可以依赖所选坐标个数。由此对固定阶 $m$ 有
$$
 |\partial_{k_1}\cdots\partial_{k_m}H_{ij}(h)|
        \le C_m e^{C_m R^2}\,G_{ij}\,N^{-m/2}.                         \tag{9}
$$
实际只需对 $Q$ 用 Cauchy，不对 $Z^{-1}$ 用复分析。实轴上的分母至少为一，而各阶 $Z$ 导数通过球面矩与 Hölder 具有相应的 $N^{-m/2}$ 界。所有标签均允许重复。

## 非负场的显式范围

若 $h_k\ge0$、$L=\sum h_k<N$，则还有一个不含未定常数的版本，
$$
 \boxed{\qquad
 H_{ij}(h)\ge K_{ij}(h)
      \left[1-\frac{(e^L-1)e^{L^2/N}}{N-L}\right].
 \qquad}                                                              \tag{10}
$$
例如 $N\ge5$ 时只要 $L\le5/4$ 就严格得到正的括号。由 (4) 和 $Z(h)\le e^{L^2/(2N)}$，这时右边至少是 $G_{ij}$ 的一个正常数倍。该估计对小的固定分量数给出显式范围，随 $N$ 大时 (1) 的 $\sqrt N$ 尺度更好。

只需考虑 $G_{ij}>0$。记 $r=H_{ij}/K_{ij}$、$m_k=\langle X_k\rangle_h$，
$$
       a_k=\frac{\langle Y_iY_j X_k\rangle_h}{K_{ij}},\qquad
       p_k=\frac{H_{ik}H_{jk}}{K_{ij}} .
$$
由[协方差支配](../../ising-ii/lorentz.md#任意分量数的协方差支配)，$|r|\le1$。$a_k\ge0$ 可直接展开全部非负场和边作用，逐点只保留偶矩。由 (4) 和零场传递，
$$
 p_k\le\frac{K_{ik}K_{jk}}{K_{ij}}\le\frac{e^{L^2/N}}N .
$$
又 $m_k\le L/N$。事实上给定无场自旋整体旋转的轨道，沿第一轴只倾斜总向量 $S$。条件均值至多为单点场强 $|S|$ 的纵向均值，后者至多 $|S|/N$，由球面指数的幂级数或[指数倾斜比较](angle.md#球谐估计)可知。

额外乘上单点因子 $1-X_k$，记新律读数为 $K',H'$。该权非负对数凹，故 $K'_{ij}-H'_{ij}\ge0$。直接代入新律的均值和二阶矩，得到
$$
 \frac{(1-m_k)(K'_{ij}-H'_{ij})}{K_{ij}}
            =(1-r)(1-a_k)+\partial_{h_k}r+\frac{p_k}{1-m_k}.
$$
因而
$$
        \partial_{h_k}(1-r)\le 1-r+\frac{e^{L^2/N}}{N-L}.
$$
从零场沿非负射线积分，以总强度作参数，从 $1-r=0$ 出发用积分因子即得 (10)。此证明没有预先假定任何两个纵向协方差的符号。

保留积分还能把上述统一显式范围扩大到 $L\le3/2$。此时
$$
 1-r\le e^L\int_0^L\frac{e^{-s+s^2/N}}{N-s}\,ds<0.94 .
$$
为验证数值，只须取 $N=5,L=3/2$。函数 $e^{s^2/5}/(5-s)$ 在该区间凸，用 $0,3/4,3/2$ 三处的值作分段弦比较，上界为 $0.2+0.09s+0.16(s-3/4)_+$。积分后即
$$
 0.2(e^{3/2}-1)+0.09(e^{3/2}-5/2)+0.16(e^{3/4}-7/4)<0.94 .
$$

对于实变号场，可取显式范围 $L\le4/3$。沿射线对第 $k$ 步使用 $1-\operatorname{sign}(h_k)X_k$。把 $m_k,a_k$ 相应乘以 $\operatorname{sign}(h_k)$ 即得同一公式。此时 $|m_k|\le L/N$，还可由横向链得到 $|a_k|\le L/N$。具体地，$a_k$ 为横向链的未归一化二点分子的对数场导数。记衰减参数为 $q$，沿链消去两标号后，它是各残余图 $q_k\langle X_k\rangle_{q,h}$ 的正权平均，仍可使用单点旋转的估计。于是
$$
 1-r\le e^{L+L^2/(2N)}
         \int_0^L \frac{e^{-s+s^2/(2N)}}{N-s}\,ds .
$$
用上一段分段弦上界，并丢去积分内相较非负场多出的 $e^{-s^2/(2N)}$，在 $N=5,L=4/3$ 处也小于 $0.88$。特别地，两个观测点所受同轴场的符号无需一致。
