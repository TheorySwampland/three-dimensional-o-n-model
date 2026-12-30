# 垂直场同比缩放时的圆周上尾

研究推导，待复核。设 $(X,Y)$ 在单位圆周上均匀，给定 $a\ge0$，将概率乘 $e^{paY}$ 后归一化，$p>0$。记 $R=p|X|$。则 $R$ 的分布随 $p$ 按危险率序增加。具体地，设 $S_t(x)$ 是 $t=p^2$ 时的未归一化上尾，下文给出所用常数的选择。对 $0<t<T$，
$$
                     S_T(x)/S_t(x)\quad
                    \text{在 } 0\le x<\sqrt t\text{ 上不减}.         \tag{1}
$$
这里垂直场为 $pa$，与[全图变温时的上尾](../../../ising-to-o-n/work/phase-diagram/signal.md#二上尾比与任意非降乘子)所用的 $p^2a$ 不同。由 (1) 可在[双流置换](tangle.md#删去已知分支)中对 $N=2$ 也允许任意实垂直场。

## 上尾的导数

取 $0<x<\sqrt t$，记 $Y_*=\sqrt{t-x^2}$。取未归一化密度
$$
 W_t(x)=\frac{\cosh(aY_*)}{Y_*},\qquad
 S_t(x)=\int_x^{\sqrt t} W_t(v)\,dv
       =\int_0^{Y_*}\frac{\cosh(ay)}{\sqrt{t-y^2}}\,dy .
$$
这就是对 $R$ 的密度，忽略与 $x$ 无关的因子。对第二个积分求导，再对 $y/\sqrt{t-y^2}$ 分部积分，得
$$
     2t\partial_t S_t(x)=\frac{x}{Y_*}\cosh(aY_*)
             + a\int_0^{Y_*}\frac{y\sinh(ay)}{\sqrt{t-y^2}}\,dy.
$$
另一方面
$$
      2t\partial_t\log W_t(x)
             =\frac{t}{Y_*^2}\big[aY_*\tanh(aY_*)-1\big].
$$
置 $A=t/Y_*^2>1$，$b=aY_*$。为证危险率 $W_t(x)/S_t(x)$ 随 $t$ 不增，只需
$$
   \sqrt{A-1}\cosh b+
      b\int_0^1\frac{z\sinh(bz)}{\sqrt{A-z^2}}\,dz
       \ \ge\ A(b\tanh b-1)
              \int_0^1\frac{\cosh(bz)}{\sqrt{A-z^2}}\,dz .
$$
对 $\sqrt{A-z^2}\cosh(bz)$ 积分其导数，代入首项。这等价于
$$
  \sqrt A+
   \int_0^1\frac{(A-z)\cosh(bz)+bz(1-z)\sinh(bz)}
                   {\sqrt{A-z^2}}\,dz
        \ \ge\ bA\int_0^1
                 \frac{\sinh(b(1-z))}{\cosh b\sqrt{A-z^2}}\,dz .       \tag{2}
$$
因
$$
     \frac{1}{\sqrt{A-z^2}}
        =\frac1{\sqrt A}+
         \frac{1-\sqrt{1-z^2/A}}{\sqrt{A-z^2}}
        \le \frac1{\sqrt A}+\frac{z^2}{\sqrt{A-z^2}},
$$
右端由第一部分给出的贡献是 $\sqrt A(1-1/\cosh b)$。第二部分在分母 $\sqrt{A-z^2}$ 前的系数满足
$$
    bAz^2\frac{\sinh(b(1-z))}{\cosh b}
        \le A(1-z)\frac{(bz)^2}{\cosh(bz)}
        \le (A-z)\cosh(bz).
$$
第一步用 $\sinh u\le u\cosh u$ 及 $\cosh b\ge\cosh(b(1-z))\cosh(bz)$，第二步用 $\cosh u\ge u$。故 (2) 成立。对 $x$ 积分危险率比较并连续到零即得 (1)。

## 任意分量数

对于 $N\ge3$，也可将未归一化密度写成
$$
    (t-x^2)^{(N-3)/2}\Phi_{N-1}(a\sqrt{t-x^2}),
      \qquad \Phi_k(u)=\int_{S^{k-1}}e^{u z_1}\,d\sigma(z).
$$
此时甚至有似然比序。$y\mapsto\log\Phi_k(a\sqrt y)$ 凹，由[上尾得分证明](../../../ising-to-o-n/work/phase-diagram/signal.md#得分至多先降后升)中的 $R_k$ 不增即得。故整个密度是 $t-x^2$ 的对数凹函数，在两支撑的公共部分上，大参数对小参数的比值随 $x$ 不减，大参数的支撑又更长。

因此所有 $N\ge2$ 都允许将两个分布同时乘任意有界非负非降连续函数，再归一化后保持随机序，证明见[上尾比与任意非降乘子](../../../ising-to-o-n/work/phase-diagram/signal.md#二上尾比与任意非降乘子)。这正是标量图随机删去配对后所需的单点序。
