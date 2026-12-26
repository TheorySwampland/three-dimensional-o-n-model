# 真实近光图在磁空间上的约化

**研究推导，待复核。** 三维自由 XY，$\beta_\chi$，任一[方差单位的磁聚点](../normalization.md)。依赖[凸片的双向实现](../pulserow/convex.md#两种收敛和开凸片上的期望)、[紧集的磁对偶及开集发展](../pulserow/join.md#外端的压缩对偶)。不需要 W，也不使用条件信息趋零。以下 $\mathcal N$ 是该文由紧内双锥的外楔交生成的网，$\mathcal N_0$ 是其时间零网。所识别的是这一份网，尚未假设每只双锥上的原磁代数等于外楔交。

## 结论

用 $u=x+t,\ v=x-t$。设 $h$ 是实轴上的实一致连续函数。特别允许两端斜率不同的有限折线。记
$$
 W_h=\left\{u>0,\quad
             v>\sup_z\left(h(z)-\frac{(y-z)^2}{u}\right)\right\},
 \qquad
 D_h=\overline{\mathcal N(W_h)_{\rm sa}\Omega}^{\,\mathbb R}.
$$
一致连续给出至多一次增长，所以上确界在每个固定点取得，在紧集上一致只需有界的 $z$ 段。$W_h$ 和它的开类空补都包含小双锥。例如在 $u>0$ 固定紧段及 $y$ 有界时取 $v$ 足够大，反侧在 $u<0$ 取 $v$ 足够小。两侧类空分离由[抛物线上下界](plateau.md#由欧氏圆盘得到的支撑)在同一个 $z$ 处比较，再将两份平方距离之和极小化即可。故真空对该代数循环分离。

在[两层超积和外框穷竭](envelope.md#两份实空间)的任一试验 $\gamma$ 上，用 $J=J_\gamma$，$E=E_{\gamma,h}$。允许在每份格距极限中先把嵌入和切分作同一固定平面旋转。则
$$
       \boxed{\qquad JD_h\subset E,\qquad J^*E\subset D_h.\qquad}      \tag{1}
$$
特别两槽图正交投影约化磁空间，在磁空间上恰为 $D_h$ 的图投影。记 $\Delta_h$ 为 $\mathcal N(W_h)$ 的模算子，则对每一 $s>0$ 及实 $t$ 都有
$$
 \boxed{\quad R_E(s)J=J(s+\Delta_h)^{-1},\qquad
       \exp(it k_E)J=J\Delta_h^{-it/(2\pi)}.\quad}                  \tag{2}
$$
第二式使用[预解式的谱演算](../equality/compression.md#压缩的模读数与虚幂)，在非标准的其它直和分支怎样取端点值不影响此式。因而磁输入上可以取整个模群以及任意有限个剖面模群的乘积。对有界 $h$，[两份包络](envelope.md#两份实空间)都等于 $D_h$。

## 固定格距列的有界片

先只取一次格距超积，磁嵌入记为 $j$。取时间零面中的非空有界开集 $C$，$\overline C$ 和 $\mathbb R^2\setminus\overline C$ 都连通，$P$ 是含 $\overline C$ 的任一连通有界开增厚。记 $E[C]$ 为原格切分的自伴真空实空间超积，边缘的格点可按任一约定选取，只须每只严格内部小盘最终都在切分内，每只严格外部小盘最终都在补侧。写 $D(O)=\overline{\mathcal N(O)_{\rm sa}\Omega}^{\,\mathbb R}$，则
$$
           jD(\operatorname{dev} C)\subset E[C],\qquad
           j^*E[C]\subset D(\operatorname{dev} P).                    \tag{3}
$$

确实 $\mathcal N(\operatorname{dev} C)=\mathcal N_0(C)$，见[开集的发展 (7)](../pulserow/join.md#时空中的同一代数)。每只紧内闭盘的磁楔交的酉和伴随有[同时的原格强实现](../pulserow/convex.md#两种收敛和开凸片上的期望)。在磁空间上强实现即足以相乘。有限线性组合取自伴部，再在真空上闭包，给出第一式。

对 $\mathbb R^2\setminus\overline C$ 的全部紧内盘作同样论证，在补侧强实现。故 $j^*E[C]$ 辛正交于 $\mathcal N_0(\mathbb R^2\setminus\overline C)$ 的真空实空间。该代数有循环分离真空，因为两侧都有开盘。由标准模理论，辛补为对易子代数的真空实空间。由[外端对偶 (5)](../pulserow/join.md#外端的压缩对偶)，此对易子包含于 $\mathcal N_0(P)$，即得第二式。特别，这个推导也适用于范数有界的真空向量由算子范数无界的序列产生的情形。

## 撤去推进后的整片上盖

以 $N\to\infty$ 为第二层参数，固定外框 $L>0$。写
$$
 C_N(h,L)=\{h(Ny)/N^2<x<L,\ |y|<L\},\qquad
 O_N(h,L)=G_N^{-1}(\operatorname{dev} C_N(h,L)),
$$
这里 $G_N$ 对区域的作用为 $(u,v,y)\mapsto(u,v/N^2,y/N)$。因 $h$ 至多一次增长，对每个固定 $L$ 及充分大 $N$，$C_N$ 的闭包连通，闭包的补也连通。以下证明，对任一 $\epsilon>0$ 有 $a_N>0$ 趋于零，使
$$
                 O_N(h,L)+a_N e_u\subset W_{h-\epsilon}
                                   \qquad(N\text{ 充分大}).          \tag{4}
$$
$e_u$ 仅改变 $u$。这是一项关于**全片**的包含，要求连贴近 $u=0$ 和横向跑到 $NL$ 的点也适用。

先设 $h$ 有 Lipschitz 常数 $B$。对任一点 $(u,v,y)\in O_N(h,L)$，到本横坐标对应的图边及外框右边比较距离，有
$$
           |y|<NL,\quad h(y)/N^2<\min(u,v/N^2),\quad
                         \max(u,v/N^2)<L .
$$
对任意 $z$，空间点 $(h(z)/N^2,z/N)$ 在切分外，因此
$$
             (u-h(z)/N^2)(v-h(z))+(y-z)^2>0 .                        \tag{5}
$$
取 $a_N=C_{h,L}/N$ 使 $u'=u+a_N>0$，并令 $N$ 充分大使 $u'<L+1$。若某 $z$ 使 $d=h(z)-v>0$ 且 $(y-z)^2\le u'd$，则
$$
             d\le B|z-y|,\qquad |z-y|\le B u',\qquad d\le B^2u' .
$$
所以 $|h(z)|/N^2\le C'_{h,L}/N$。将 (5) 用在此 $z$，得
$$
          d-\frac{(y-z)^2}{u'}
                <\frac{d}{u'}\left(a_N+\frac{h(z)}{N^2}\right)
                \le \frac{C''_{h,L}}{N}.
$$
其余 $z$ 的左边非正。对 $z$ 取上确界即得 (4)。一般 $h$ 取全线一致逼近的 Lipschitz 下界 $h_-$，$0\le h-h_-\le\epsilon/2$，用等间距折线插值再下移即可。将片放大到 $C_N(h_-,L)$ 后取上式的误差小于 $\epsilon/2$，证明完毕。

反向为紧内包含。$W_h$ 的任一紧集对充分大固定 $L$ 和此后充分大 $N$ 都在 $O_N(h,L)$ 中。事实上 $u$ 有正下界，原坐标中 $x$ 大于 $|z|\le NL$ 上的全部 $h(z)/N^2$。式 (5) 的左侧在有界 $z$ 段由 $W_h$ 的严格余量给出正下界。在其它 $|z|\le NL$ 上由二次项 $(y-z)^2$ 压过至多一次增长的项和 $O((1+|z|)^2/N^2)$。另三面先取足够大的 $L$ 即可。此处只须在横边之间比较图边，外框以外用横边的距离即可。

## 两次取极限

[格距换元](envelope.md#格距变化的酉)及 Lorentz 协变给 $G_N$ 在磁 Hilbert 空间间的酉。它把全部楔送到对应的楔，故也逐个搬动双锥的楔交和 $\mathcal N$。因此 (3) 中的 $C=C_N(h,L)$ 和 $P=C_N(h-\epsilon,L+1)$ 可分别按 $O_N(h,L)$ 和 $O_N(h-\epsilon,L+1)$ 在同一份源场上读取。

任意有限个 $W_h$ 的紧内闭双锥最终包含在同一 $O_N(h,L)$ 内。对它们的楔交生成的自伴真空向量应用 (3) 第一式，再取第二次超积及真空实闭包，得到 (1) 第一式。

反向先固定 $L,\epsilon$。对 $E$ 在此固定外框上的任意向量，在每份格距极限内压回再撤去 $G_N$，得到一列有界向量 $\xi_N$。由 (3) 第二式和 (4)，沿 $u$ 平移 $a_N$ 后，$\xi_N$ 属于 $D_{h-2\epsilon}$。该平移强趋于恒等，故平移前后有同一弱超极限，即此向量的 $J^*$ 像。闭实空间弱闭，故像仍在 $D_{h-2\epsilon}$。这对任意 $L$ 成立，取并闭包也成立。最后
$$
                D_{h-2\epsilon}=T(-2\epsilon)D_h,
$$
$T$ 为 $v$ 平移，令 $\epsilon\downarrow0$ 即得 (1) 第二式。式 (1) 将 $E$ 分解为 $JD_h$ 和落在复正交补的闭实直和，故两槽图也作相同的正交分解，得到 (2)。
