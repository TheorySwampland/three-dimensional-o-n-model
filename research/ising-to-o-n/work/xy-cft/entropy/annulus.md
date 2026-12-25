# 窄方环与圆环的整外部信息

取[平面平方根态](../../ising-ii/plane.md)，假设[热迹条件和自由内区收敛](../../ising-ii/thermal.md)。对任意固定格点平移，$D_r$ 表示半径 $r$ 的开圆盘的格点，两个同心圆盘使用共同平移。$E(A,B)=S(A)+S(B)-S(B\setminus A)$ 是 $A$ 对 $B$ 的整个纯化外部的互信息。置

$$
 U_m=\sum_{l\ge0}2^{-l}K_{2^l m}
$$

其中 $K_m$ 如[单调阶梯 (2)](turn.md)。由该页求和界，对 $m=2^j$ 有

$$
 \sum_{j=0}^{n-1} U_{2^j}\le C n,\qquad U_{2^j}\le C(1+j).
 \tag{1}
$$

## 结论

对一切 $r>0$、$w\ge16$，令 $m$ 为不超过 $w/8$ 的最大二进数，则

$$
 \boxed{\qquad E(D_r,D_{r+w})\le C(1+r/w)U_m .\qquad} \tag{2}
$$

特别地，

$$
 \sum_{j=4}^{n}\ \sup_{r>0,\,2^j\le w<2^{j+1},\,\text{圆心任意}}
     \frac{E(D_r,D_{r+w})}{1+r/w}\le C n . \tag{3}
$$

以前的[尺度平均](../../ising-ii/rate.md)要求外内半径比严格大于 $\sqrt 2$。这里宽度可以远小于半径。和 [Ising II 的圆环比较](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Entropy/SweepUpper.lean)相比，尚缺逐尺度的常数界。临界 XY 还缺热迹条件。

## 方环上隔一个留一个核心

设 $B$ 为边长 $n$ 的方形，$A$ 到四边各留至少 $m$ 列或行，先设 $2\le m\le n/4$。以下用[长条切口](../../ising-ii/rate.md)中的符号和公式。把 $N$ 个这样的方形 $B_i$ 无缝排成宽 $X=Nn$、高 $n$ 的长矩形 $B_X$，$N$ 偶。只在奇数位置放核心 $A_i$，偶数位置取 $A_i=\varnothing$，令 $M_i=B_i\setminus A_i$，$V=\bigcup_i A_i$，总相关熵记作 $\operatorname{TC}$。同页 (6) 原样展开给出

$$
 \frac N2 E(A,B)= E(V,B_X)+\operatorname{TC}(A_i)
               +\operatorname{TC}(B_i)-\operatorname{TC}(M_i). \tag{4}
$$

* 令 $V_X$ 为 $B_X$ 去掉上下各宽 $m$ 后的整长条。由单调性 $E(V,B_X)\le E(V_X,B_X)$。上下两条的互信息可先把各条向外伸至宽 $n$，彼此间隔仍在 $[n/2,n]$，由同页 (4)，除以 $X$ 后的上极限至多 $C/n$。故
  $$
   \limsup_{N\to\infty}E(V,B_X)/X
      \le s(n-2m)+s(n)-2s(m)+C/n\le C'/m.
  $$
  最后一步用[轴向条带率](../../ising-ii/area.md)。
* 因为空了偶数核心，奇数核心可各自放大到整个 $B_i$，间隔仍有 $n$。同页 (3) 得 $\operatorname{TC}(A_i)\le C N$，常数不依赖 $n/m$。
* $\operatorname{TC}(B_i)/N\to S(n,n)-n s(n)$。对每个 $M_i$ 都保留左右宽 $m$ 的两竖条，空核心也这样做。两竖条之内的互信息至多为常数，理由同上下两条，放大后用[两分离量子块](../../ising-ii/thermal.md)。同页 (7) 给出
  $$
   \liminf_{N\to\infty}\operatorname{TC}(M_i)/N\ge 2S(m,n)-S(2m,n)-C.
  $$

代回 (4)，沿用[矩形缺额](corner.md)的 $g$，有

