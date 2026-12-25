# 两个相邻整层的加性投影余项

**研究推导，待复核。** 取[单台阶上的原态](../reconnect/stair.md#结论)，用 $x,y,z$ 为三个坐标，$N\ge3$ 为任意固定有限整数。令 $X_j$ 为 $x=j$ 整层的自旋，$U,V,Z$ 分别为三方向单位平移。令 $D$ 为 $L^2(X_0)+L^2(X_1)$ 的闭包，$P_D$ 为正交投影。

## 切向平移不反号

若 $F$ 只读 $x=0,1$ 及 $0\le y\le l$、任意 $z$ 上的自旋，令 $K=(I-P_D)F$。记 $\rho_K$ 为其 $y,z$ 联合平移谱，横频率用 $(p,t)$ 表示。对整数 $n\ge\max(1,l)$、$|m|\le B n$ 及 $0<\delta<1/4$，有
$$
 \boxed{\quad
   \rho_K\{|1+e^{\mathrm i (n p+m t)}|<\delta\}
                     \le C_B\delta\,\|K\|_2^2 .
          \quad}                                                     \tag{1}
$$
特别 $\|K+V^n Z^m K\|_2\ge c_B\|K\|_2$。不需要控制 $F$ 与 $K$ 的范数比。这里 $K$ 未必只读 $0\le y\le l$，证明利用下述恒等式。$m=0$ 时只需两个格轴转移的正性与整层 Markov 性，用不到谱锥。

## 用整条第一轴取出余项

令 $\Theta$ 为 $x\mapsto1-x$ 的反射，将 $F$ 分成 $F_\sigma$，满足 $\Theta F_\sigma=\sigma F_\sigma$，$\sigma=\pm1$。$D$ 对反射和切向平移均不变，故 $K_\sigma=(I-P_D)F_\sigma$ 的两份切向谱相加恰为 $\rho_K$。

记
$$
           A_{L,\sigma}=L^{-1/2}\sum_{j=0}^{L-1}(-\sigma U)^j .
$$
对任何有界 Borel 乘子 $M=M(V,Z)$，
$$
 \boxed{\quad
    \lim_{L\to\infty}\|M A_{L,\sigma} F_\sigma\|_2^2
                                  =\|M K_\sigma\|_2^2 .
         \quad}                                                      \tag{2}
$$

事实上 $M K_\sigma$ 给定 $X_0$ 或 $X_1$ 时均值为零。由[整层 Markov 性](../cascade/markov.md#结论)，它与每个非零 $x$ 平移正交，因此 (2) 中的 $F_\sigma$ 换成 $K_\sigma$ 后逐个 $L$ 等号成立。

$P_D F_\sigma$ 是 $h+\sigma U h$ 的极限，其中 $h\in L^2(X_0)$，由任取近似再取反射奇偶部分可知。对这类和式，$A_{L,\sigma}$ 的输出正是 $L^{-1/2}(I-(-\sigma U)^L)h$，从而固定 $h$ 时趋于零。此外令 $P$ 是 $x$ 方向的无负谱可逆 Markov 转移，这里可逆指满足细致平衡。则
$$
 \|A_{L,\sigma}(h+\sigma U h)\|_2^2
  =\tfrac2L\langle h,(I-(-\sigma P)^L)h\rangle
  \le 2\langle h,(I+\sigma P)h\rangle=\|h+\sigma U h\|_2^2 .
$$
不等式只用 $1-t^L\le L(1-t)$，$-1\le t\le1$。故在闭包上仍趋于零，得到 (2)。

## 任意第二轴带上的频带估计

因此只需对 $G=A_{L,\sigma}F_\sigma$ 证明 (1)。它与原 $F$ 同样只读 $0\le y\le l$。对这条带上的任一 $G$，用 $y$ 方向的整层 Markov 性，将 $G$ 分别投影到两端的 $y$ 层，得到范数至多 $\|G\|_2$ 的两个向量。由 $y$ 方向转移与 $z$ 平移的联合谱，对于 $j\ge1$，
$$
 \langle G,(V^n Z^m)^j G\rangle
       =\int \lambda^{jn-l} e^{\mathrm i jmt}\,d\nu(\lambda,t),
   \qquad \|\nu\|_{\rm TV}\le \|G\|_2^2,\quad
   0\le\lambda\le e^{-c|t|}.
$$
这里 $t\in(-\pi,\pi]$，$0^0=1$，最后一步是[谱锥](../../ward/flux/cone.md#联合谱的下界)，在此原态上的使用同[矩阵谱](../reconnect/frequency.md#奇偶两份长距离谱)。$m=0$ 时改用 $0\le\lambda\le1$ 即可。

将 $V^n Z^m$ 的 $G$ 谱用半径 $0<a<1$ 的 Poisson 核作卷积，所得密度在角度 $\theta$ 等于
$$
     \|G\|_2^2+
       2\operatorname{Re}\int
        \frac{\lambda^{n-l}a e^{\mathrm i(mt-\theta)}}
             {1-a\lambda^n e^{\mathrm i(mt-\theta)}}\,d\nu .
$$
在 $|1+e^{\mathrm i\theta}|<\delta$ 上，若 $|mt|\le1$，则分母模至少为一。否则 $B>0$ 且 $\lambda^n\le e^{-c/B}$。两种情况的密度都至多 $C_B\|G\|_2^2$。令 $a$ 趋于一，在开弧取弱极限下界即得 (1)。

## 第一轴反射偶部

对 $K_+$，可进一步在所有第二轴频率上取一致上界。给 $z$ 方向任意有界 Borel 乘子 $M(Z)$，令 $H=M(Z)K_+$。则
$$
   |\langle H,V^n Z^m H\rangle|
       \le e^{-c'(n-l)}\|H\|_2^2,\qquad n\ge l,\quad m\in\mathbb Z.
                                                                    \tag{3}
$$
因此其第二轴边缘谱在所有频率上有密度上界 $C(l+1)\|H\|_2^2$。确实，在 (2) 中先用 $M(Z)$，再以 $x$ 平移的 $|u|\ge\pi/2$ 谱投影作用到 $A_{L,+}F_+$。这不改变极限，因为 $|u|<\pi/2$ 上 $A_{L,+}$ 的乘子一致为 $O(L^{-1/2})$。投影保持 $y$ 带支撑，且两端的 $y$ 层投影与 $x$ 平移对易。由谱锥，此时 $\lambda\le e^{-c\pi/2}$。故投影后的平均读数满足 (3)，用 (2) 的极化即可取极限。

对于 $K_-$，(2) 取出的是第一轴的零频率。此处未证明其第二轴低频 $|p|<1/n$ 质量与总量之比能一致趋零。对多个台阶上的和，各个余项之间允许预先改变符号，故单个余项的 (1) 还没有给出相应的反号间隙。
