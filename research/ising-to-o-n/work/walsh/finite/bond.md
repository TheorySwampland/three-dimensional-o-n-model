# 用两层单方向有限增边替代硬钉扎

考虑三维最近邻铁磁 XY，固定 $\beta>0$，沿用[预留点释放](anchor.md)中 $d_l,s_l$ 的记号。在相距 $l$ 的两个横截面 $A,B$ 内，各选一个水平方向 $e_A,e_B$，允许相同或垂直。每一面仅给所选方向的每条最近邻边额外增添强度 $\lambda$，该面所有点仍按普通自旋积分。记由这两个操作产生的混合增压除以横截面积后的极限为 $d_l^{\lambda;e_A,e_B}$。

**定理。** 设 $n\ge32$，$l\ge2$，$\sqrt{\lambda}\ge C_0(\beta)\log(2n)$。则
$$
 \boxed{\quad
 0\le d_l-d_l^{\lambda;e_A,e_B}
 \le C_\beta\frac{\log^{7/2}(2n)}{\sqrt{\lambda}}s_l+
 \frac{C_\beta}{n^2}\,[1+\log(1+n^2s_l)] .
 \quad}                                                       \tag{1}
$$
若每一面给面内两个方向都增添强度 $\lambda$，同一结论中左右两处 $\sqrt{\lambda}$ 都可改成 $\lambda$。这里 $C_\beta$ 不依赖 $n,l,\lambda$。压强的定义和结论均没有无限增边极限。

## 增边后的释放

