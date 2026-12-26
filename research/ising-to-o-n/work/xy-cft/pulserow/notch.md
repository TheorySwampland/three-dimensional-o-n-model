# 紧支非负折线的平面和光面对偶

**研究推导，待复核。** 在[同一物理网](../armmotion/boost.md)上用[任意小片的平面可加性](convex.md)、[局部直缝删除](../armmotion/seam.md)、[有限框费用](physical.md)、[有限费用下的相对闭性传递](complement.md#有限费用传递相对闭性)。适用于自由 XY 在 $\beta_\chi$ 的任一方差单位磁聚点及其任一固定自由超滤。此页对应 [Ising 的局部外部回收](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Notch/Transport.lean#L53)和[倾斜平面取极限](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Wedge/Dual.lean#L73)。不预设局域可观测量等于全部物理场，也不使用任何圆缝删除。

## 平面上的开口

给连续非负紧支折线 $g:\mathbb R\to[0,\infty)$，折点有限，置
$$
     H_g^+=\{(x,z):z>g(x)\},\qquad
     H_g^-=\{(x,z):z<g(x)\},\qquad
     J=\{(x,z):0<z<g(x)\}.
$$
则
$$
                  \boxed{\qquad
          \mathcal R(H_g^+)'=\mathcal R(H_g^-).
                        \qquad}                                     \tag{1}
$$
零折线由[物理楔对偶](../armmotion/boost.md#正确的群律)和水平投影成立。取 $J\ne\varnothing$。在物理框的记号下，取 $r>0$ 足够大，$d=r/4$，使 $J\subset E$。令 $O=(-5r,5r)\times(0,3r)$ 及
$$
  X=\mathcal R(J),\quad V=\mathcal R(H_0^-),\quad
  U=\mathcal R(O)',\quad
  P=\mathcal R(O)\cap X',\quad Q=\mathcal R(H_g^+) .
$$
由[物理紧集对偶](convex.md#外部的补全)，$R^+(K)\subset\mathcal R(O)$，其中 $K=(-4r,4r)\times(0,2r)$。因两者的底边在同一直线上，先将 $\overline K$ 上移 $\eta>0$，仍在 $O$ 内时用紧集对偶，再送 $\eta\downarrow0$ 即得。因此
$$
       V\subset U\subset R^+(K)',\qquad
           c(V,U;X)\le C_0d/r<\infty                               \tag{2}
$$
由[有限框 (2)](physical.md#区间内的背景)及包含单调性成立。$X$ 是[共同有限输出](physical.md#开区中的共同有限输出)适用的开片，不要求 $J$ 连通。

下面证明 $P\subset Q$。取紧集 $C=\overline O\cap\{z\ge g(x)\}$。$C^c$ 内除水平线 $z=0$ 外的点全在 $(\overline O)^c\cup J$ 内。由直缝删除和可加性，
$$
      \mathcal R(C^c)
          \subset \mathcal R((\overline O)^c)\vee X\subset P' .
$$
故 $P\subset\mathcal R(C^c)'\subset\mathcal R(H_{g-\eta}^+)$ 对任意 $\eta>0$，仍用紧集对偶。上移 $\eta$ 后在 $Q$ 中，送 $\eta\downarrow0$ 得所求。

$P$ 含有 $\mathcal R(O\cap H_g^+)$，后者有非空开内区，故 $\Omega$ 对 $P$ 循环，对 $X$ 也循环。沿 $g$ 的图去缝，只须依次移去有限条支撑直线，最后利用单调性放回多移掉的部分。于是
$$
             P\vee X=\mathcal R(O),\qquad
             Q\vee X=\mathcal R(H_0^+)=V'.
$$
以 $d_X(T)=(T\vee X)'$ 记，则 $d_X(P)=U$，$P=d_X(U)$，$d_X(Q)=V$。用 (2) 和[相对闭性 (5)](complement.md#有限费用传递相对闭性)，得到
$$
                  Q=d_X(V),\qquad Q'=V\vee X .
$$
在 $H_g^-$ 内去掉水平直缝，得右边为 $\mathcal R(H_g^-)$，证明 (1)。所用精确对偶只从直边的楔进入，$O$ 的边界未假定本身有对偶。

## 推到光面

用 $q=z-t,v=z+t$，记
$$
 \begin{aligned}
  \Gamma_+(g)&=\operatorname{int}\{q>0:\,
                            v+(x-y)^2/q\ge g(y)\ \forall y\},\\
  \Gamma_-(g)&=\operatorname{int}\{q<0:\,
                            v-(x-y)^2/(-q)\le g(y)\ \forall y\}.
 \end{aligned}
$$
则
$$
             \boxed{\qquad
                \mathcal F(\Gamma_+(g))'=\mathcal F(\Gamma_-(g)).
                    \qquad}                                         \tag{3}
$$
两侧严格类空，见 [Ising 的两段配方](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Wedge/Coordinate.lean#L75)。因此只须证左边包含在右边。

以 $(q,x,v)\mapsto(\rho q,x,v/\rho)$ 推进 $\rho g$ 的平面切口，$\rho>0$。得到平面 $q=\rho^2 v$ 上的两片 $v>g(x)$ 及 $v<g(x)$，按 (1) 其物理代数互为对偶。这里指对平面代数作同一酉共轭。每侧的代数都包含在该片任意开时空邻域的代数内，因[物理平面网的定义及协变性](../armmotion/boost.md#水平投影与物理网)。

设 $M\ge1$ 上盖 $g$，$L\ge1$ 上盖 Lipschitz 常数，取 $\rho L<1$，$a=2M\rho^2$，$b=2M(1+L^2)\rho^2$。上片中 $q>0$，且
$$
                  v+b>g(x)+qL^2/4,
$$
因为 $(1-\rho^2L^2/4)v>(1-\rho^2L^2/4)g(x)$。下片中 $q-a<0$，且
$$
                  v-b<g(x)+(q-a)L^2/4 ,
$$
用反向不等式和 $g\ge0$ 即得。横向变量配方后，两处都在相应开内部。故两片分别在 $\Gamma_+(g)$ 平移 $(0,0,-b)$ 和 $\Gamma_-(g)$ 平移 $(a,0,b)$ 的区域内。于是前一平移区域的代数之对易子包含在后一平移区域的代数中。撤去后一平移，令 $\rho\downarrow0$，用物理平移强连续性即得 (3)。

以上给出 [Ising 的 GenericPlane 条件](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Wedge/Dilation.lean#L64)，可将其中的伸缩参数取一，倾斜参数取任意趋于零的 $\rho^2$。(3) 先只用于非负紧支有限折线，其余剖面见[抛物线夹逼](profile.md)。
