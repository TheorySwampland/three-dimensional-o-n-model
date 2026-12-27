# 从单位半径的直臂平衡到所有截锥的射线等式

**研究推导，待复核。** 沿用[单点试验](trial.md)及[每一物理网的实际运动表](../armmotion/end.md#运动表的全部输入)，先在同一物理网、同一半径工作。用 [Ising 的一般模群定理](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Table/PhysicalCone.lean#L22)接收实际试验。以下列出在 XY 中取哪些代数、哪些量有强极限、换半径用了哪些信息。全程不要求 W，也不要求预先识别物理空间和磁空间。

## 射线与半径

采用 $q=z-t,\ v=z+t$，横坐标 $x$。写
$$
 \begin{aligned}
    H_d(q,x,v)&=v-x^2/(d-q),\\
    T(d,a,b)&=\{0<d-q<a,\quad 0<H_d<b\},\\
    C(d,a)&=\{0<d-q<a,\quad H_d>0\}.
 \end{aligned}
$$
因此 $C(a,a)=\Gamma_+(x^2/a)$。对任一方差单位聚点 $P$，若在趋零的一列半径 $R$ 上有
$$
            \alpha_R=z_R,\qquad
     \mathcal F(T(0,2R,2R))
                      =\bigcap_{t>2R}\mathcal F(T(0,t,t)),           \tag{1}
$$
则对所有 $a,b>0$ 及 $d\in\mathbb R$，
$$
      \boxed{\qquad
          \mathcal F(T(d,a,b))=\mathcal F(C(d,a)).
                 \qquad}                                           \tag{2}
$$
这里 $\alpha_R=\alpha(S_{\log R}P)/R$，$z_R=z(S_{\log R}P)/R$，见[直臂平衡](balance.md)。第二项条件只排除可数个半径，因[物理 Hilbert 空间可分](../screening/matrix.md#结论)，递增代数族单位球的弱算子拓扑有可数基，每一右跳可用一个基开集区分，该基开集以后不再适用。因此第一项只需对几乎处处的正半径成立，甚至只需任意小半径内都有不可数多个取等点。下文末节给出在不变概率支集上取得所有半径第一项的方法。

## 一列真实试验

固定 (1) 的一个半径，令 $a=2R$。取 $0<c\le R/8$ 及任一整数 $m\ge0$，使用
$$
                 f(x)=\min(c,(c+m-|x|)_+).
$$
这是 [Ising 的平台](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Wedge/Plateau.lean#L20)，满足[低费用试验](trial.md#结论)对 $B=c+m$ 的条件。取 $h\downarrow0,\ \epsilon=(h/R)^{2/3},\ \tau=\epsilon/4,\ \eta=\epsilon/(2-\epsilon),\ k=(1-\eta)/R$。于是 $Rk<1$ 且平均速度 $\mu=(1-2\tau)k=(1-\epsilon)/R\uparrow1/R$。由该处 (1)–(2)，每个步长可选充分大的正偶数 $n$ 及 $n/3\le i\le 2n/3$，使 $nh\to\infty$ 且
$$
 \begin{gathered}
       P_*=U_g\subset Q_*=U_{g+f_i},\quad
       [Q_*,W_*]=0,\quad
          (P_*\vee W_*)'=\mathcal D_R\vee R(X^n),\\
                       c(P_*,Q_*;W_*)\longrightarrow0 .             \tag{3}
 \end{gathered}
$$
$W_*$ 取同处的整张探针，含整个续臂。各 $m$ 的选取可以不同。上下剖面 $g,g+f_i$ 有界且 Lipschitz，故由[物理剖面的对偶 (1)](../pulserow/profile.md)两项确为对应正侧切口的对易子。$W_*$ 的开片内有[内矩阵 (1)、(2)](../screening/matrix.md#结论)，给出共同强星逼近及与有限因子读数相同的费用。

这些数据满足 [Trial 和 Marked](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Table/Pulse.lean#L29) 的条件。各词切口的精确拼接取[实图 (4)](../armmotion/tube.md#任意字的两种读法)，运动及其真空不变性取同页首节及[物理群律](../armmotion/boost.md#正确的群律)。从原点盘到本页坐标的固定运动是 $(q,x,v)\mapsto(R-v,x,R-q)$。经该运动共轭，原点盘中的步运动化为 $M(s,b,c_0)$，即移动轨迹第三参数用 $c_0$ 以区别于平台高度。标记剖面的水平偏移正是 $x_+(ih)$。式 (3) 中的读数与所引定理的 charge 相同，见[同一互信息](../screening/rail.md#光向增量的单调性)。

## 返回标记盘的坐标

对每份试验用 $M(ih,b(ih),c_0(ih))^{-1}$ 同时搬回三个代数。按照[实际运动律](../armmotion/tube.md#移动前缘的图)，在 $q=0$ 光面上横坐标减去 $x_+(ih)$，两个背景剖面减去同一仿射函数，因而增量仍为 $f$。记新背景为 $u_j$，新探针为 $X_j$，$j$ 为步长列的序号。由 [Marked.physical](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Table/Pulse.lean#L85)，得到下列数据。

* $u_j$ 连续、次二次增长，且
  $$
          -13^2(1+y^2)/R\le u_j(y)\le y^2/(2R).
  $$
  下界用[首段位移](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Table/Run.lean#L41)。整条水平词的时间是首段的四倍，标记在首段中三分之一。正段有 $x_+'\ge1$，其它两段可以很慢，逆位移估计只对这个标记取。
* 记 $A_j$ 为首段开臂及该段每个步点开盘的并，再作上述标记坐标变换。由运动拼接，$(U_{u_j}\vee X_j)'=\mathcal F(A_j)$。所有 $A_j$ 含同一个中央开盘。内极限覆盖 $T(a,a,a)$ 的每个紧内测试。事实上中心两侧的步点可选到任意固定横移参数 $s$，对应标架收敛至 $(s,s/R,s^2/R)$，见[整段开区的覆盖](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Table/Domain.lean#L73)。这些极限盘覆盖该管。在同一 $q$ 上取 $x=(a-q)s/R$ 即可把点搬到横坐标零，余下盘条件正是 $0<H_a<a$。
* 由[无限延长的首段作屏障](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Table/Domain.lean#L51)和[两条包络](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/RayCut/Schedule.lean#L107)，$A_j$ 落在无限上下比较轨道形成的通道内。其上剖面至少为 $y^2/(a+d_j)-e_j$，下剖面至多为 $a+y^2/d_j+e_j$，其中 $d_j=1/\mu-R>0,\ e_j=k h^2$。此处用首段的同向无限延长，和整条水平词的背景 $u_j$ 有别。因此对每个 $t>a$，将 $A_j$ 平移 $(-d_j,0,2e_j)$ 后，充分晚时全在 $T(a,t,t)$。确实两侧分别对横坐标作二次配方，得到
  $$
            -e_j<v-x^2/(a+d_j-q)<a+e_j,\qquad 0<q<a .
  $$
* 搬回后仍有 $[U_{u_j+f},X_j]=0$，$c(U_{u_j},U_{u_j+f};X_j)\to0$。这两项由真空协变。

## 四个模群

下列为所用一般定理的输入对应。

* [运动学和 CutData](../screening/rail.md#光向增量的单调性)用普通楔模群、模镜像、Weyl 运动及非负折线，这些均取物理网。正侧和负侧的连续次二次剖面对偶及所有有界连续增量的平移也见[实际剖面 (10)](../pulserow/profile.md#任意背景上的平移)。
* [PlanarLocal](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Contact/Seam.lean#L26) 是水平片单调、不交片对易及有界开片内的矩阵逼近。前两项取水平开发展，末项由[内矩阵](../screening/matrix.md)给出，空片取标量。于是可用[负平楔的紧内测试](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Table/Reserve.lean#L43)。[Vacuum](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/WordVacuum.lean#L29) 对可分 Hilbert 空间的单位向量即成立。
* 四个代数依次取 $U_{u_j}, U_{u_j+f}, U_{u_j}\vee X_j,U_{u_j+f}\vee X_j$。上节两条对 $u_j$ 的界分别给前者内部和末者对易子内的固定循环测试，后者还用 $f\le R/8$ 和中央开盘。由内外极限及 (1) 的右正则，第三个代数按对易子时间符号的模群强收敛到 $T(a,a,a)$ 的模推进，见[未改动一角的取补极限](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Table/Complement.lean#L30)。无需第四个代数有任何几何极限。

因此对 $M=\mathcal F(T(a,a,a))$，令 $B_M(s)$ 为模酉，方向取普通正楔时 $v\mapsto e^s v$，$V(t)$ 为普通 $v$ 平移。由 [physical_vertical](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Table/Physical.lean#L77)，
$$
                  B_M(s)V(t)=V(e^s t) B_M(s).                       \tag{4}
$$
用的是所有整数 $m$、同一高度 $c$ 的上述试验。该定理的[四角极限](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Table/Ray.lean#L16)先取一列费用可和的子列，对固定平台的光面平移得到 (4) 的相应关系，最后平台增至常数。

按[半高度的重叠及包含](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Ray/Cone.lean#L53)，下半管 $\mathcal F(T(a,a,a/2))$ 真空循环，平移 $a/2$ 后仍含于 $M$，$M$ 与整份平移后代数又都在 $\mathcal F(C(a,a))$ 内，后者有分离真空。结合 (4) 及光向正能，得 $V(a/2) M V(-a/2)\subset M$。由 (4) 延至全部正平移。它们的几何并覆盖 $C(a,a)$，故有 (2) 的正方形版本。

## 去掉例外半径

对任意目标 $a,b>0$，取已成立的正方形边长 $l=2R\le\min(a,b)$。按[一次纵向推进](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Table/AllCone.lean#L21)，取 $q\mapsto aq/l,\ v\mapsto lv/a$。深度变为 $a$，高度变为 $l^2/a\le b$，截锥的上端仍无高度限制。夹入所需高度再平移到 $d$，即得 (2)。

在每一磁聚点应用真实运动表，由[幂次递推 (7)](../selection/pulse.md#幂次下界和全时间窗)有 $\alpha(P)\ge z(P)$。又由[任一不变律的平衡 (1)](balance.md#结论)，$\alpha-z$ 在每一伸缩不变概率 $\rho$ 下积分为零。它是下半连续的，故在 $\operatorname{supp}\rho$ 上恒零。支集在伸缩下不变，所以每一支集内的 $P$ 有所有半径 $\alpha_R=z_R$。第二项右正则只排除可数集，故每个这样的物理网都有 (2)，包括 W 的单点情况。
