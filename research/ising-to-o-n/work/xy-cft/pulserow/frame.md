# 有限半矩形之间的光面背景差

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的一列方差单位磁场极限，逆格距为 $N_j$。用真磁局域网 $M$ 和真空 $\Omega$。本页把[原格平面薄口](../armmotion/window.md)传到**有限**的两个半矩形。负项只用原格弱压缩，正项的外部由一次纯化取得。两个条件代数之间允许用任意非平直的光面切口。方向输入是[任意方向的半面](../fixed/turn.md)给出的磁楔弱定位。若仅有坐标轴的该项定位，以下证明会要求该方向自己的薄口费用。

## 矩形的两端

对任一有界凸开平面片 $C$，设
$$
      \widehat M(C)
       =\bigcap_{W\supset\{0\}\times\overline C} M(W).
$$
先取所有边在时间零面上的开标准楔，轴向任意，并要求闭片在楔内。也可以把全部包含它的 Poincaré 楔加入交。确实对于 $\operatorname{dist}(x,\overline C)>|t|$ 的一点 $(t,x)$，从 $\overline C$ 到 $x$ 的最短线段给一个法向，使某个上述标准楔含闭片，反楔含这点的邻域。故交代数与这片开类空补内的 $M$ 对易。任何其它包住闭片的楔的反楔也在开类空补中，应用[楔对偶](../fixed/edge.md#标准楔)即可。对于只包住开片的支撑楔，可先将其外移，再由反楔的内穷竭去掉移动。下文还用到扩大的局部网 $N$，只要它含 $M$ 并和 $M$ 相对局域，则 $N$ 在同一个标准楔上与 $M$ 相等。于是 $\widehat M(C)$ 也同 $N$ 在上述开类空补的代数对易。

按[真平面](../../ising-ii/plane.md)作磁嵌入。用到的方向输入准确如下。对于每次固定转角与有界格胞放置，支在 $C$ 所给格点集合内的任意收缩列，压回磁空间后都在 $\widehat M(C)$ 内。只需对 $C$ 的外半面逐个检验，所有测试在各自的磁坐标中比较。因有严格余量，格点边沿可任意分配。反过来，$\widehat M(C)'$ 中的每个酉和伴随可以在整张平面的 $C$ 外因子上强实现。事实上它与上述所有压缩对易，在任一有限磁向量表上应用[同一因子的同时纯化](../action/recovery.md#同时搬动一组向量)，也把酉的伴随作用过的表列入即可。这里外因子可用全体余点，不要求补集有界。

置
$$
 \begin{aligned}
 Q&=(-4r,4r)\times(-2r,2r),&
 D&=Q\cap\{z<0\},& K&=Q\cap\{z>0\},\\
 E&=(-r,r)\times(0,d),&
 0&<d\le r/4,\qquad
 \Lambda(r)=\liminf_j L(\log(N_j r)).
 \end{aligned}
$$
$L$ 用[原格薄口 (1)](../armmotion/window.md#一次给定任意远区)的费用。取任意保幺完全正映射 $\Phi:M_k\to\widehat M(K)$。假设按每次放置，它和伴随可在原格 $E$ 上强实现。这里的强实现要求各矩阵单位的像逐项在磁空间的有限向量表上强收敛，可用保幺完全正映射。则
$$
 \boxed{\quad
   I(\Phi:\widehat M(K)')-I(\Phi:\widehat M(D))
       \le C\,\frac dr\,\Lambda(r).
       \quad}                                                       \tag{1}
$$
对[整个平面片发展的磁代数](../cofinal/speed.md#磁双锥的强实现)中的所有有限输出，强实现由磁酉及[共同实现矩阵单位](../modular/matrix.md#同时实现所有矩阵单位)给出。对[由紧内双锥的楔交生成的扩网](join.md#时空中的同一代数)也成立，因为它在此发展中由紧内闭盘上的楔交生成，后者在略大开片中均有[双向强实现](convex.md#两种收敛和开凸片上的期望)。只须在有界代数上用生成酉和有界强星稠密逼近。

令 $Z_j$ 为 $Q$ 的整个原格外因子。由纯性它给 $Q$ 的一份纯化。取任一自由超滤。对正项在 $D_j Z_j=K_j^c$ 上用刚才的强实现，对负项在 $D_j$ 上用弱定位，由[有限输出互信息的两侧估计](../modular/matrix.md#有限读数)分别得到
$$
 \begin{aligned}
     I(\Phi:\widehat M(K)')&\le\lim_{\mathscr U} I_j(\Phi_j:D_j Z_j),\\
     I(\Phi:\widehat M(D))&\ge\lim_{\mathscr U} I_j(\Phi_j:D_j).
 \end{aligned}
$$
两项分别仅用该处 (1) 的一个方向。该处所列的有限点因子条件在 $K_j^c$ 一侧并非必需，下界只对固定有限矩阵测试作强实现，真实 $K_j$ 有限，补因子给出的矩阵元、二次式和数据处理证明相同。两式用的是同一 $\Phi_j$。右边相减后至多为 $I_j(E_j:Z_j\mid D_j)$，由有限输出的数据处理。先取实现 $\Lambda(r)$ 的子列。由于左边与原格放置无关，在该子列对任意超滤的蕴含给出每次放置的普通下极限界。对原格非负量用 Fatou 和薄口上界，得 (1)。不要求一族随放置可测的实际实现。

因此若一批代数 $U$ 满足
$$
                 \widehat M(D)\subset U\subset \widehat M(K)',      \tag{2}
$$
对所有这些 $\Phi$ 有
$$
              \operatorname{osc}_{U} I(\Phi:U)
                            \le C(d/r)\Lambda(r).                   \tag{3}
$$
只用了对代数包含的单调性。这里的 $D$ 在小片正下方，有限横长、有限深度。$U$ 可以有正负两种远处位移，也可在无穷远有不同斜率。

## 两种切口都在这一区间内

以下用 [Ising 的光坐标](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Wedge/Coordinate.lean#L20) $q=z-t,v=z+t$，中间的 $x$ 是横向坐标。写
$$
 \begin{aligned}
  \Gamma_+(g)&=\operatorname{int}
     \{q>0:\ v+(x-y)^2/q\ge g(y)\text{ 对所有 }y\},\\
  \Gamma_-(g)&=\operatorname{int}
     \{q<0:\ v-(x-y)^2/(-q)\le g(y)\text{ 对所有 }y\}.
 \end{aligned}
$$
两者相互类空。先取外代数 $U_g=N(\Gamma_-(g))$，假设 $N(\Gamma_+(g))'=U_g$，即这一枚光面切口的几何对偶。只要
$$
          \{0\}\times D\subset\Gamma_-(g),\qquad
          \{0\}\times K\subset\Gamma_+(g),                           \tag{4}
$$
就有 (2)。为处理闭片边沿，$\Gamma_+(g)$ 中每一点都同 $\{0\}\times\overline D$ 严格类空。因为若在闭片上恰为光状，可在开集 $\Gamma_+(g)$ 内微调时间后再移闭片点到内部，违反 (4)。对 $\overline K$ 同理。用第一节的标准楔分离先得 $U_g\subset\widehat M(K)'$，再用 $\widehat M(D)\subset N(\Gamma_+(g))'$ 即得。

还有一种无需几何对偶的用法。取[外楔的交及光面平移](../action/moment.md#趋于抛物线的凸函数)，在本页的符号下使凸剖面 $h$ 对应所有仿射 $l\le h$ 的 $M(\Gamma_+(l))$ 的交，记为 $\mathcal A_h$，一般连续至多二次的剖面按该页的群定义。坐标换算为该页的两光坐标 $(u,v)=(q,-v_{\rm 本页})$，必要时用时间反演。令 $U_g=\mathcal A_g'$。只要有连续凸 $h\ge |g|$，至多二次且
$$
       \{0\}\times K\subset\Gamma_+(h),\qquad
       \{0\}\times D\subset\Gamma_-(-h),
$$
则 $\widehat M(K)\subset\mathcal A_h\subset\mathcal A_g$。事实上对每个支撑仿射楔用本页第一节即可。另一侧由[模共轭的反射](../action/horizon.md#取交与取并)得 $\widehat M(D)\subset\mathcal A_{-h}'\subset U_g$。反射对二次增长的连续剖面也成立，取有共同二次上盖的逐点收敛折线，对光面平移及其逆用强收敛即可。这验证 (2)，未把群定义的切口和几何切口认同。

例如 $g$ 是 [Ising 标记坐标](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Variation/Window.lean#L37)的背景，满足 $\mathrm{AffineRemote}(128w)$。取 $r=8w$。由[该条件的平直及投影两项](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Pulse/Short/AffineRemote.lean#L17)，
$$
                 |g(y)|\le h(y):=\frac{(|y|-32w)_+^2}{32w}.
$$
确实 $|y|\le384w$ 时 $g(y)=0$。其余 $y$ 用 $(x,z)=(32w\operatorname{sgn}y,\pm32w)$ 的投影条件得此上盖。对 $|x|<32w,\ 0<z<16w$，有 $z+(x-y)^2/z>h(y)$，对 $D$ 同样，且各点都可稍作扰动。于是对 $0<\rho\le1$，$\rho g$ 均有 (2)。这一段对任何固定 $w$ 都适用。仅有[压强前缀](../cofinal/bound.md)给的是费用的累计控制；再用[逐档几何上界 (11)](../selection/bootstrap.md#闭口与局部求和)，$\Lambda(r)$ 可以一致有界，见[物理网的同一估计](physical.md#先选原格放置再在同一物理空间回转)。
