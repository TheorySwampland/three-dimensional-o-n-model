# 由两端扭转直接得到四阶亏损

以下在零场有限铁磁 XY 图上推导，允许平行边、不同边强与任意非负涂抹。记 $X_i=\cos\theta_i$、$Y_i=\sin\theta_i$，$F=\sum f_iX_i$、$G=\sum g_i X_i$，其中 $f,g\ge0$，$c=\operatorname{Cov}(F,G)$。对任意同轴线性组合 $H$ 写 $D(H)=-\kappa_4(H)$。记

$$
 P(u)=\log\mathbb E e^{\sum_i u_i X_i},\qquad
 T(u,v)=u^\mathsf T K_{u+v}v,\qquad
 K_h(i,j)=\langle Y_iY_j\rangle_h.
$$

定义 $T_{A,B}$ 为把两组不交顶点 $A,B$ 分别固定到两同向端点后的相对转角曲率。即两组分别加场 $t\mathbf1_A,t\mathbf1_B$ 后令 $t\to\infty$ 的 $T$，也等于把各组自旋直接锁定后的角配分函数对数的负二阶导数。有限图上可先把每个受场角减掉所属端点角，外场权不动而内部耦合有平滑相位。归一化外场参考测度集中到指定方向，导数仅落在有限个光滑键上，故直接取极限合法。由 [Rayleigh 比较](../../lee/phase/rayleigh.md)，

$$
 T(u,v)\le T_{A,B}\qquad
 (\operatorname{supp}u\subset A,\ \operatorname{supp}v\subset B).
$$

## 两源四阶界

若 $\operatorname{supp}f\subset A$、$\operatorname{supp}g\subset B$，则有

$$
 \boxed{\quad D(F+G)\,T_{A,B}\ \ge\ \frac{3}{\log 2}\,c^2.\quad}
 \tag{1}
$$

由[Lee–Yang 单方向分解](../gaussian.md)，对任一非负权重的单轴涂抹 $H$ 与任意实 $t$，

$$
 \frac{t^2}2\mathbb E H^2-\frac{t^4}{24}D(H)
 \le \log\mathbb E e^{tH}
 \le \frac{t^2}2\mathbb E H^2 .
$$

只需在各对零点上使用 $x-x^2/2\le\log(1+x)\le x$，$x\ge0$。结合[两源相对转角比较](../../lee/phase/angle.md)，对任何 $t>0$ 得

$$
 t^2 c-\frac{t^4}{24}D(F+G)
 \le P(t(f+g))-P(tf)-P(tg)
 \le 2\log(2) T(tf,tg)\le 2\log(2) T_{A,B}.
 \tag{2}
$$

若 $D(F+G)>0$ 且 $c>0$，取 $t^2=12c/D(F+G)$，左侧为 $6c^2/D(F+G)$，即得 (1)。若 $D=0$，令 $t\to\infty$ 知 $c=0$，其余退化情形直接成立。把 $F,G$ 各乘 $\lambda,\lambda^{-1}$，$\lambda>0$，右端不变，故可在这族权重上取左端下确界。若 $H$ 的非负权重逐点支配 $f+g$，四点亏损逐元非负，故 $D(H)$ 亦可作 (1) 的左因子。

式 (1) 把**任意分离块的协方差**直接转成同一正涂抹的非高斯亏损。它不要求比较四端点的逐点大小，不要求先证平方泡图，也没有使用正边界一臂指数。

## 把三维环带压到一个标准柱体

令 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$R\ge1$ 整数。取 $A=Q_R$、$B$ 为 $Q_{4R}$ 外全部顶点，在包含 $Q_{4R+1}$ 的任意有限大自由盒中考虑最近邻模型。固定 $B$ 后只剩 $Q_{4R}$ 的边界纵场 $v$，各缺失邻居贡献 $\beta$。$T_{A,B}$ 与大盒大小无关。定义 $\mathcal T_R$ 为[双端柱体](slab.md)的相位曲率，唯一的改动为横向半宽取 $4R$。即