在固定横向偶周期 $L$ 及固定纵向延伸的有限图上，以 $W$ 表示相应面内的增边，以 $P,F$ 表示全钉扎和原图自由，$D(U,V)$ 仍按[两组端点](block.md#两组端点)定义。因 $W$ 的边在 $P$ 情形只产生常数，令 $A$ 面直接带这些增边，再在 $B$ 面全钉与自由两种状态下比较放开 $A$ 面的代价，就恰得 $D(P,P)-D(W,P)$。每次放开一个 $A$ 点时，可用[单侧比较 (3)](anchor.md#一侧局部度数有界的比较)，其常数只用 $B$ 面的普通度数及耦合。$A$ 面增边同时不改变所有 $A$ 点全钉时的总曲率 $T(A,B)$，因为它们的相对角始终为零。

放开 $B$ 面时，用
$$
 0\le D(W,P)-D(W,W)\le D(P,P)-D(P,W).
$$
事实上，固定任意一组 $B$ 面的角，用 $A$ 面 $F,W,P$ 三种状态计算这些角相对零角的代价，依次不减。第一步给 $A$ 加面内铁磁边，第二步把 $A$ 逐点接到共同的角零标签，均可用实相位 Rayleigh 单调性。对 $B$ 角积分时，$B$ 自己的增边取在同一个积分权中，比较仍成立。故只需在对面未增边时做一次单侧估计，再交换两面相加。

令 $L$ 是 $2n$ 的倍数，在 $A$ 面预留两坐标都是 $n$ 的倍数的点，共 $q=L^2/n^2$ 个。对当前仍固定的非预留点 $i$，令 $j$ 为最近一个预留点。与[粗面证明](anchor.md#粗面上的固定点)相同，删除面外所有边并释放 $i,j$ 以外的点使 $S_i^0$ 不增。此时二维面上有两个方向的耦合 $J_1=\beta+\lambda$、$J_2=\beta$，轴可交换。相同的键反射证明对各向异性仍适用，给
$$
 1-G(i,j)\le \frac1{L^2}\sum_{k\ne0}
 \frac{|1-e^{\mathrm i k\cdot(i-j)}|^2}
 {4J_1\sin^2(k_1/2)+4J_2\sin^2(k_2/2)} .
$$
先固定 $n,\lambda$，让 $L$ 足够大。右边对有限种可能的 $i-j$ 同时趋于相应积分，被积函数只在原点可能不连续且有界。用分子上界 $C\min(1,n^2|k|^2)$，将分母下界为 $c(J_1 k_1^2+J_2 k_2^2)$，扩大到半径 $5$ 的圆盘。积分至多
$$
 C\int_0^5\min(1,n^2r^2)\frac{dr}r
 \int_0^{2\pi}\frac{d\alpha}{J_1\cos^2\alpha+J_2\sin^2\alpha}
 \le \frac{C\log(2n)}{\sqrt{J_1J_2}} .
$$
因此对足够大的 $L$，$G(i,j)\ge 1/2$，并有
$$
 S_i^0\ge\frac{G(i,j)}{2(1-G(i,j))}
 \ge c\sqrt{J_1J_2}/\log(2n).
$$

现在按[随机次序](anchor.md#随机次序)放开非预留点至仅余 $q$ 个。所有逐步释放的 $\Delta_i$ 之和的期望至多 $C\log(2n)T(A,B)$，故这段总成本至多
$$
 C_\beta\frac{\log^{7/2}(2n)}{\sqrt{J_1J_2}}T(A,B)
 + C_\beta L^2 n^{-10}.
$$
其余至多 $2q$ 个点一次释放，使用[行列式比较 (3)](block.md#两组端点)多付至多 $Cq[1+\log(1+T(A,B)/q)]$。对换两面相加，先取横向极限再让纵向延伸到无穷。固定有限 $\lambda$ 后，和[分片接线](block.md#大纪录平板)一样，压强可沿一个面上的增边参数积分，用局部点积的自由穷竭夹逼得到同一极限。这样即证明 (1)。若两轴都增强则取 $J_1=J_2=\beta+\lambda$ 即得所述改进。

## 能量协方差判据

在无外场自由柱中，令
$$
 E_A=\sum_{x,x+e_A\in A} s_x\cdot s_{x+e_A},
 \qquad E_B=\sum_{y,y+e_B\in B} s_y\cdot s_{y+e_B}.
$$
设 $\langle\cdot\rangle_{u,v}$ 是仅加 $u E_A+v E_B$ 的 Gibbs 平均。分两次求导得到精确式
$$
 d_l^{\lambda;e_A,e_B}
 =\lim_{R\to\infty}\lim_{H\to\infty}
 \frac1{|B_R|}\int_0^\lambda\int_0^\lambda
 \operatorname{Cov}_{u,v}(E_A,E_B)\,du\,dv,                      \tag{2}
$$
其中 $B_R$ 是横截面，$H$ 是两侧自由延伸长度。在有限图上每一个边对的被积函数均由 Ginibre 知非负。公式没有交换无穷和与极限。

取 $\lambda_n=\log^{12}(2n)$，令 $x_n=n^2s_n$ 沿[二进严格纪录](../../large-charge/record.md)趋于无穷。在 $n,n/16$ 都用同一强度及方向，由 (1) 得
$$
 \begin{aligned}
 &n^2\big|d_{n/16}-d_n-
  (d_{n/16}^{\lambda_n;e_A,e_B}-d_n^{\lambda_n;e_A,e_B})\big|\\
 &\hspace{20mm}\le C_\beta\left[
 x_n/\log^{5/2}(2n)+1+\log(1+x_n)\right].
 \end{aligned}                                                   \tag{3}
$$
因此在 $\rho=0$ 的前提下，只要对任一种所选方向证明
$$
 n^2(d_{n/16}^{\lambda_n;e_A,e_B}-d_n^{\lambda_n;e_A,e_B})
 \le\frac{C x_n}{\log x_n\,(\log\log x_n)^{3+\epsilon}}
$$
在所有充分大的纪录值上成立，就能用所引判据排除无界刚度。甚至可在两个间距采用不同的方向组合。剩余待证的是这两份能量协方差积分的差，单凭逐边对非负还不够。

## 只在互不相交的短线段内接线

另有一种局部化。将每一面沿所选轴平行划成互不重叠的 $b\times1$ 格点段，段内接线，每段只剩一个自由公共角。相邻段间保留原图所有边且不额外增边。记此两面混合增压的面积密度为 $d_l^{\mathrm{seg},b}$，省略方向指标。对
$C_0(\beta)\log(2n)\le\sqrt b$、$b\le n$，有
$$
 0\le d_l-d_l^{\mathrm{seg},b}
 \le C_\beta\frac{\log^{7/2}(2n)}{\sqrt b}s_l+
 \frac{C_\beta}{n^2}[1+\log(1+n^2 s_l)] .                         \tag{4}
$$

确实，取原图横向边长 $L$ 为 $2bn$ 的倍数。段缩成点后，得到边长 $L/b,L$ 的矩形环面，沿段方向的键强为 $\beta$，垂直方向的键强为 $\beta b$。每隔 $n$ 个粗坐标各留一个预留点，共 $q=L^2/(bn^2)$ 个。矩形环面的两个周期均为偶数，且对固定 $b,n$ 各自趋于无穷，故前述反射和极限积分逐字适用。于是 $S_i^0\ge c_\beta\sqrt b/\log(2n)$，随机释放项用 $\sqrt b$ 替换 $\sqrt\lambda$。剩余行列式项使用 $q\le L^2/n^2$ 及 $t\mapsto t[1+\log(1+T/t)]$ 的单调性。以固定段长近似接线并取极限的论证与[分片接线](block.md#大纪录平板)相同。由此得 (4)。所以在 (3) 的判据中也可换成长度 $\lceil\log^{12}(2n)\rceil$ 的段内接线。两面的分段方向可以互相垂直。

若要求只用有限耦合实现后一判据，固定任一段内每条相邻边额外强度为 $K$。当 $K\ge C_\beta b^2$ 时，混合增压的面积密度与硬接线值相差至多 $C_\beta b/\sqrt K$。为证此，按段取一个根角和独立的差角 $\theta$，归一化后的差角密度正比于 $e^{K\cos\theta}$。把一段内自旋全改为根角改变原作用量至多 $C_\beta b\sum|\theta|$，其中仅对该段差角求和，跨段边使用两个端点的变动。因为 $\cos t\le1-2t^2/\pi^2$ 对 $|t|\le\pi$ 成立，$\sqrt K|\theta|$ 有一致高斯尾。故
$$
 \left|\log\mathbb E e^{\pm C_\beta b|\theta|}\right|
 \le C'_\beta b/\sqrt K .
$$
对独立差角取积并合并混合增压中的各项即得。取 $K=n^6b^2$ 时，(3) 右侧只须增加 $O_\beta(1/n)$。此有限段版本控制了改动的空间范围，但所给的强度界远大于整条线增边时所需的强度。

## 增边强度空间上的正测度

公式 (1) 还给出不涉及纪录的恒等式。保持每面只增强一个轴，令 $D_l(u,v)$ 为两面强度分别为 $u,v$ 时的面积混合增压。则存在有限正测度 $\nu_l$，满足
$$
 \nu_l([0,u]\times[0,v])=D_l(u,v),\qquad
 \boxed{\ \nu_l([0,\infty)^2)=d_l .\ }                           \tag{5}
$$
对此不要求两面增强方向相同。具体地，$D_l$ 在有限强度处由局部点积插值有极限，而且每个参数的变化至多使 $D_l$ 改变该变化量的两倍。由有限图的能量协方差非负，任一矩形上 $D_l$ 的混合差分非负。故由连续性得到正的 Lebesgue–Stieltjes 测度，坐标轴上无质量，矩形质量由 (2) 把积分区间换成相应矩形给出。令 $u=v=\lambda\to\infty$，先在 (1) 固定 $n$，再让 $n\to\infty$，即得总质量恒等式。这里没有把热力学极限移入能量协方差的积分内。

定量地，若 $s_l>0$，$\lambda\ge1$，记 $H=\log(2+\lambda+s_l^{-1})$。当 $\sqrt\lambda\ge C_\beta H$ 时，有
$$
 \nu_l\{\max(u,v)>\lambda\}\le
 C_\beta s_l\frac{H^{7/2}}{\sqrt\lambda}.                         \tag{6}
$$
在 (1) 中取 $n=\lceil32+\lambda^{1/4}/\sqrt{s_l}\rceil$ 即可，因 $s_l\le\beta/l$。若两面都增强两个面内方向，则 (5) 同样成立，(6) 中的 $\sqrt\lambda$ 在条件和分母中同时换成 $\lambda$，取 $n=\lceil32+\sqrt{\lambda/s_l}\rceil$。特别地，固定间距下，单轴测度的 $\max(u,v)$ 有所有 $0<p<1/2$ 阶矩，双轴情形有所有 $0<p<1$ 阶矩。若 $s_l=0$，以上界直接给出 $d_l=D_l(\lambda,\lambda)$ 沿 $n\to\infty$、$\lambda\ge C_\beta\log^2(2n)$ 的极限关系，(5) 仍成立。

第一边缘测度还有只需一条普通键的精确表达。记 $e$ 为 $A$ 内任意一条所选方向的边，$C_e=s_{e^-}\cdot s_{e^+}$。给整面 $A$ 所选方向各键增加 $u$，$B$ 面分别全钉与自由，记相应无限体积读数为 $\langle C_e\rangle_{u,P}$ 与 $\langle C_e\rangle_{u,F}$，由自由穷竭定义。则
$$
 \boxed{\quad
 \nu_l(du,[0,\infty))=
 [\langle C_e\rangle_{u,P}-\langle C_e\rangle_{u,F}]\,du,
 \qquad d_l=\int_0^\infty
 [\langle C_e\rangle_{u,P}-\langle C_e\rangle_{u,F}]\,du .
 \quad}                                                         \tag{7}
$$
确实，由释放时的次序比较，对任意固定 $u,v$，
$$
 0\le D_l(u,P)-D_l(u,v)\le D_l(P,P)-D_l(P,v)
 \le d_l-D_l(v,v).
$$
这里 $D_l(P,P)=d_l$，最后一步用面内增边的混合增压随强度不减，或直接钉住 $A$ 时由 Ginibre 知 $B$ 面的增边收益不减。因此让 $v\to\infty$ 给 $D_l(u,P)=\nu_l([0,u]\times[0,\infty))$。而 $D_l(u,P)$ 在有限体积的插值只涉及所显示的两种点积。远离侧壁的局部点积可用固定邻域内的自由值与无限图值夹逼，$B$ 面全钉时把固定角视为相邻层的非负场即可。逐点取极限后，两读数均有界，对每个有限 $u$ 区间由支配收敛得到 (7) 的第一式。再用非负性和 (5) 得第二式。特别地，沿第一轴的方向选择不依赖第二面选择，且对积分变量的尾部仍有 (6) 的上界。

特别地，将 $A$ 固定在高度零，写 $P_l$ 表示高度 $l$ 的整面固定。对 $2\le k<l$，
$$
 d_k-d_l=\int_0^\infty
 [\langle C_e\rangle_{u,P_k}-\langle C_e\rangle_{u,P_l}]\,du,
 \qquad
 \langle C_e\rangle_{u,P_k}-\langle C_e\rangle_{u,P_l}\ge0.         \tag{8}
$$
等式来自 (7) 的自由项完全消去。符号可先在公共有限柱上证明，在固定 $P_l$ 后再钉住 $P_k$，由 Ginibre 知该点积不减。近面已经固定时，远面不再影响 $A$ 侧的读数，取极限即得。故纪录判据的剩余项也只须在单侧面内增强时，估计将对面从远处移近对单条横向键的影响。被积函数逐点非负，截断在 $\lambda$ 之后的误差至多是间距 $k$ 的 (6)。
