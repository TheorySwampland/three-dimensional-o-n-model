# 可达秩一时只剩磁解析弧

**研究推导，待复核。** 三维临界自由 XY。沿用[物理方向选择](../occupation/physical.md)的 $E=S(P)$、$A=S_{\rm act}(P)$、$N=\ker(x\mapsto B(x))$，以及
$$
        r=\dim S_{\rm mag},\qquad h=\dim S_{\rm bot},\qquad
                            \dim A=r+h .
$$
$h$ 按非磁三次正底态的实对称轨道计数，非磁的其它三次激发只进入 $E$。记 $F$ 为实际不动磁聚点集。

## 固定小邻域内的长度

在任意 $P\in F$ 处，由[混合响应的单射 (1)](injective.md#结论)满足[实际坐标的左逆条件](../extended/coordinate.md)。因此可取访问内的绝对连续坐标 $X=x+q\in S_{\rm mag}\oplus S_{\rm bot}$，$x$ 取自有限磁矩，$q$ 取自有限个逐步定标的混合矩商，在[完整速度方程](../extended/matrix.md)的同一内段有
$$
       X'=v+o(a),\qquad a\asymp |v|+\sigma,\qquad
                   \operatorname{dist}(v,A)=o(a).                  \tag{1}
$$
每个固定小误差可在 $P$ 的固定小邻域中采用，各个读数一致有界。若一列访问全段趋于 $P$，在离两端趋于无穷处一致有 $X\to0$，这里从 $x$ 中减去 $P$ 的值。$q$ 未被当成任意磁场律上的函数。

设 $\dim A\le1$。可预取固定小邻域，使其中任何一段充分晚的真实访问上
$$
             \boxed{\qquad \int a(t)\,dt\le C .\qquad}              \tag{2}
$$
且在删去距两端各 $H$ 的部分后，任一所余子段 $[s,t]$ 上有
$$
                 \int_s^t a\le C\big(|X(t)-X(s)|+H^{-6}\big).       \tag{3}
$$
$H$ 只须超过固定门槛，左端的原时刻加被删长度至少是 $H$。确实 $\dim A=0$ 时由 (1) 得 $a\le C\sigma$。一维时取 $A$ 的单位方向 $e$，令 $p=H+$ 至所余两端的较小距离，$\sigma\le C p^{-8}$。把 (1) 的误差门槛取到充分小，满足[固定直线两端估计 (1)](../occupation/sign.md#两端估计)。该页 (2) 使投影在两端绝对速度积分至多 $O(H^{-6})$ 以外保持同号。再用 $|v|\le|\langle v,e\rangle|+\epsilon a$，积分后用 (1)，取 $\epsilon$ 小吸收即得 (3)。在 (3) 中把 $H$ 固定，用有界的 $X$，两端按 $a$ 的粗界处理，得 (2)。若段长小于 $2H$ 也只需粗界。

于是任意有界长度极限曲线上的角势在这些邻域内按[有限长度单调性](../equator/ascent.md)不减。特别，[连续选点与同水平有序反复下降](../secant/crossing.md#三类实际访问)的每一点都必有 $\dim A\ge2$。在此处不需到相同物理谱窗去选片。

## 非磁坐标的两个零端

若 $r=0,h=1$，取 $P$ 所在的一个[完整物理谱窗](../extended/endpoint.md) $F_\delta$。在上述邻域中，任何一列晚期实际段的两端若都趋于 $F_\delta$ 内的零磁秩场，则这两个极限相同，整段样本直径趋于零。确实此时 $X=q$。先取格长段长趋于无穷的情形，把两端缓慢移入 $H\to\infty$，可取在表的时刻。移去部分的场直径各自趋零。由[商坐标的零端](../extended/modulo.md#结论)，两处 $q$ 均趋零，(3) 使中段 $\int a\to0$。用[磁矩速度](../copy/speed.md#实际磁坐标)及磁矩分离即可。时长有界时由端场不动直接得到。**其它物理荷可有低于三的底能和恰在三的激发，且未使用四点有限部分非零。**

在任意秩，若两端为同一完整谱窗中同磁秩的两个不同不动场，取[端点量相对长度趋零的对角段](../occupation/physical.md#共同端点的必要条件)。还可预先要求 $q$ 的两端值均为 $o(L)$，$L=\int|v|$。于是 (1) 及该页的整张矩阵约束给
$$
      \operatorname{dist}\left(L^{-1}\int v,\
                                    S_{\rm mag}\cap N\right)=o(1).
                                                                    \tag{4}
$$
确实各自到 $S_{\rm mag}$ 和 $N$ 的距离趋零，左边的有向平均有界。若交为零就必须有相对抵消，不能以有向速度代替绝对长度。

## 一个只看不动场的判据

在 $F$ 中定义 $\mathcal D_{\rm act}$，先保留下列两项的并。

* $r=1,h=0$，且[解析漂移 (1)](../analytic/selection.md#结论)的芽恒为零，$A\subset N$。
* $r+h\ge2$，若 $h=0,r=2$ 还要求[磁三次式](../mobility/cube.md#结论)为一次式的立方，允许零式。

再对两项都施加以下代数限制。

* 若 $\dim E=2$，则 $A\cap N\ne0$。
* 若 $\dim E=3$ 且复方程 $B(z)z=0$ 只有零解，则 $A$ 中有[实拐点方向](../occupation/cone.md#三维的切平面)。

则
$$
     \boxed{\quad
        {\rm W}\quad\Longleftrightarrow\quad
          \mathcal D_{\rm act}\text{ 至多可数}
             \quad\Longleftrightarrow\quad
          \mathcal D_{\rm act}\text{ 不含 Cantor 子集}.
        \quad}                                                       \tag{5}
$$
若 W 失败，按[原来的三类通过](../secant/crossing.md#三类实际访问)，下列之一发生。

1. 一份同势值的非退化紧连通集包含于 $\mathcal D_{\rm act}$。在第一项情形的任一点还有[实际解析不动弧](../analytic/selection.md)，至少以该点为一侧端点。
2. $\mathcal D_{\rm act}$ 的第二项中存在势为正长区间上同胚的闭子弧。
3. 某个开区间内稠密 $G_\delta$ 的每个水平上，$\mathcal D_{\rm act}$ 的第二项中有一份保留同段次序的 Cantor 集。

证明按[固定秩片](../extended/coordinate.md#固定秩片)在每份相应紧集中取非空相对开片，使其具有共同的完整谱窗和磁三次秩。由[同段到达的局部选取](../mobility/cube.md#选出同一谱窗)，该片的每点能在任意小邻域内同段到达片中另一点。$\dim A=0$ 已由 (1) 排除，$r=0,h=1$ 由本页两个零端排除。$r=1,h=0$ 用解析选择和[可达一维的矩阵约束](../occupation/physical.md#共同端点的必要条件)，余下代数限制亦由该页及[磁二维判据](../mobility/cube.md#两端均在固定谱窗)得到。后两类中用 (2) 排除全部可达秩一。第一类在开片内用[闭球含心分支](../isolation/continuum.md#无须预设弧)，另两类取闭子弧或二进柱，即得三项。每项给出 Cantor 集，反向用 W 时 $F$ 只有一点。

(5) 尚未排除磁解析弧，也未排除至少二维的可达层在一次访问中走过相对净位移任意大的长度。
