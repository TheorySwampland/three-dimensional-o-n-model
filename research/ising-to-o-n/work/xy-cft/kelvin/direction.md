# 邻边同号插入的方向差与删点的贴边项

**研究推导，待复核。** 在三维最近邻铁磁 XY 自由态取 $\beta=\beta_\chi$，记 $z_j=e^{\mathrm i\theta_j}$，
$$
  G(x)=\langle z_0\bar z_x\rangle,\qquad
  H_e(x)=\langle z_0^2\bar z_e\bar z_x\rangle,\qquad
  D(x)=\sum_{|h|_1=1}|G(x-h)-G(x)|.
$$
本页先比较最近邻方向 $e$，再用于带号源的边界层。不需要小格距的 Wick 假设。

## 镜面内的定向

令 $\vartheta$ 是过原点的坐标反射或面对角反射，$e,x$ 在同一开侧，$e'=\vartheta e$。这里 $e$ 可为任意非零格点，$x=e$ 也允许。有
$$
 \boxed{\qquad
    0\le H_{e'}(x)-H_e(x)\le G(x-e)-G(x-e') .
 \qquad}                                                           \tag{1}
$$
若 $x$ 在镜面上，两侧均为零。取关于此面对称的有限自由盒，从含 $e$ 的一侧读镜像角 $(a_y+b_y,a_y-b_y)$，面上只取 $a_y$，置 $b_y=0$。各自由角取独立 Haar 先验。两边之差涉及的两项分别为
$$
 \begin{aligned}
 H_{e'}(x)-H_e(x)
     &=2\langle\cos(2a_0-a_e-a_x)\sin b_e\sin b_x\rangle,\\
 G(x-e)-G(x-e')
     &=2\langle\cos(a_e-a_x)\sin b_e\sin b_x\rangle .
 \end{aligned}
$$
确实同时翻转全部 $b$ 后权重不变。按[镜像角分解](../../infrared/scale.md#自由态与两个方向的反射)，展开每组边的指数。固定每条边重数后，$b$ 积分带 $\sin b_e\sin b_x$，逐边再展 $\cos(b_i-b_j)$ 可见非负。只需比较 $a$ 的两个积分。

将 $a$ 的每条余弦边标号，积分等于定向数除以 $2^{\#\mathrm{边}}$。第一式的外腿取 $e,x$ 两枚正荷、原点两枚负荷。原点不配对，其余点连外腿一起均匀配对每点所有入出半边。从 $x$ 的指定正荷出发，所循路径必止于原点。将路径反向并反转 $x$ 的外腿，原点的两枚外腿撤去，得到第二式的 $e-x$。所有被配对点入出数不变，故配对权不变。由输出的 $x$ 外腿逆读到原点即复原输入，若先读到 $e$ 的外腿则无逆像。这证明定向数的比较，允许两标号在同一点。求和后取自由极限即为 (1)。

## 六个方向

任意两个不同的单位格方向都能用上述镜面互换。逐点角分部积分给
$$
         \sum_{|e|_1=1} (G(x-e)-H_e(x))
                 =\frac2\beta(G(x)-\mathbf1_{\{x=0\}}).
$$
所以每个方向满足
$$
 \boxed{\quad
 \left|\frac{\beta}{2}(G(x-e)-H_e(x))-
              \frac{G(x)-\mathbf1_{\{x=0\}}}{6}\right|
            \le C_\beta D(x).
 \quad}                                                            \tag{2}
$$
用[分离差分](../../ward/flux/chart.md)及 $a_R=X_R/R^3$，$X_R=\sum_{Q_R}G$，在 $|x|_\infty=R$ 有
$$
               H_e(x)=\left(1-\frac1{3\beta}\right)G(x)+O(a_R/R).
$$
若除以真实点值，仍有误差 $O(\log^2(2+R)/R)$。确实对任一单位步沿该方向的轴距离，先用[固定平移的相对比较](../stress/mass.md#二点相对平移)控制 $D(x)/G(x)$，再用[临界下界](../../infrared/scale.md)即可。

## 有限保留区的全部贴边项

约定 $Z_R(f)=(R^3 X_R)^{-1/2}\sum_i f_i z_i$，此处 $f_i$ 是格点表。取有限诱导区 $B\subset Q_{L R}$，内外间的有向边集记为 $\partial B$，起点在内。设 $\#\partial B\le L R^2$，$K=G^B$ 是自由内图二点，$d_i$ 是 $i$ 发出的割边数。记
$$
 \xi_i^B=z_i-\frac\beta2\sum_{j\in B:\,j\sim i}(z_j-z_i^2\bar z_j),
 \qquad
 A_B(w)=\frac1{\sqrt{R^3X_R}}\sum_{x\in B}w_x
                    \left(\sum_{i\in B}K_{xi}\xi_i^B-z_x\right).
$$
$A_B$ 以自由内图系数在全格上读数。若 $w\ge0$，则 $\langle A_B(w) z^p\rangle\ge0$ 对一切有限支撑整数表 $p$ 成立，见[整荷配对 (3)](../../non-gaussianity/extension/signed.md#对任意外接图的读数)。

设 $w$ 支于 $B$，$\|w\|_\infty\le1$。取实表 $f$ 满足 $\|f\|_\infty\le1,\ \|f\|_2\le R^{3/2}$，且 $Z_R(f)$ 是有限表沿包含原点的立方截断的均方极限。则
$$
 \begin{aligned}
 R^3X_R\langle A_B(w)\overline{Z_R(f)}\rangle
  &= w^{\mathsf T}K f|_B-w^{\mathsf T}G f
      +\frac16\sum_{i\in B} d_i(Kw)_i(G f)_i \\
  &\hspace{10mm} +O_L\big(R^3 X_R\sqrt{X_R}/R\big).
 \end{aligned}                                                       \tag{3}
$$
特别在所有割边内端上 $(G f)_i=0$ 时，[单点避让 (3)](../../non-gaussianity/extension/first.md#对正源的一条明确余项)中的方向读数加总后，在磁场单位只付 $O_L(\sqrt{X_R}/R)$，由[严格幂次上界](../../large-charge/magneticpower.md)这是负幂。仍要估计 (3) 左端的有号量。

证明时先取有限表。在全图上 $\langle \xi_i\bar z_x\rangle=\mathbf1_{\{i=x\}}$，每条漏掉的边另加 (2) 左侧的第一项。故 (3) 只须界定余项。记 $g(j)=G(je_1)$。逐行用坐标单调性望远镜，得
$$
     \sum_{x\in Q_R}D(x)\lesssim 1+\sum_{j\le R} jg(j)
                                      \lesssim\sqrt{X_R}.
$$
末式在 $\sqrt{X_R}$ 内用 $g(j)\lesssim 1/j$，其余用 $\sum_{j\le R}j^2g(j)\lesssim X_R$，后一式按不交的一范数壳求和。外部由分离差分及[滑动红外](../../infrared/scale.md)有 $D(x)\lesssim X_R/(R^2 |x|_\infty^2)$，故
$$
       \sup_i\sum_x D(x-i)|f_x|\lesssim
              \sqrt{X_R}+X_R/R\lesssim\sqrt{X_R}.
$$
被 (2) 单列的 $x=i$ 项也在此量级。最后用 $|(Kw)_i|\le C_L X_R$ 及割边数，得 (3)，再传给均方极限。