$$
 \begin{aligned}
 E(A,B)/2
 &\le Cn/m+2g(m,n)-g(n)-g(2m,n)+n[s_*-s(n)]\\
 &\le C'n/m+2[g(m)-g(n)] .
 \end{aligned}
$$

第二行使用 $g(m,n)\le g(m)+Cn/m$、$g(2m,n)\ge g(n)-C$。取 $2^k m\le n<2^{k+1}m$，则 $g(2^{k+1}m)\le g(n)+C$。所以

$$
 E(A,B)\le Cn/m+C\sum_{l=0}^k B_{2^l m}
          \le C'(n/m)U_m . \tag{5}
$$

这里 $B_m$ 是[矩形的共同误差](corner.md)，并非上面的第 $m$ 个方形。若可用的间隔大于 $n/4$，也可直接取其中较小的一段。

## 从外圆盘到外接方形

取边长 $n=\lceil2r\rceil+4m$ 的同心方形 $Q$，边界取半开以使任意圆心都恰有 $n$ 行和 $n$ 列。它和 $D_r$ 之间每边至少留出 $m$ 行或列。方形半边长记为 $R$，则 $r+2m\le R<r+2m+1$。因 $n\ge4m$，(5) 给出

$$
 E(D_r,Q)\le C(1+r/m) U_m. \tag{6}
$$

不必把 $Q$ 包进原外圆盘。将 $Q$ 沿两轴分成四个象限。在每个象限从方形外角起，平行于两轴向内作边长 $a=2^l m$ 的方格，碰到轴时截断。取所有与 $D_{r+4a}$ 的平面开圆盘相交的格胞，四个象限合并，取格点得 $P_a$。在网格线上按一致的半开约定分配，是否相交也可对闭胞判断。由二进嵌套，

$$
 D_r\subset P_m\subset P_{2m}\subset\cdots\subset Q,\qquad
 P_m\subset D_{r+w},
$$

其中最后一步用 $4m+\sqrt2m<w$。当 $a\ge r+2m$ 时已得整个 $Q$。

在第一象限，$P_a$ 向西、向南封闭，即填入某胞时同时填入它向两轴方向的坐标矩形。各象限相同。未填胞是完整的 $a\times a$ 方块，并且不触中心轴。更具体地，若有一点到任一轴距离不超过 $a$，其到圆心距离至多 $R+a<r+4a$，故该胞必已填。于是未填胞内侧的相邻格都可按同一完整网格读取，即使在象限的最外层，向外越界的格始终为空。

将 $P_a$ 补到 $P_{2a}$ 时，在每个象限按向内坐标偏序，先加最靠两轴的可加胞，再继续向外。每个新胞在三乘三邻域内符合[拐角的条件](turn.md)。该邻域也不与 $D_r$ 相交，因为新胞原先不交 $D_{r+4a}$，一圈邻格到新胞的距离至多 $\sqrt2 a$。由该页 (4)，每次所付的 $E$ 差至多 $C K_a$。

新胞全都在半径从 $r+4a$ 到 $r+(8+2\sqrt2)a$ 的环带中。按面积计至多 $C(1+r/a)$ 个。在尚需添加时 $a<r+2m$，故这个数也至多 $C'(r+m)/a$。求和得

$$
 \begin{aligned}
 E(D_r,D_{r+w})
 &\le E(D_r,P_m)\\
 &\le E(D_r,Q)+C\sum_{l\ge0}\frac{r+m}{2^l m}K_{2^l m}
 \le C'(1+r/w)U_m.
 \end{aligned}
$$

由此得 (2)、(3)。选择随尺度增大的格胞是为了只按边界长度付费。若从头到尾只用边长 $m$，同一角移动会按面积付费。

## 直条带的推论

固定宽度 $w$，再使 $r\to\infty$。[圆周薄带的极限](../../ising-ii/disk.md)和 (2) 立即给出 $\bar\sigma-\bar\sigma(w)\le C U_m/w$。此推论是方向平均的，另有[阶梯平移](stair.md)在宽度和方向的上确界下给出对数时间平均。两种推导都没有使用任意先前钉扎后的协方差比较。
