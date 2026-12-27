# 不加非磁谱条件的方向选择

**研究推导，待复核。** 三维临界自由 XY。取[完整物理谱窗](../extended/endpoint.md) $F_\delta$，$P\in F_\delta$。在 $P$ 取
$$
  E=S(P),\qquad A=S_{\rm act}(P),\qquad
  B=4\pi\mathcal C_P,\qquad
  N=\{x\in E:B(x)=0\}.
$$
$E$ 是内部及立方不变的[实物理三次层](../extended/alphabet.md)，$A$ 由磁部分及非磁的三次正底态的实对称部分张成。$B(x)$ 是 $E$ 上的**整张**三点矩阵。底能小于三的物理荷若有三次激发，激发仍参与 $B(x)$ 的检验。球面和正交投影均按完整二点内积定义。

## 共同端点的必要条件

设每个 $P$ 的邻域内都有一列趋于晚期的实际格长段，两端趋于该邻域内两个不同的 $F_\delta$ 场，整段留在该邻域。则 $A\ne0$。可在趋于 $P$ 的一列段上取[完整速度方程 (1)](../extended/matrix.md#结论)的 $v,D_*$，令 $L=\int |v|\,dt$，$e=v/|v|$。零点取任意单位方向。则
$$
 \begin{gathered}
     L>0,\qquad \int a=O(L),\qquad \int a^2=o(L),\qquad
                     \left\|B\left(\int v\,dt\right)\right\|=o(L),\\
   \boxed{\quad
      \frac1L\int [\operatorname{dist}(e,A)+|B(e,e,e)|]\,|v|\,dt
                                 \longrightarrow0 .
      \quad}                                                        \tag{1}
 \end{gathered}
$$
若 $\dim A=1$，则 $A\subset N$，且 $\left|\int v\right|\sim L$。若 $\dim E\le2$，则 $A\cap N\ne0$，方向的极限分布全支在 $A\cap N$ 上。若 $\dim E=3$ 且复方程 $B(x)x=0$ 只有零解，则 $A$ 中须有[实拐点方向](cone.md#三维的切平面)，且极限分布全支在这类方向上。

先固定小邻域内的两个端场。取 $\nu<\delta/4$，用[两端同时移入](../extended/endpoint.md#同时移入两个端点)在距离两端至少 $H\to\infty$ 处截段。两端磁场极限不变，$a,v,D_*$ 在两端均趋零。可令 $H$ 不超过左端时刻。令 $p=H+\min(t,T-t)$，其中截后自左端算时间，余量 $\sigma\le C p^{-8}$。由[真实磁矩速度](../copy/speed.md#实际磁坐标)，取区分两个端场的一个固定磁矩，即得 $\liminf L>0$。此处下界及所用磁矩可依赖这两个场。若 $A=0$，在足够小邻域有 $a\le C\sigma$，立即矛盾。

在邻域递减时把每份实际段取得充分晚，使 $R(0)+R(T)=o(L)$，其中
$$
                  R=(\|D_*\|^4+|v|^2+p^{-4})^{1/4}.
$$
可同时使 $\sup R\to0$，且保持
$$
 \begin{aligned}
    |v'+D_*v|&\le C(|v|^2+p^{-8}),\\
    \|D_*'+B(v)\|+\operatorname{dist}(v,A)
                              &\le o(1)|v|+C p^{-8}.
 \end{aligned}                                                       \tag{2}
$$
误差门槛按邻域逐次缩小，依据是[固定邻域内的选择](../extended/matrix.md#取对称部分与插值)和[同时保留的上盖](../extended/endpoint.md#固定邻域中保留的上盖)。$a$ 的积分界由 $a\asymp |v|+\sigma$ 给出，整张矩阵的有向约束由 (2) 积分。再用[任意重数的方向定理](cone.md#任意重数)得 (1) 及二维、三维的加强。若 $A$ 一维，则用[固定直线估计 (3)](sign.md#两端估计)，归一净位移的每个极限均为 $A$ 中的单位向量，由此 $A\subset N$。只知道方向在积分意义下聚于一条直线时不能直接用 (3)，此处用的是 (2) 中逐时刻的上盖。

## 不唯一时可取共同的窗

若 W 失败，在[三类访问](../secant/crossing.md#三类实际访问)之一的同势值非退化紧连通集、势值严格变化的闭子弧或各指定水平的有序 Cantor 集中均可取相对开片，使每一点都符合上述假设。确实 $F_{1/j}$ 对 $j>4$ 闭且覆盖 $F$，由 Baire 定理和[同段到达的局部选择](../mobility/cube.md#选出同一谱窗)即可。完整窗已给相同宽度的磁窗。

特别，对[二维磁张量判据](../mobility/cube.md#结论)的例外还可同时施加以上全部代数限制。若只有一条磁三次线和一条非磁三次底线而无其它对称三次态，在正交坐标 $x,y$ 中三次式为 $c x^3+3bxy^2+d y^3$，因两个磁端不能配一条非磁线。必须有 $b=0$ 且 $cd=0$。这是二元三次式为立方的直接推论，未假设该非磁轨道只有一个特征标。
