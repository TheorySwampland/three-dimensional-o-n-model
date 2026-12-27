# 直臂取等到整个物理网的圆盘四角公式

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的任一方差单位磁聚点 $P$ 和实现列上的任一自由超滤。用[物理 Lorentz 网](boost.md) $\mathcal F$、真空 $\Omega$。本页先汇总实际运动表，再直接在[共同的运动图](tube.md)上切角，得到 [Ising 的 DiskLaw](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Sector/Four.lean#L29)。在临界速度，两翼会贴到光面上。因此在严格速度时先截取各翼，极限读的是各翼和盘的**并代数的模群**。

## 运动表的全部输入

沿用[同一场的直臂与条带](../screening/gap.md#直臂条带和运动表)。在物理半径 $R>0$ 上记
$$
    a=2R,\quad e_R(u)=e_{S_{\log R}P}(u/R),\quad
    z_R=Z_P(a),\qquad
    \delta_R=e_R'(0+)-z_R .
$$
$e_R$ 是非负递增凹函数，$e_R(0)=0$，允许导数无穷。下列各项同时在这个网及半径上成立。

* [运动管的两种读法 (4)、(7)、(8)](tube.md#条件信息及原格直臂)和[任意两份有限臂的切口](finite.md)给出非负有限的 $C$、续臂单调性和直臂上界。实际上[直臂上界为等号](../cofinal/conditional.md#两根直臂直到相切点)。
* [单侧费用 (1)、(2)](../screening/rail.md#剖面和结论)与[交叉增量 (2)](balance.md#四个端点)给出有序可加的有帽轨道费用 $N$，[固定横宽条件](growth.md#一张宽度下的剖面条件)中 $G$ 可取统一常数。取平直轨道 $i_0=(0,a)$，对每个水平字 $w$ 的实际轨道 $i_w$，用共同退让 $u$ 定 $I(w)=N(u,i_w)-N(u,i_0)$。负项用[整份平带下界 (1)](../screening/strip.md#同一列的率)，读出的正是同列全部方向共有的 $z_R$。
* 由[带帽对偶](../pulserow/capped.md)、[共同中段](../pulserow/segment.md)、[标架中同一份开口](../pulserow/matched.md)和[等末端替换 (3)](../pulserow/replace.md#同步替换)，$J=C-I$ 对两种指定替换有局部性。故[八段差 (3)](growth.md#水平词间的切口)严格为零。

以上没有半径例外。代入[短词幂递推 (7)](../selection/pulse.md#幂次下界和全时间窗)及[同向长词费用 (1)、(2)](../screening/repeat.md)，在 $0<u\le R$ 有
$$
         \boxed{\qquad
           \frac{e_R(u)}u\ \ge\,
                   z_R-\frac C R (u/R)^{\log_2(7/6)},
              \qquad\delta_R\ge0 .
                   \qquad}                                         \tag{1}
$$
对 $0<\epsilon\le1/8$，取正向**恒速** $k=(1-\epsilon)/R$ 和 $b(s)=ks,\ c(s)=ks^2$，两侧各时长 $L>0$，左臂按朝外反读。记它们的开臂代数为 $X_k^-,X_k^+$，中央盘发展代数为 $\mathcal D_R$。由[同一份网的末端试验 (3)](../screening/gap.md#同一份网的末端试验)，
$$
      \delta_{\mathcal D_R}(X_k^-:X_k^+)
                       \le 2L(\delta_R+C\sqrt\epsilon/R).           \tag{2}
$$
这里下标为代数的 $\delta$ 是条件信息，右边 $\delta_R$ 为斜率之差。具体地，先固定 $\epsilon$ 令步长 $h\downarrow0$，取每步两肩各 $\epsilon h/4$，中段强度 $(1-\epsilon/(2-\epsilon))/R$。平均强度恰为 $k$，两份累计函数在有界时长上一致趋于上述恒速值。恒速开臂每一紧内片最终在脉冲臂内，底盘不变。先逐份读两侧的紧内矩阵，再精化，给 (2) 的下极限传递。由 (2)，$\delta_R=0$ 时对任意 $L$ 均有 [OpeningRate](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Sector/OpeningRate.lean#L26)。

## 用角坐标同时选两翼

以后处理 $\delta_R=0$ 的情形。取[初盘在 $(0,R)$ 的坐标](tube.md#移动前缘的图)，将两臂及盘同时送到以未来锥顶点为零的标架
$$
           (Q,X,V)=(q-a,-x,v),\qquad
           d=-Q,\quad s=X/d,\quad H=V-X^2/d .
$$
这里只在 $d>0$ 内使用后两个变量。$Q,X,V$ 的平方间隔仍为 $\Delta Q\,\Delta V+(\Delta X)^2$。依 [Ising 的角区定义](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Sector/Region.lean#L20)，对任一连续函数 $1\le f(y)\le f_0(y)=1+y^2$，记
$$
 \mathcal S_a(f)=
     \left\{d>0,\quad 0<H<a,\quad
             \frac1d+\frac{(s-y)^2}{H}>\frac{f(y)}a
                           \quad\text{对每个 }y\in\mathbb R\right\}. \tag{3}
$$
因 $H<a$，在无穷远有一致的二次正余量，严格条件即非严格条件的开内部。任何有限角取等时，固定 $s,H$ 略增 $d$ 即离开非严格集合。$f=f_0$ 时为移过的初盘发展。事实上在 $y$ 上取二次式的最小值，所得条件为 $0<d<a,\ X^2/d<V<a-X^2/(a-d)$。

暂设 $f=f_0$ 于 $|y|\le\kappa$ 及 $|y|\ge M$，$0<\kappa<M<\infty$。取 $L>2RM$。采用[两侧合在一起的图 (1)–(3)](tube.md#移动前缘的图)，在投影平面 $(d,X)$ 内取开片
$$
                  A_f=\{d>0:\ d f(X/d)<a\}.
$$
它含初盘投影 $A_{f_0}=\{d>0:d(1+s^2)<a\}$。盘外两翼指 $A_f$ 中 $d(1+s^2)>a$ 的正、负 $s$ 两部。其投影满足 $|s|\le M$，$d\ge a/(1+M^2)$。整片都在所用合图内，因为
$$
   |X|-\sqrt{d(a-d)}
         < L[1+k(d-R)]
$$
在翼上成立，右边至少 $Lkd>dM$。用 $\sigma=1/k-R$，由前缘公式直接算得该图上的高度
$$
             H_k(d,s)=
                \begin{cases}
                  a-d(1+s^2),&d(1+s^2)\le a,\\
                  \displaystyle\frac{\sigma}{d+\sigma}
                               [a-d(1+s^2)],& d(1+s^2)>a .
                \end{cases}                                         \tag{4}
$$
确实盘外取 $W=\sqrt{d(a-d)}$，时长为 $(|X|-W)/(1+k(d-R))$，代入即有 $V=(X^2+\sigma(a-d))/(d+\sigma)$。临界极限在翼上是 $H=0$，而有限 $k$ 时是严格类空图。

令 $B_k(f)$ 表图上 $A_f$ 的[边界开区](tube.md#由边界确定的开区)的物理代数。这里投影坐标变为 $(X,d)$ 仅改变符号和原点。由沿盘周去缝及图传播，
$$
            B_k(f)= B_k(f_0)\vee Y_k^-(f)\vee Y_k^+(f),             \tag{5}
$$
两翼代数各为相应翼片的边界开区代数，分别属于一只移过的恒速臂。负 $s$ 对应原来的右臂。空翼取标量。$B_k(f_0)$ 对所有 $k$ 都是同一只盘。$Y_k^\pm$ 只依赖各自开半轴上的 $f$。这几张代数均位于一只有界双锥内，可取上盖与充分晚的 $k$ 无关。理由是图上所用全部点在一固定紧集内，用覆盖图的这只双锥和图传播即可。

## 两个方向的几何极限

有下列夹逼。

* $\mathcal S_a(f)$ 的每一紧内时空片，最终在 $B_k(f)$ 所用的边界开区内。
* 有一份趋于零的平移 $\tau_k$，对任意 $a'>a$，最终
  $$
                     \tau_k B_k(f)\subset \mathcal F(\mathcal S_{a'}(f)).
                                                                    \tag{6}
  $$

第一项中，(3) 取 $y=s$ 给出投影严格在 $A_f$。边界为 $d'=a/f(y), X'=d'y$ 参数化的曲线，加上 $d'=0,X'=0,V'=a$ 这一点。前一曲线在极限中的高度为零。对图上相同边界，(4) 保证一致收敛到该极限，因为改变只在 $|y|\le M$ 内。点 $(d,X,V)$ 至极限曲线第 $y$ 点的类空间隔平方恰为
$$
       (d'-d)H+dd'(s-y)^2
                =dd'H\left[\frac1d+\frac{(s-y)^2}{H}
                                            -\frac{f(y)}a\right].
$$
到另一端点为 $d(a-H)$。由紧性，对任何紧内时空片有共同严格正余量。因此最终仍严格类空于全部图边界，即得第一项。

对第二项，只须把**图上的点**平移进大角区，再用图传播。令 $\tau_k$ 将 $V$ 增加 $\varepsilon_k=2\sigma(1+M^2)$，其它坐标不动。初盘部分成为直径 $a+\varepsilon_k$ 的水平盘的一部分，由盘公式及 $f\le f_0$，对充分晚的 $k$ 在所需开集内。两翼高度变为
$$
                  0<H_k+\varepsilon_k\le\varepsilon_k .
$$
投影有 $1/d>f(s)/a$，故对每个 $a'>a$，在 $y=s$ 时相对 $f(s)/a'$ 有固定正余量。$s$ 在固定紧集，故靠近 $s$ 的各 $y$ 仍有余量。其余 $y$ 用 $f(y)\le1+y^2$，$(s-y)^2/\varepsilon_k$ 一致支配 $f(y)/a'$。这证明 (6)。整个过程不要求 $k=1/R$ 时仍有开臂。

## 四个模群

记
$$
                  D_a(f,t)=\Delta_{\mathcal F(\mathcal S_a(f)),\Omega}^{it}.
$$
对每个固定的 $f$，除至多可数个 $a>0$ 外，
$$
     \bigcap_{a'>a}\mathcal F(\mathcal S_{a'}(f))
                       =\mathcal F(\mathcal S_a(f)).
$$
这是开区的单调性及[可分空间的右连续选取](../pulserow/annular.md#从平面紧集对偶取得中间因子)。在这样的 $a$，$B_k(f)$ 的模酉与伴随逐个 $t$ 强收敛到 $D_a(f,t)$。事实上真空两槽图的内逼近由紧内时空片的包含和可加性给出。对易子的逼近用 (6)，取任意 $a'>a$ 所对应代数的对易子，先作 $\tau_k^{-1}$ 作用，再让 $a'\downarrow a$。它们生成目标对易子。由[两图的逼近](../fixed/matrix.md#四角的双图)先得图投影强收敛，后用预解式和模酉的强演算。所有并代数含同一只开盘且有共同开外部，真空循环分离。极限角区有非空外部，例如 $0<d<a$。

把 $f$ 在左、右半轴的改动记作 $l,r$，用 $0$ 表未改动的 $f_0$，写 $D_{lr}=D_a(f,t)$，并类似记 $D_{l0},D_{0r},D_{00}$。在这四张角区都右连续且 $\delta_{a/2}=0$ 时，
$$
       \boxed{\qquad
         D_{lr}=D_{l0}D_{00}^{*} D_{0r}
               =D_{0r}D_{00}^{*} D_{l0}
                      \quad(t\in\mathbb R).
               \qquad}                                              \tag{7}
$$
确实 (5) 中按两翼是否加入恰给四处角，三片两两对易。由[条件信息的对称性及单调性](../fixed/matrix.md#定义与结论)，这两翼在盘上的条件信息至多为 (2)，故趋于零。在[有限读数的四个模群 (3)](../fixed/matrix.md#定义与结论)中按[物理网的内矩阵条件](../screening/matrix.md)作同一论证，取正、反两种次序。在公共盘内和公共开外部各取任意收缩，两端的真空像张成稠密集。用上述四个强极限及 Fatou 即得对几乎所有 $t$ 的两份模酉乘积等式，由强连续性给全部 $t$，整理即为 (7)。这里不需要关于 $\epsilon$ 的模谱一致尾估计。

## 从稠密半径到任意角区

因此若 $\delta_R=0$ 对几乎每一 $R>0$ 成立，则 (7) 对**一切** $a>0$ 和任意 $1\le f\le1+y^2$ 的连续 $f$ 成立。事实上，先对固定有截断的 $f$，取共同的好直径从下趋向 $a$。由 (3) 的严格余量和 $H<a$ 可知对应角区递增穷尽目标。递增代数的真空图按强星稠密性给模酉强收敛，故 (7) 过极限。再取连续截断 $\chi_j\uparrow1$ 于 $\mathbb R\setminus\{0\}$，在零附近及无穷远都为零，置 $f_j=f_0-\chi_j(f_0-f)$。于是 $f_j\downarrow f$，在每一紧集一致。对 (3) 中固定的内部点，远角用 $H<a$ 时的二次余量，有限角用紧集一致逼近，所以仍为递增穷竭。这也证明只须 $\delta_R=0$ 在删去任何可数集后仍稠密的一组半径上成立。

对两份左改动及两份右改动，分别使用 (7) 即得
$$
     D_{l_1 r_1}D_{l_0 r_1}^*=D_{l_1 r_0}D_{l_0 r_0}^*,\qquad
     D_{l_1 r_1}D_{l_1 r_0}^*=D_{l_0 r_1}D_{l_0 r_0}^* .           \tag{8}
$$
这里各份改动未要求相互有序。更一般地，在 (3) 中将 $f(y)/a$ 换成任意连续 $F$，满足
$$
      c\le F(y)\le c+\beta(y-y_0)^2,\qquad
                 H<\beta^{-1},\qquad c,\beta>0 .
$$
以 $y_0$ 为左右分界仍有 (8)。取 $a=1/\sqrt{c\beta}$，$\lambda=\sqrt{\beta/c}$。推进 $d\mapsto\lambda d,\ V\mapsto V/\lambda$ 将角变量变为 $s/\lambda$，原剖面变成 $f(\lambda y)/(\lambda a)$，高上限为 $a/\lambda$。再用保持 $d,H$ 而令 $s\mapsto s+y_0$ 的零旋转，正得到全部这些剖面。由真空协变性得结论。

本页的 (1) 是每一聚点上的下界，(2) 在同一网内使用两类实际臂，(7)、(8) 则在精确直臂取等时给出角区的模等式。由[平静列和轨道的两头](../screening/gap.md#平静列和轨道的两头)，在该处的每个平静极限和任一聚点伸缩轨道两端的聚点上，各半径均满足这个取等条件，故 (7)、(8) 适用。
