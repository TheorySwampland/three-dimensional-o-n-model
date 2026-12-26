# 真实螺旋度二的最低扭率在自旋二上取到

**条件推导，待复核。** 用[光面密度的远端估计](tail.md)的条件，特别是 W、H、单盒 (P)、磁四点共形及 $B_{\rm mag}=0$。记 $\lambda$ 为三维初级维数，$j$ 为正偶自旋。这里说活跃指[旋度势](../pairsector/slope.md#满足的方程)的 $w_{\lambda j}\ne0$，同一 $\lambda,j$ 已合并。令 $\tau_*=\inf_{\rm 活跃}(\lambda-j)$。则
$$
      \boxed{\qquad
          1<\tau_*\le 2\Delta,\qquad w_{2+\tau_*,\,2}<0 .
      \qquad}                                                       \tag{1}
$$
这条结论不限制活跃自旋数，也不假定扭率集合离散。采用[三维螺旋度首项](polar.md#结论)的号时，对应的 $A_{2+\tau_*,2}>0$。尚未排除 $1<\tau_*\le2\Delta$，也没有断言活跃的最低扭率就是磁四点全部初级的最低非零扭率。

## 偏心光面的角函数

沿用[真实光面密度](profile.md#正剖面及恢复)的 $\rho_z(y)$，$-1<z<1$，置 $\beta=\sqrt{1-z^2}$。取固定 $2\Delta<T<2$，对 $1<\tau<T$ 写
$$
    \alpha_\tau=(3+\tau)/2,\qquad
      G_n^\alpha(z)=C_n^\alpha(z)/C_n^\alpha(1),
$$
$C_n^\alpha$ 为 Gegenbauer 多项式。有如下大 $y$ 展开，$\tau=\lambda-j$，
$$
 \begin{aligned}
 \rho_z(y)&=\sum_{\lambda-j<T}
       c_{\lambda j}\,\beta^{2+\tau} G_{j-2}^{\alpha_\tau}(z)
                                       y^{-3-\tau}+O(y^{-3-T}),\\
 c_{\lambda j}&=-\frac{\tau(\tau+2)}{16}
       \,\lambda(\lambda-1)j(j-1)\,2^{-j}\binom{2j}{j}\,
            w_{\lambda j}\int_0^\infty\!\operatorname{sech}^{3+\tau}s\,ds .
 \end{aligned}                                                      \tag{2}
$$
余项对实 $z$ 一致，且所列系数连同其角因子的绝对和在 $z$ 上一致有界。因此
$$
 \int_{-1}^1 \rho_z(y)\,dz
     =\sum_{\lambda-2<T}
               c_{\lambda,2}\,y^{-1-\lambda}
                     \int_{-1}^1\beta^\lambda\,dz+O(y^{-3-T}).       \tag{3}
$$
确实 $\beta^{2+\tau}$ 正是 $G_n^{\alpha_\tau}$ 的正交权，积分只留下零次。右侧所列维数有限，由[两磁腿的能带有限性](plane.md#只对两条磁腿用反演)成立。

证明 (2)。在[光线的全和公式](tail.md#复曲线上的全自旋公式)保留实 $z$。即按[消角式 (1)](finite.md#有界性排除高次多项式)，用
$$
   t=y/\beta,\quad A=\sqrt{1+t^2},\quad
   a=A\cosh s,\qquad c=a\big(z+i\beta\tanh s\big)
$$
在 $s>0$ 积分。此处先固定任意 $|z|<1$。在复曲线两支上，$c$ 位于半轴长为 $a,\sqrt{a^2-1}$ 的椭圆内，因为
$$
         \frac{(\Re c)^2}{a^2}+
               \frac{(\Im c)^2}{a^2-1}
                 =1-\frac{y^2}{a^2-1}<1.
$$
因此 $\operatorname{arcosh}a>|\Re\operatorname{arcosh}c|$，且在两尾差至少为 $c_{y,z}/|v|$。后一式也可由 $a\to\infty$ 的椭圆长短轴同阶，边界对参数 $\operatorname{arcosh}a$ 的对数导数趋一得到。与[全和的移弧](tail.md#把移动后的积分限制到点)相同，这个差对微扰后的实外点在同一条曲线上仍有同阶正下界。具体取两个平方根 $a\pm c$ 在无穷远的展开，实外点扰动后两主项的模比仍给 $|c/a|\to1$，逆双曲余弦实部差的 $|v|^{-1}$ 系数连续。于是相同的求和和分部积分识别该式，移动路径的微分只需在固定参数的小邻域共用一条路径。以下的估计才要求对整个实 $z$ 区间一致。

记 $b=z+i\beta\tanh s$，$\epsilon=\beta^2\operatorname{sech}^2s$，故 $|b|^2=1-\epsilon$，$a^{-2}=\epsilon/(\beta^2+y^2)$。在 $y$ 充分大时，有
$$
       L_\lambda''(a)P_j''(c)
        =\lambda(\lambda-1)j(j-1)2^{-j}\binom{2j}{j}
                   (t\cosh s)^{-3-\tau}
                      \big(b^{j-2}+\mathcal E_{\lambda j}\big),
$$
其中对 $k=0,1,2$，
$$
       |(t\partial_t)^k\mathcal E_{\lambda j}|
        \le C_k y^{-2}(1+\tau+j\epsilon)^{k+2}
                       e^{C\tau/y^2-c_0 j\epsilon} .               \tag{4}
$$
给出各步的上盖。角多项式提去最高项的系数与 $a^{j-2}$ 后，为 $b^{j-2}$ 加上 $a^{-2l}b^{j-2-2l}$ 的有限和，第 $l\ge1$ 项系数绝对值至多 $(Cj)^l/l!$，可由 Legendre 的显式阶乘系数逐项相除。用 $|b|^{j-2-2l}\le e^{-(j-2)\epsilon/2+l\epsilon}$ 求和，及 $a^{-2}\le\epsilon/y^2$，余项至少多 $j\epsilon/y^2$，固定次导数多付 $l$ 的同阶幂，仍留 $e^{-c_0j\epsilon}$。径向式用[无穷远公式 (2)](axis.md#固定自旋)将 $L_\lambda(a)$ 写为
$$
 a^{1-\lambda}
 \left(\frac{2}{1+\sqrt{1-a^{-2}}}\right)^{\lambda-1}
   H_\lambda\big((a+\sqrt{a^2-1})^{-2}\big) .
$$
$H_\lambda$ 在零为一，固定阶导数在零附近一致有界。故提出 $L_\lambda''$ 的首项后，余项有 $O(\lambda a^{-2} e^{C\lambda a^{-2}})$ 界，固定次对数导数可将额外多项式吸收进指数。以 $t$ 换 $A$ 时，$(1+t^{-2})^{-(3+\tau)/2}$ 与一的差及其同阶导数也有相同类型的界。合并给 (4)。

在 $E\le\lambda<E+1$ 及固定 $j$ 上，按[远端的单位窗估计 (5)](tail.md#复曲线上的全自旋公式)，首项系数乘 $|w_{\lambda j}|$ 的和由
$$
            C E^{\Delta-1}(1+E-j)^{\Delta-1} r_{Ej}
$$
上盖，$r_{Ej}$ 对两标签可平方求和。对固定 $s,\beta$ 用 Cauchy，$j$ 求和只付
$$
             C(\beta^{-1}\cosh s)^{2\Delta-1}
$$
和关于 $1+\tau$ 的固定次幂，因 $j$ 的权为 $j^{\Delta-1}e^{-c j\epsilon}$。$t^{-3-\tau}/\beta=\beta^{2+\tau}y^{-3-\tau}$ 支付全部 $\beta$ 损失，$\cosh(s)^{-3-\tau}$ 可积，余下 $1+\tau$ 的固定幂可由 $y^{-\tau}$ 在大扭率段吸收。因此 $\tau\ge T$ 的全部项为 $O(y^{-3-T})$，$\tau<T$ 上 (4) 多两次幂，亦可归入余项。这也给首项在 $z$ 上一致的绝对和上界，取 $j$ 的尾部还可用 $r_{Ej}$ 的平方和尾。

最后 $-(D_t+1)(D_t+3)/16$ 在 $t^{-3-\tau}$ 上给 $-\tau(\tau+2)/16$。换 $w=\tanh s$，$\operatorname{sech}^{3+\tau}s\,ds$ 成为 $(1-w^2)^{\alpha_\tau-1}dw$。因此 $b^{j-2}$ 的实部按此权的归一平均恰为 $G_{j-2}^{\alpha_\tau}(z)$，可将有限多项式展开，奇次项消失，偶次用 Beta 矩即可。得到 (2)。

## 用对角上界约束所有偏心

对 $r,r'>0$ 取
$$
    K_{r,r'}(y)=\int_{a,b>0}
                  e^{-ra-r'b}\rho(a,b,2;0,0;y)\,da\,db .
$$
这是 $r,r'$ 的正定核。由[正剖面公式 (2)](profile.md#正剖面及恢复)，固定 $p,y$ 的被积核为 $M$ 的正型，因高斯 $e^{-(p/a+p/b)(y-s)^2}$ 可分到两端。对 $a=b$ 的密度用[相似换元 (4)](profile.md#正剖面及恢复)，至多 $C a^{-\Delta-1/2}$，对 $a,b$ 的平方根界皆局部可积。故上述积分存在。取 $X=a+b,z=(b-a)/X$，得到
$$
   K_{r,r'}(y)
       =c_\Delta\int_{-1}^1\!\! dz
        \int_0^\infty X^{1/2-\Delta}
             e^{-X(r(1-z)+r'(1+z))/2}
                     \rho_z(y\sqrt{2/X})\,dX .                     \tag{5}
$$
$c_\Delta>0$ 在本式中仅为不依赖 $r,r'$ 的常数。

把 (2) 用在 (5)，$X$ 大于 $y^2$ 固定小倍数的尾用上段的平方根界，为指数小量。令 $m$ 为 $T$ 与所有活跃的 $\lambda-2$（$j=2$）的最小值。由 (3)，对角项 $K_{r,r}(y)=O_r(y^{-3-m})$，故 Cauchy 给每份 $K_{r,r'}$ 同样的界。用 (2) 表达非对角项并对 $X$ 作 Gamma 积分，得到
$$
               \sum_{\tau<T} D_\tau(r,r')\, y^{-\tau}
                          =O_{r,r'}(y^{-m}),                       \tag{6}
$$
其中在每个 $\tau$ 上
$$
   D_\tau(r,r')=k_{\Delta,\tau}
         \int_{-1}^1 \frac{\beta^{2+\tau}
                  \sum_{\lambda-j=\tau}c_{\lambda j}
                         G_{j-2}^{\alpha_\tau}(z)}
               {[r(1-z)+r'(1+z)]^{3-\Delta+\tau/2}}\,dz ,
                  \qquad k_{\Delta,\tau}>0 .
$$
$\tau$ 项的绝对值可和，由 (2) 的统一积分界及 $r,r'$ 为固定正数得到。

有号测度 $\sum_{\tau<T}D_\tau(r,r')\delta_\tau$ 在 $\tau<m$ 必为零。为见其不依赖最小原子的存在，令 $y=e^n$，把测度按 $t=e^{-\tau}$ 推出。由 (6) 的矩界，Cauchy 变换的无穷远级数延到 $|z|>e^{-m}$。因此在 $(e^{-m},\infty)$ 上无跳跃，取上下边的 Poisson 核差即得此处的测度为零。

固定 $\tau<m$，于是全部 $r,r'$ 的 $D_\tau$ 为零。取 $r=1-v,\ r'=1+v$，在 $v=0$ 展开，得到分子对一切多项式的积分为零。Gegenbauer 正交性遂给所有对应的 $c_{\lambda j}=0$。这说明任何活跃家族的扭率都不小于 $m$。而由[远端下界](tail.md#横向光面密度在远端的扭率上盖)，$\tau_*\le2\Delta<T$，故 $m=\tau_*$ 且有活跃的 $j=2$ 取到。此时 (3) 中最慢衰减项唯一，正性 $K_{r,r}\ge0$ 使它的系数严格正，按 (2) 的符号恰为 (1)。
