# 横向行的重叠与任意分量数的全尺度增益

研究推导，待复核。固定三维最近邻各向同性铁磁，$N\ge3$，$\beta\in\mathcal D_N$。记 $G$ 是零场偶周期局部极限中的点积，$X_R=\sum_{|x|_\infty\le R} G(x)$。则
$$
      \boxed{\qquad
         X_R\ge c R\sqrt{\frac{\log R}{\log\log R}}
                    \qquad (R\ge4).
            \qquad}                                               \tag{1}
$$
$N=3,4$ 可去掉分母中的 $\log\log R$，见[逐条开路的相消 (2)](slice.md)。与[无界尺度列上的幂增益](tube.md)不同，(1) 在每个半径成立。较高分量不需要比较同点对的带场和无场两核的大小。

## 正场尺度

沿用[逐条开路的相消](slice.md)的正场记号，$h>0$，$T(x)=\langle Y_oY_x\rangle_h$，$\chi=M/h=\sum_x T(x)$。对任意 $N\ge3$ 有
$$
            \xi_2^2:=\frac1\chi\sum_x |x|_\infty^2 T(x)
                           \le C\frac{\chi^2}{\log\chi}
                           \qquad (\chi\ge 2).                     \tag{2}
$$
确实，[三角形的三条路 (1)](../anisotropy/null.md)使[两次标记 (4)](slice.md#两个转动的差)对 $N\ge4$ 同样成立。该文从逐路代价差至[窗口求和 (7)](slice.md#各窗口的总和)只须这一估计、完全横向四腿上界和齐次层反射，故得 (2)。正场总质量的紧性也可直接从下面的切面证明。

横向核可以在**同一正场**中按任意割 $U$ 用
$$
      T(a-b)\le C_0
             \sum_{i\in U,j\notin U,\ i\sim j} T(a-i)T(j-b),
                   \qquad a\in U,\ b\notin U.                     \tag{3}
$$
先在偶周期盒，$Y$ 的标记路不能使用场腿。首次出边取下，按[完全横向的四腿比较 (4)](stiff.md#正场下的两类路径)上估两种交叉配对。相邻端可移动一步，证明同[邻点移动 (3)](../../../ising-to-o-n/work/continuity/cut.md#邻点移动)，给定其余投影后 $Y$ 符号仍为无场 Ising，单点条件密度在 $h\le1$ 上有统一下界。这给 (3)，也可在固定割上取全格极限。

固定 $h\in(0,1]$ 时，周期盒上 $\sum T\le1/h$，故在固定的充分长半径区间内，总能选到一壳使 (3) 的行和系数小于 $1/2$。反复移动中心，得到关于周期距离的指数尾，一致于充分大的体积。这保证固定场下总和及二次矩的收敛，亦可将以下重叠和送至全格。对 $h$ 在正紧区间时估计仍然统一。

## 取零场和正场的几何平均

无磁化时取[半圆插值 (4)](../../../ising-to-o-n/work/ising-ii/semicircle.md#两个不同背景的点态比较)，在偶周期盒的背景分别置零和齐次 $h$，除以 $h$ 并过极限，得
$$
                      \chi\le N^{-1/2}\sum_x\sqrt{G(x)T(x)} .        \tag{4}
$$
正场的指数尾保证可以送盒。在此及下文，已有序的情形无需 (4)，因为 $X_R\gtrsim R^3$ 已给出 (1)。

取
$$
      d=\left\lceil A\chi(\log\chi)^{-1/3}\right\rceil
$$
及充分大的固定 $A$。由 (2)，在 $d/2$ 至 $d-1$ 的某一立方壳上，(3) 中的系数和至多为
$$
                      C\chi\xi_2^2/d^3\le 1/2 .
$$
这里每点至多有六条出边。对目标在 $Q_{(k+1)d}$ 外的全部点求和，每次出边移动后的剩余距离仍大于 $kd$，故
$$
    \sum_{|x|_\infty>kd} T(x)
          \le C\,2^{-k}\chi\,\xi_2^2/d^2
                           \qquad (k\ge1).                         \tag{5}
$$
首步只对 $Q_d$ 外使用二次矩。于是任意 $1\le R\le d$ 都有
$$
      \sum_x\left(1+\frac{|x|_\infty^2}{R^2}\right)
                    2^{|x|_\infty/(2d)} T(x)
                         \le C\chi(1+\xi_2^2/R^2).                 \tag{6}
$$

另一方面，用零场[滑动红外界](../../../ising-to-o-n/work/infrared/sharpness/extension.md#去掉绝对可和性条件) $X_l/l^2\le C X_R/R^2$，$l\ge R$。该证明只用格轴和面对角反射正性、二点非负和趋零，故对这里的无磁化平移不变态成立，参见[任意分量的端点构造](../../../ising-to-o-n/work/continuity/endpoint.md)。按 $R,2R,4R,\ldots$ 分壳得
$$
     \sum_x\left(1+\frac{|x|_\infty^2}{R^2}\right)^{-1}
                     2^{-|x|_\infty/(2d)}G(x)
                           \le C X_R (1+\log(d/R)).                \tag{7}
$$
在 (4) 应用 (6) 和 (7) 的加权 Cauchy 时，可把二次权的长度换成任意 $R_0\le R$。此时 (7) 变为
$$
                     C X_R[1+(R_0/R)^2(1+\log(d/R))].
$$
事实上 $Q_R$ 内直接用一，外面每个壳均多得 $(R_0/R)^2$。因而只要 $\xi_2\le R$，
$$
               \chi\le C X_R
                 \left[1+\frac{\xi_2^2}{R^2}(1+\log(d/R))\right].   \tag{8}
$$
可取 $R_0=\xi_2$，式 (6) 对所有 $R_0>0$ 的证明相同。

最后任给充分大的 $R$，取 $h$ 使 $\chi=R\sqrt{\log R/\log\log R}$。这是可行的，由正场压强的解析性及[弱场下界](average.md)。由 (2)，$\xi_2/R\le C/\sqrt{\log\log R}$，而 $d/R$ 趋于无穷且 $\log(d/R)\le C\log\log R$。于是 (8) 给出 (1)，余下有界半径可改小常数。特别，(1) 没有先假定零场二点在所有大距离按某个幂次衰减。
