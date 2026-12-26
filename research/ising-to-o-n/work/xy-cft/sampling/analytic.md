# 连续时间中按移动次数展开的整个函数

**条件定理，研究推导待复核。** 接[弱行的生成函数](energy.md)及[真实高斯桥](../exit/bridge.md)。本页直接在连续时间作计算，无须对增长次数取弱行极限。外幂上的协方差乘复参数 $z$。在 $\Re z\le1/2$ 可由加权外微分的平方恒等式控制四形式的二阶范数。在少掉一个固定余量后还可把第一次溢出写成三形式的整个函数。若不共形，某一指定末端配对必须在这一半平面内以**指数精度**逼近带有一枚单极点的函数。

## 数据、微分和配对

在[可改整胞的三形式 (1)](../pulse/gaussian.md#结论)上取给定设计和半径 $l$。假设 W，使用该文上游的[有限光滑磁窗](window.md)。令 $S$ 为高端真实信号，$n=O(l^3)$ 为实维数。为使整个函数的存在无尾部条件，先将 $S$ 乘一枚光滑径向截断，在 $|S|\le l^4$ 时等于一，在 $|S|\ge2l^4$ 时等于零。仍写 $S$ 表截后的信号。截断也随磁窗共同作平移微分。

以 $\omega$ 表上述三形式。$B_t$ 是 $n$ 维独立标准布朗运动，
$$
 Y_t=tS+B_t,\quad \mu_t=\mathcal L(Y_t),\quad
 m_t(y)=E[S\mid Y_t=y],\quad C_t(y)=\operatorname{Cov}(S\mid Y_t=y).
$$
$t\in(0,1]$。记 $C_t^{[k]}$ 为 $C_t$ 分别作用到第 $1,\ldots,k$ 槽的**和**，作用在欧氏 $k$ 形式上。记
$$
 \begin{aligned}
     g_t&=y/t-m_t,\qquad H_t=d_{\mu_t}^*=-\operatorname{div}+\iota_{g_t},\\
     P_t&=\tfrac12\Delta_{\rm flat}-(y/t)\cdot\nabla,\qquad
                           L=\partial_t-P_t .
 \end{aligned}
$$
$\operatorname{div}=\sum_i\iota_{e_i}\partial_i$。所有密度、形式均以欧氏外积基计算。下文与固定实形式的配对对复参数线性。

定义三形式密度 $a_t$，使任意紧支光滑测试三形式 $F$ 满足
$$
                \langle a_t,F\rangle_{\mu_t}
                         =\tau E_B[(Y_t^*F)_0(e_1,e_2,e_3)] .
$$
右侧拉回指共同平移，$\tau$ 取[三阶伸缩常数项](../separated/sensor-cycle.md#平移与三次交错)的一个固定实分量。由平移导数消去相应准确形式，$H_t a_t=0$。若磁场不共形，可取设计及分量使
$$
    b_*=\langle a_1,\omega\rangle_{\mu_1},\qquad
    |b_*|\ge c_*,\qquad
    \|\omega\|_{2,\mu_1}\le C l^C,\qquad
                              \|d\omega\|_{2,\mu_1}\le e^{-c l}.
                                                                    \tag{1}
$$
事实上原信号的每个坐标及平移导数有固定的次高斯上界。发生截断的概率为 $O(e^{-c l^5})$。用该文的全空间导数界及[平移弱矩](../hodge/band.md#两端都用弱矩)估计截断前后的差，只付固定幂及例外概率的固定正幂。

## 两个演化恒等式

首先有
$$
        L a_t=C_t^{[3]} a_t+H_t d a_t,\qquad
        (L-C_t^{[k-1]})H_t=H_t(L-C_t^{[k]}).                        \tag{2}
$$
为证首式，令 $V$ 为信号平移的三枚速度的外积。给定 $Y_t=y$，设
$$
      h(y,t)=E\exp(y\cdot S-t|S|^2/2).
$$
则 $m=\nabla\log h$，$C=\nabla^2\log h$，且
$$
              a_t(y)=t^3\frac{\tau[V\exp(y\cdot S-t|S|^2/2)]}
                                      {h(y,t)} .
$$
分子中 $V$ 与平移方向相配，$\tau$ 在真场上作用。截断后对每个固定 $l$ 可交换有限阶微分。分子及分母都解后退热方程，因此
$\partial_t a_t=3a_t/t-\Delta_{\rm flat}a_t/2-m_t\cdot\nabla a_t$。另一方面逐坐标展开给
$$
        H_t d+d H_t=-\Delta_{\rm flat}+g_t\cdot\nabla+
                                             k/t-C_t^{[k]}.        \tag{3}
$$
取 $k=3$ 并用 $H_t a_t=0$ 得 (2) 首式。

对第二式，给定任意紧支测试，$P_t$ 是沿真实报告增加时有号密度相对于 $\mu_t$ 的演化。具体地，
$$
 \frac d{dt}\langle u,F\rangle_{\mu_t}
   =\langle Lu,F\rangle_{\mu_t}
       +\langle u,(\partial_t+\tfrac12\Delta_{\rm flat}
                                      +m_t\cdot\nabla)F\rangle_{\mu_t}.
$$
这由 $\partial_t\mu_t=\Delta_{\rm flat}\mu_t/2-
\operatorname{div}_{\rm vec}(m_t\mu_t)$，$\nabla\log\mu_t=-g_t$ 直接得到，此处 $\operatorname{div}_{\rm vec}$ 是向量散度。测试一侧给 $k$ 形式的算子再加 $C^{[k]}$，正是将 $m\cdot\nabla$ 改为 Lie 导数，和 $d$ 交换。对 $\langle H_t u,F\rangle=\langle u,dF\rangle$ 微分，得到 (2) 末式。

对任意固定阶 $j$ 有
$$
                      \|\nabla^j a_t\|_{2,\mu_t}\le C_j l^{C_j}t^3.
                                                                    \tag{4}
$$
把商微分展开，分母各阶对数导数只需 $S$ 的有界性。对分子任一分量与二阶单位测试，先按密度消掉分母，再用平移弱矩和 Hölder，$V$ 与截后信号都只付固定幂。坐标数及导数分量数亦为固定幂。每个固定 $l$ 时这些函数在 $y$ 上至多指数增长，$C,m$ 及其各固定阶导数处处有 $l$ 的多项式上界。

## 记录移动次数

令 $B_t(z)$ 为四形式，$D_t(z)$ 为三形式，以下方程均取从零初值的积分解。此处四形式的字母 $B_t(z)$ 有参数，与前面的布朗运动区分。
$$
 \begin{aligned}
     L B_t(z)&=z C_t^{[4]} B_t(z)+d a_t,\\
     L D_t(z)&=z C_t^{[3]} D_t(z)+C_t^{[3]}a_t
                                   +[H_t,C_t] B_t(z),\\
     [H_t,C_t]&=H_t C_t^{[4]}-C_t^{[3]}H_t .
 \end{aligned}                                                       \tag{5}
$$
解满足
$$
               \boxed{\quad (1-z)D_t(z)=a_t-H_t B_t(z).\quad}         \tag{6}
$$
确实由 (2)，将 $L-zC^{[3]}$ 作用到右边，得到 $(1-z)(C^{[3]}a+[H,C]B)$。这一步的 $H C^{[4]}$ 作用在整个乘积上。由相同初值及唯一性得 (6)，包括 $z=1$，这里没有先除以 $1-z$ 来定义 $D$。

明确积分解。对 $0<s\le t$，$P$ 的传播为
$$
       J_{s,t}f(y)=E[f((s/t)y+\sqrt{s(1-s/t)}\,G)] ,
$$
这里 $G$ 为新的标准高斯。这是给定 $Y_t$ 后对 $Y_s$ 的条件平均，故二阶收缩。在 (5) 对每个右端施以 $\int_0^t J_{s,t}(\cdot)\,ds$ 即得积分方程。固定 $l$ 后 $C$ 有界，故每次迭代的有序积分有阶乘分母，第一式对任意复参数有唯一解且整。$J_{s,t}$ 对一次微分的交换只乘 $s/t$，对 $B$ 的固定阶导数也可逐项求和，利用 (4) 得紧参数集上 $O_l(t^4)$ 的二阶上界。给定 $\mu_t$ 后乘 $g_t$ 的二阶代价可由
$$
           \|g_t u\|_2^2\le 2(n/t)\|u\|_2^2+4\|\nabla u\|_2^2        \tag{7}
$$
控制，因 $\operatorname{div}_{\rm vec}g_t=n/t-\operatorname{Tr} C_t\le n/t$，对 $|u|^2g_t$ 分部积分并吸收一次交叉项即可。这保证第二式的受迫项可积，$H_t B_t(z)$ 在零端二阶趋零，因而前述唯一性可由正起点送至零。第二式同样给出关于 $z$ 的整个函数。固定 $l$ 的分部积分可先在正时间及紧空间做，再按高斯尾放开。公式中的 $J_{s,t}$ 仅在本页表示桥平均，并非创新流雅可比。

## 半平面上的能量

对任意 $L u=z C^{[k]}u+F$，沿 $\mu_t$ 取二阶能量，可得
$$
      \frac d{dt}\|u\|_2^2=
           -\|\nabla u\|_2^2+2\Re z\,\langle u,C^{[k]}u\rangle_{\mu_t}
                                          +2\Re\langle u,F\rangle_{\mu_t}.
$$
能量内积按共轭取值。由 (3) 及 $C\succeq0$，
$$
  0\le\langle u,C^{[k]}u\rangle_{\mu_t}
                    \le\|\nabla u\|_2^2+(k/t)\|u\|_2^2 .
$$
故在整个 $\Re z\le1/2$，取四次有
$$
               \|B_t(z)\|_2\le C l^C t^4 .
$$
只需将模的一阶不等式乘 $t^{-2}$，从零积分并使用 (4)。固定 $0<\rho<1/2$，在 $\Re z\le\rho$ 时保留负的梯度项，还得
$$
             \int_0^t\|\nabla B_s(z)\|_2^2 ds\le C_\rho l^C t^8 .
$$
由 (7)、$C$ 的一阶导数界和 Cauchy 即可在第二式中使用
$$
           \int_0^t s^{-3/2}\|[H_s,C_s] B_s(z)\|_2\,ds
                                                  \le C_\rho l^C t^3.
$$
例如在 $[r/2,r]$ 上，梯度的费用为 $C_\rho l^C r^{-3/2}r^{1/2} r^4$，对 $r$ 按二幂求和。$s^{-1/2}\|B_s\|_2$ 同样估计。故 $\|D_1(z)\|_2\le C_\rho l^C$。实际上对 $\Re z\le1/2$ 的边界也可在梯度估计中使用 $C$ 的多项式粗界，以 $\|\nabla u\|_2^2$ 的原式直接积分。此时对 $B$ 仍有上述梯度估计，因 $\int_0^t l^C s^8ds\le l^C t^8$。综上
$$
   \boxed{\qquad
       \sup_{\Re z\le1/2}
           \big(\|B_1(z)\|_2+\|D_1(z)\|_2\big)\le C l^C .
          \qquad}                                                   \tag{8}
$$
与[离散收益](energy.md#合并同样多次移动)只用单次条件预测相比，此处在四个活动方向上一起使用了 (3)。

## 迫使整个函数逼近单极点

取 $F_l(z)=\langle D_1(z),\omega\rangle_{\mu_1}$。由 (1)、(6) 和 (8)，
$$
 \boxed{\quad
    \sup_{\Re z\le1/2}|(1-z)F_l(z)-b_*|\le e^{-c' l},\qquad
    |[z^H]F_l-b_*|\le 2^{H+1} e^{-c' l}.
       \quad}                                                       \tag{9}
$$
后一项在半径 $1/2$ 的圆使用 Cauchy。若不共形，取充分小的 $c_1>0$，则对 $0\le H\le c_1 l$，所有这些**有号系数**都有模至少 $c_*/2$。另一方面 (5) 中的 $H$ 次系数只需 $H$ 次乘协方差，除了一次从四形式到三形式的固定源项，每两次之间都用真实桥平均。可以直接迭代 (5) 计算，没有用离散算子的连续极限作为证明。

在 $z=1$，有 $\langle B_1(1),d\omega\rangle=b_*$，故四形式的二阶范数至少为 $c_*e^{c l}$。若能将 (8) 延至 $z=1$ 而只损失 $e^{o(l)}$，或者在 (9) 所列的任一阶取得 $o(1)$ 配对，便有共形。整个性和左半平面的多项式界还不能给出这种延拓。例如 $(1-e^{-l(1-z)})/(1-z)$ 也是整个函数，且满足 $b_*=1$ 的 (9)。本页未排除该类行为。
