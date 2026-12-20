# 转动一个端点时总磁矩的均值与方差

## 结论

取整数 $N\ge3$，任意有限铁磁球面内图。给定两个固定单位方向 $e,f$，在各点加场 $A_i e+B_i f$，其中 $A_i,B_i\ge0$。写 $t=e\cdot f$，对内点的非负加权总磁矩 $S$ 记
$$
       M=\langle S\rangle=x(t)e+y(t)f,\qquad
       L(t)=\sqrt{\langle |S|^2\rangle-|M|^2}.
$$
若 $S$ 不恒零，则 $L>0$。撇号表示对 $t$ 微分。有
$$
 \boxed{\quad
   x'^2+y'^2+2t x'y'+ L'^2
               \le \min\{-2x y',-2y x'\},\qquad -1<t<1.
 \quad}                                                               \tag{1}
$$
特别地，固定 $e$，让 $f$ 在所在平面以单位角速度转动，夹角为 $\theta$。则
$$
       \left|\partial_\theta M\right|^2+
       \left|\partial_\theta L\right|^2\le y^2 .                       \tag{2}
$$
换固定 $f$ 时用 $x^2$。这给[条件均值导数比较](angle.md#两个方向的均值)增加了一项，控制条件协方差迹的平方根。该项无需内部自旋条件独立。

## 证明

添一个[总磁矩的二次探针](shift.md)，其变量取时间坐标 $a$ 和空间向量 $b$，即用乘子
$$
            (S_0-\mathrm i a)^2+(S'+b)\cdot(S'+b).
$$
对内图采用[实极点代入](pole-angle.md#实极点上的-lorentz-锥)，取 $Z$ 为时间轴，$X,Y$ 为两个空间轴，
$$
          e=X+z(Y+\mathrm i Z),\qquad f=-X+Y-\mathrm i Z,\qquad
                       z=(1+t)/2.
$$
沿 $-t$ 是未来闭锥方向。因正交对称和球面矩配对，均值在该代入上仍为 $x(t)e+y(t)f$，其双线性平方不变，迹方差仍为 $L^2$。在实变换坐标下，均值的时间、空间分量分别是
$$
                  c=y-zx,\qquad d=(x-y,zx+y,0,\ldots).
$$
固定任一实 $b$。含探针的未归一化角积分在 $-t,a$ 上实稳定，即在二者同时取上半平面时无零点。这由[移动后的积分](shift.md#证明)沿闭锥方向特化并用 Hurwitz 得到，不恒零由实角下配分正及 $a^2$ 的系数可见。它对 $a$ 的表达式为
$$
          K(t)\left[L(t)^2+|b+d(t)|^2-(a+c(t))^2\right],
$$
$K$ 是原角权。实 $-1<t<1$ 时两个根
$$
                        a_\pm(t)=-c(t)\pm\sqrt{L^2+|b+d|^2}
$$
都随 $t$ 不减。确实，若有一个在某处导数严格负，把 $t$ 稍移入下半平面，沿该简单根的解析延拓便在上半平面产生零点，矛盾。

故对所有 $b$ 都有
$$
        -c'\ge\frac{|L L'+(b+d)\cdot d'|}{\sqrt{L^2+|b+d|^2}} .
$$
取右端上确界恰为 $\sqrt{L'^2+|d'|^2}$。代入 $c,d$ 整理，即得 (1) 中的第一项上界。交换 $e,f$ 得另一项。展开 $M$ 的角导数得到 (2)。

## 对正角的进一步形式

由[实极点分解](pole-angle.md#实极点上的-lorentz-锥)，$x,y$ 分别由正的 $1/(t+\rho)$ 混合逼近，$\rho\ge1$。所以 $-(1+t)x'\le x$、$-(1+t)y'\le y$。于是
$$
        |L'|^2\le\frac{2xy}{1+t},\qquad
        |\partial_\theta L|^2\le2(1-t)xy .
$$
另一方面，仅由 (1) 及 (2) 就有
$|\partial_\theta L|\le\min(x,y)$。这些都是绝对值估计，没有给出方差对夹角的单调性。
