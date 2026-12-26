# 曲边区域的精确对偶和直线上的强可加性

**研究推导，待复核。** 取[任一磁聚点的物理空间](intrinsic.md)上的局部网 $\mathcal R$。所有对易子均在这份真空生成空间内取。采用[两块曲边区域](arc.md)的有限段 $C^{1,1}$、有限非退化角条件，允许区域不连通及有孔。不需预设磁投影等于一。

## 一只开盒检验代数相等

设 $M\subset L$，有固定物理小开盒的代数 $N\subset L'$，且 $M$ 含另一只小开盒。若 $I(L:N)=I(M:N)<\infty$，则
$$
                                 M=L.                                \tag{1}
$$
这里只须 $I(M:N)$ 是对 $N$ 中有限输出 $\Phi$ 的 $I(M:\Phi)$ 的上确界，且 $I(L:N)$ 上盖同类的 $I(L:\Phi)$。用[有限逼近](../comparison/tilted.md#物理读数的支撑)在 $N$ 一侧取一份共同输出，同时逼近 $\Phi$ 和在 $M$ 一侧的近最优试验。由[后处理不增大包含差](../fixed/edge.md#从一份近最优输出控制全部输出)及固定输出的强星连续性，
$$
                     I(L:\Phi)-I(M:\Phi)
                                 \le I(L:N)-I(M:N)=0 .
$$
两只小开盒各有[真空循环性](open.md)。故[二元微扰的严格性 (1)](../pulserow/strict.md)给出 (1)。这一步也适用于夹在两份可作有限逼近的代数之间的 $L$。无须假定待判定的 $L$ 已有内逼近。

## 所有边界位置的对偶

令 $F$ 是上述有界区域，$E=\mathbb R^2\setminus\overline F$。则
$$
          \boxed{\qquad
             \mathcal R(F)=\mathcal R(E)'
               =\bigcap_{U\supset\overline F,\ U\text{ 开}}\mathcal R(U).
                \qquad}                                             \tag{2}
$$
取 $M=\mathcal R(F)$，$L=\mathcal R(E)'$。任意严格外增厚 $F^+$ 有 $M\subset L\subset\mathcal R(F^+)$，见[有余量的对偶 (2)](../armmotion/boost.md#水平投影与物理网)。后一包含只用[整外部的截断](../pulserow/far.md)、固定有限格形和[物理有限表纯化](../equality/physical.md#物理空间)。不用该页后面的 Lorentz 作用。

取距 $F$ 严格正距的一个有界开矩形作 $N$ 的支撑。$F^+$ 取[有限图册的外包 (3)](arc.md#局部边界的变动)，小到仍同此矩形正离。由[正离曲边区域的连续性 (1)](arc.md#结论)有
$$
  I(M:N)\le I(L:N)\le I(\mathcal R(F^+):N)
                                  \longrightarrow I(M:N)<\infty .
$$
对中间量也可只取 $N$ 侧有限输出。由 (1) 得到 (2)。对整个外部再取一次对易子即可。对[物理网的开发展](../armmotion/boost.md#水平投影与物理网)，有
$$
             \mathcal F(\operatorname{dev}F)
                          =\mathcal F(\operatorname{dev}E)' .
$$
同一式由[物理 Lorentz 协变 (7)](../armmotion/boost.md#从一只真楔沿整个外部传播)可搬至任意类空仿射平面。

由此，原格实区域只要含 $F$ 的任一固定紧内集、避开 $E$ 的任一固定紧内集，均按充分细格距理解，就同时有下列两项。

* $F$ 上物理酉及伴随可在该实区域中强实现于任一有限向量表。先对紧内片实现，再按[内生成酉的共同实现](../comparison/tilted.md#物理读数的支撑)逼近。
* 实区域中任一有界列的单次压缩都在 $\mathcal R(F)$。只须对 $E$ 的紧内酉及伴随用上一项的反侧版本，故压缩与整座 $\mathcal R(E)$ 对易。

第二项允许原格在极远处多出支撑。两项对 $E$ 也都成立。没有要求单次压缩在同一区域中保持乘法。

## 切开任意有限条直线

对任意平面开集 $O$ 及有限条直线的并 $\Gamma$，
$$
                       \boxed{\quad
                      \mathcal R(O\setminus\Gamma)=\mathcal R(O).
                             \quad}                                 \tag{3}
$$
因此可独立移动的两片即使重新贴合，原直缝上也不必另添代数。证明只须对一条线和与它垂直横截的矩形 $F$ 处理，线可过矩形中线。在正距处固定一只小开盒 $G$。令 $F_h$ 是删去线两侧各宽 $h$ 的直缝后的两个开矩形之并。由[固定端点的开缝 (3)](../guard/slit.md#固定端点的混合熵差)取 $D=F$，$P=G$，$X=\Pi\setminus(F\cup G)$，用纯性，
$$
      \lim_{h\downarrow0}\limsup_{N\to\infty}
                 \big\langle I_N(F:G)-I_N(F_h:G)\big\rangle=0 .
$$
此处尖括号同该页指共同转角与格胞相位平均。对每个固定 $h$，两项都按[正离曲边区域 (1)](arc.md#结论)趋于各自的物理量，与放置无关。故夹在二者之间的 $I(\mathcal R(F\setminus\Gamma):\mathcal R(G))$ 等于 $I(\mathcal R(F):\mathcal R(G))$。由 (1) 得到所需等号。在任意开集上，直线上的每点可用这种紧内矩形覆盖，线外点可直接用避开直线的小盒。由[开覆盖的可加性](../armmotion/boost.md#水平投影与物理网)即得单线结论。再将剩余开集依次切开其它直线，得 (3)。对有限条线段也由夹逼成立。

特别地，若 $F$ 的边界为有限折线，则 $\mathcal R(F)$ 是因子。确实 (3) 使 $\mathcal R(F)\vee\mathcal R(E)=\mathcal R(\mathbb R^2)$。令整平面代数为 $\mathcal A$，则对任一 $t$，$\operatorname{Ad}U(t,0)$ 保持 $\mathcal A$。对 $B\in\mathcal A'$ 与任一 $A\in\mathcal A$，
$$
      \langle B^*\Omega,U(t,0)A\Omega\rangle
              =\langle A^*\Omega,U(-t,0)B\Omega\rangle .
$$
左侧谱在非负半轴，右侧谱在非正半轴，故同为常数。用[物理零能真空唯一](../modular/reset.md#真空生成的部分)及真空循环性，$B^*\Omega$ 只能是真空的倍数。$\Omega$ 对 $\mathcal A'$ 分离，故 $B$ 为标量。这样即由局域性得因子结论。这一推论只用边界可由有限直线覆盖，未以 (2) 单独推断一般曲边区域的中心平凡。
