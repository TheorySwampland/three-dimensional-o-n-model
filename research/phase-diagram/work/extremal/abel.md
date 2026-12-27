# 球面带状核的 Abel 积分和虚轴上的热核

研究推导，待复核。取 $d\ge3$，$a=(d-2)/2>0$，$P_n=P_n^{(d)}$ 为归一带状球谐，$\lambda_n=n(n+2a)$。$\omega_d$ 是球面上一坐标的先验，时间 $t$ 的热核 $k_t$ 用生成元 $\Delta$，相对均匀概率归一。后续用到[并联热核估计](saddle.md)，这里先给一维变换。对任一整函数 $K$ 置
$$
 \begin{aligned}
      (\mathcal A K)(x)&=\frac1{\Gamma(a)}
                        \int_{-1}^x (x-y)^{a-1} K(y)\,dy ,\\
      B_K(z)&=(\mathcal A K)(\cosh z) .
 \end{aligned}
$$
$x\ge-1$ 时先按实线段积分。将 $y=-1+r(1+x)$ 代入，所得 $(1+x)^a$ 在 $B_K$ 中读作 $2^a \cosh^{2a}(z/2)$；故 $B_K$ 是偶整函数，平移 $2\pi\mathrm i$ 乘 $(-1)^{2a}$。写 $J_a=2^a\Gamma(a+1)$。

## 精确系数

对所有 $n\ge0$，
$$
 \boxed{\qquad
        \int P_n K\,d\omega_d
        =\frac{J_a}{2\pi}\int_{-\pi}^{\pi}
             B_K(\mathrm i v)e^{-\mathrm i(n+a)v}\,dv .
        \qquad}                                                       \tag{1}
$$
只须逐项取 $K(x)=(1+x)^m$。左侧为
$$
 2^m\frac{(a+1/2)_m}{(2a+1)_m}
         \frac{m(m-1)\cdots(m-n+1)}{(m+2a+1)_n},
$$
用[单幂的积分](../inequality/matrix.md#任意一对端点的尖锐参数区间)或 Rodrigues 分部即可，$(v)_m$ 为上升阶乘。右侧是
$$
 J_a\frac{\Gamma(m+1)}{\Gamma(m+a+1)}
                    2^{-m-a}\binom{2m+2a}{m-n}.
$$
当 $m<n$ 都为零，否则化简相等。逐项积分由紧集一致收敛保证。特别可以任意实数移动 $z$ 的积分直线，因含指数的被积式周期恰为 $2\pi\mathrm i$。

## 热核的有限个缺频

记 $B_t=B_{k_t}$，$c_t=J_a^{-1}\sqrt{\pi/t}\exp(a^2t)$。有
$$
       B_t(z)=c_t\sum_{j\in\mathbb Z} e^{2\pi\mathrm i a j}
                   \exp\left(\frac{(z+2\pi\mathrm i j)^2}{4t}\right)
                    +E_t(z),                                         \tag{2}
$$
其中 $E_t$ 为 $\cosh(\mu z)$ 的线性组合，$\mu\in(\mathbb Z+a)\cap[0,a)$。所有系数都为 $O_d(e^{-c/t})$，$0<t\le1$，某个 $c>0$。

按高斯积分，右端的高斯和在 $z=\mathrm i v$ 时的 $\nu\in\mathbb Z+a$ 次 Fourier 系数为 $J_a^{-1}\exp((a^2-\nu^2)t)$，在 $|\nu|\ge a$ 已由 (1) 确定。$B_t$ 与该和都是偶整函数。又 $B_t$ 在 $\mathrm i\pi$ 有至少 $2a$ 阶零点。为匹配该点的低阶导数，当 $a$ 为整数时取偶阶 $0,2,\ldots,2a-2$，当 $a$ 为半奇数时取奇阶 $1,3,\ldots,2a-2$。对应缺频的系数阵是以 $\mu^2$ 为节点的 Vandermonde 阵乘可逆对角阵。没有缺频时无需匹配。高斯和的这些导数均指数小，因为各项到该点的虚距离至少为 $\pi$。这证明 (2)。

## 反变换

令 $m=\lceil a\rceil$，$b=m-a\in\{0,1/2\}$。$B_t(z)=F_t(\cosh z)$，$F_t=\mathcal A k_t$。当 $b=0$ 有 $k_t=F_t^{(m)}$。当 $b=1/2$ 有
$$
       k_t(x)=\frac1{\Gamma(b)}
                   \int_{-1}^x (x-y)^{b-1} F_t^{(m)}(y)\,dy.          \tag{3}
$$
在 $x=-1$ 的一次幂坐标上，$(1+x)^j$ 经 $\mathcal A$ 后乘 $\Gamma(j+1)/\Gamma(j+1+a)$，指数增 $a$。直接再求导及取 Beta 积分证得 (3)。特别 $F_t^{(m)}$ 在此坐标的指数从 $-b$ 起，系数非负，由[热核正展开](escape.md#收缩及正展开)或逐阶热核升维。具体每次求导将球面维数加二并乘一个正的时间因子，故在 $-1$ 各阶导数均为正。热核为整函数由球谐级数即得。下文解析延拓沿线段，若 $x$ 绕过 $-1$，(3) 中两种幂所取的支连续匹配，总乘子为一。

## 实轴有界部分

写
$$
                 \phi(x)=\tfrac14(\operatorname{arcosh}x)^2,\quad
                 P(z)=\phi'(\cosh z)=\frac z{2\sinh z}.
$$
在 $x=1$ 处取解析值，$P(0)=1/2$。给任意固定 $W>0$，在 $[1,\cosh W]$ 的某一固定复邻域上一致有
$$
           k_t(x)=c_t \left(\frac{\phi'(x)}t\right)^a
                             e^{\phi(x)/t}(1+O_W(t)).               \tag{4}
$$
稍缩邻域后相对误差的各固定阶导数也为 $O_W(t)$。

确实 $\phi'$ 在该实线段严格正。取 $y_0<1$ 足够靠近一，使 $[y_0,\cosh W]$ 的一小邻域上 (2) 中非主项相对主项指数小。靠近一时一对相反频移合并为偶函数后解析，故 Cauchy 估计可直接在 $x$ 坐标使用。对 $j\le m$ 有
$$
       F_t^{(j)}(x)=c_t(\phi'(x)/t)^j e^{\phi(x)/t}(1+O_W(t)).
$$
若 $b=0$ 已足够。否则在 (3) 先积分至 $y_0$。因 $F_t^{(m)}$ 非负，该段贡献模至多为 $C_W F_t^{(m-1)}(y_0)$，相对主项指数小。余段从 $y_0$ 到 $x$，邻域可取得使
$\Re(\phi(x)-\phi(y))\ge c_W |x-y|$。在 $x$ 处将 $\phi$ 取一次 Taylor，$\phi'$ 用端值。误差由
$$
     C_W(|x-y|+t+|x-y|^2/t)\exp(-c_W|x-y|/t)
$$
乘相应的幂因子控制，因比较的两个指数实部均有相同衰减。沿该射线延至无穷取 Gamma 积分，乘回 $(t/\phi'(x))^b$，相对误差 $O_W(t)$。这给出 (4)，再用解析性即得导数界。