$$
 D=[-R,R]\times[-4R,4R]^2\cap\mathbb Z^3,
 \qquad u=\beta\mathbf1_{\{x_1=R\}},\quad v'=\beta\mathbf1_{\{x_1=-R\}},
 \qquad \mathcal T_R=T_D(u,v').
$$

有

$$
 T_{A,B}\le 6\mathcal T_R .
 \tag{3}
$$

先以有限场 $w=t\mathbf1_A$ 代替内端固定，把 $v=\sum_{i=1}^6 v_i$ 按六面拆开。因 [横向核随非负场逐项不增](../../lee/response.md)，

$$
 T(w,v)=\sum_i w^\mathsf T K_{w+v}v_i
 \le\sum_i w^\mathsf T K_{w+v_i}v_i .
$$

对外面 $x_1=4R$ 的项，用 Rayleigh 比较把内端场增到半盒 $\{x_1\le 2R-1\}$ 的无穷大场，因 $R\le2R-1$，确实覆盖 $A$。保留未固定的层 $2R,\ldots,4R$，两端各有每点强度 $\beta$ 的场，侧面已是自由边界。这正是平移后的 $D$。其余各面相同，令 $t\to\infty$ 即得 (3)。

因此在全空间自由态，凡 $F$ 支撑于 $Q_R$、$G$ 支撑于 $Q_{4R}$ 外的有限非负涂抹，均有

$$
 \boxed{\quad D(F+G)\,\mathcal T_R\ \ge\ \frac{c^2}{2\log 2}.\quad}
 \tag{4}
$$

先取固定 $R$ 和支撑的热力学极限即可。同样可平移中心、置换坐标。用线性插值的裸梯度估计仅给 $\mathcal T_R\le C\beta R$，因此单凭 (4) 还没有排除高斯性。

## 同样的柱体给出完整体积的一臂估计

在 $Q_{4R}$ 内记正边界磁化为 $m_i(v)$，$v$ 同上。取 $H=\sum_{i\in Q_R} X_i$，$V=\mathbb E_0 H^2$ 为该大盒**自由态**方差。对 $t>0$，由 Jensen、两源相对转角比较和 (3) 的有限内端场版本，

$$
 t\sum_{i\in Q_R}m_i(v)
 \le P(v+t\mathbf1_{Q_R})-P(v)
 \le t^2 V/2+12\log(2)\,\mathcal T_R .
$$

优化 $t$，用区域单调性 $m_i(v)\ge m^+_{5R}$ 及自由态增边比较 $V\le |Q_R|X_{2R}/2$，得到

$$
 \boxed{\quad (m^+_{5R})^2\le
  \frac{12\log(2)\,\mathcal T_R X_{2R}}{|Q_R|}.\quad}
 \tag{5}
$$

其中 $X_{2R}=\sum_{x\in Q_{2R}}\mathbb E(s_0\cdot s_x)$ 用全空间点积。此式克服[中央平面估计](slab.md)中二维求和对小尺度敏感的问题，代价是柱体横向半宽多了一倍。还可将 $12\log(2)\,\mathcal T_R$ 视为正边界相对于自由态在 $Q_R$ 的相对熵的上界。具体地，正边界内区密度除以自由态内区密度的最大值在全部对齐的构形取得，沿纵场插值逐点应用[任意相位比较](../../ising-ii/annulus/twist.md) 式 (3) 即可。该最大比值的对数等于上述两源混合压强在 $t\to\infty$ 时的极限，故相对熵也满足同一上界。

## 一个无须猜测指数的判据

取[自由磁化率阈值](../../infrared/scale.md)，或[磁化阈值](../../infrared/sharpness/extension.md)，在两者之间任一固定温度也可。若规范场沿 $a_j=1/R_j\to0$ 的子列收敛到二点不全为接触项的场，则任意两个非零、非负、紧支撑且分别置于 $(-1,1)^3$ 和 $[-4,4]^3$ 外部的光滑凸起，规范化后的协方差有正极限。因为分离二点密度非负实解析，非零时不在任何非空开集上恒零。

* 若沿此列 $\liminf\mathcal T_{R_j}<\infty$，式 (4) 给出严格的极限四阶缺口。由[四阶判据](../gaussian.md)，该向量场与其 Wightman 重构均非高斯。
* 若有非退化高斯子列，则同一子列上 $\mathcal T_{R_j}\to\infty$。若[红外振幅](infrared.md)为正，这对所有趋于无穷的半径成立。
* 若仅知 $\sup_R\mathcal T_R<\infty$，在纪录半径抽取的非退化子列即给非高斯场。排除纯接触子列仍是额外问题。若只知某些半径的刚度有界，必须另查这些半径上的非退化性。

以上陈述以有限图曲率为输入，没有预设该输入在临界模型上的大小。
