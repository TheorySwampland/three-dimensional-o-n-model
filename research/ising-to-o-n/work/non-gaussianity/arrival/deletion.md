# 删去一枚磁端时的条件均数增量逐根确定

**研究推导，待复核。** 在[角电荷的两张输运表](transport.md)上，可以保留一个真实格点根的位置。给出整张电荷表，再按一个编号的磁端分布抽根。从该根删一枚电荷时，各处条件均数的下降组成概率测度。在高斯反设和可积牛顿纪录下，这份测度在二阶均方已由根的定标位置确定。此处关键是[强实源实方向导数](curvature.md)的单侧版本，允许负荷源为零。

## 结论

取[根分布](resolvent.md)的全部假设，特别是三维最近邻、固定有限 $N\ge3$、周期磁化率端点、W 及[可积二荷牛顿纪录](../plateau/selector.md)。采用非负光滑紧支 $f$，$G(f,f)=1$，
$$
          G(x)=1/|x|,\qquad p=G*f,\qquad
          d\nu=f p\,dx,\qquad P h=G*(fh)/p .
$$
固定 $0<\tau<1$。暂按[逐根取根概率](resolvent.md#在删去的磁端处取根)取双向正的分配。记电荷表 $n$ 的总电荷为 $m$，在 $m\ge1$ 取
$$
        \mu_i=\frac{u_i(n)}m,\qquad
        d_i(h)=U_h(n)-U_h(n-e_i).
$$
$\mu_i$ 是任一编号的条件位置概率，$d_i$ 只在 $\mu_i>0$ 的点使用。按[逐点单调性](coupling.md#固定一张表)，$d_i$ 作为 $h$ 的线性泛函是概率测度。

则对任意实光滑测试 $h$，
$$
    \boxed{\qquad
        \lim_{m\to\infty}\limsup_R
                \mathbb E_m\sum_i\mu_i
                      [d_i(h)-Ph(i/R)]^2=0 .
       \qquad}                                                       \tag{1}
$$
$\mathbb E_m$ 是给定 $m$ 的[电荷表及平面外坐标的联合平均](coupling.md#固定磁端数的矩)，$R$ 之前先取热力学极限。式中结论对定向分配一致，包括允许单向边的情形。因此[逆核能量式 (1)](resolvent.md#结论)中的 $M_h=(Ph)^2$。此外，可用插入律 $v_i/\tau$ 及
$U_h(n+e_i)-U_h(n)$
代替 (1) 中的 $\mu_i,d_i(h)$。插入律的总质量在极限为一。

## 单侧实磁源

用[强实磁源](coherent.md#波函数和电荷律)的
$Z_g=\sum_i g(i/R)z_i/(R^3\sqrt{g_R})$
及 $Z_g^-$。为使 $b_i$ 不含 $\tau$，本页在 $C_n,u_i,v_i,A$ 中采用
$$
               b_i=\frac{r_i f(i/R)}{R^3\sqrt{g_R}}.
$$
这相当于将原来整份 $b$ 乘一个确定的正数。在固定 $m$ 时不改 $\mathbb P(\cdot\mid m)$、$u,\mu,D,d_i$，而 $V_k,A$ 各乘该数的平方。本页的 $V_k,A$ 与原页的 $V_k/\tau,A/\tau$ 只差趋于一的比例。仍保留原有的平面外真实权
$\exp\{\tau|\sum_i\ell_i y_i|^2/2\}$，
$\ell$ 用原先的精确标准差归一。

在角波函数中只加 $tZ_f$，其中 $t>0$，即取 $t_+=t,\ t_-=0$。给定 $y$ 后的第 $n$ 个系数是 $t^m C_n$。抽样按
$$
            t^{2m} C_n^2\,d\nu_{\rm ext}(y)
$$
归一，$\nu_{\rm ext}$ 是[角电荷抽样](fourier.md#有限图的系数)中的平面外测度，记抽样均值为 $\mathbb E_t$。该抽样给定 $m$ 后恰为 $\mathbb E_m$。在真实自旋上对应的密度是原图乘平面外权和 $e^{t(Z_f+Z_f^-)}$。$m$ 在格距极限后有 $\operatorname{Poisson}(t^2)$ 分布。确实总电荷 $m$ 的未归一权正比于
$t^{2m}\langle |Z_f|^{2m}\rangle_{\rm ext}/(m!)^2$，在高斯极限中比例变成 $t^{2m}/m!$。平面外权只改变独立的横向场。固定 $\tau<1,t<\infty$ 可将 $\tau$ 稍放大后用 Hölder 和[实磁窗指数界](polemode.md#固定增边参数)。同样将 $t$ 稍放大即可在固定 $t$ 去掉 $m$ 的级数尾，包括固定次多项式因子。

令 $\mathcal U_t$ 为[取像映射](coherent.md#波函数和电荷律)，限制到 $m\ge0$ 的系数。因负总电荷的系数不计，映射是二阶范数收缩，仍与只读 $y$ 的乘法交换。取
$$
     F(a,b')=\mathcal U_t
                      \exp\{Z_a+Z_{b'}^--t G(f,a+b')\}.
$$
这里只在零点取系数，不假定单侧源也有双侧源的整函数极限。

## 正荷的多次导数与一枚负荷

令 $L=\log F$，$\partial_g^+=\partial_{g,0}$，$\partial_g^-=\partial_{0,g}$，记 $L_{+g,-k}$ 等为这些导数在零点的值。每个固定测试及固定阶数下，$F$ 的导数在先格距后 $t\to\infty$ 的极限中二阶矩有界。只要用取像收缩，再按固定 $t$ 送格距即可，所得上界只用零均值高斯磁窗。故 $L$ 的各固定导数也紧。

以下除非另有说明，均先送格距再送 $t\to\infty$，$h,k,l$ 在 $f$ 支撑上光滑。写 $g=fh$，$a=fl$，$b'=fk$。则
$$
 \begin{aligned}
        L_{+a,+g}&=-\frac m{t^2} D(l,h)
                                    \ \longrightarrow\ -G(a,g),\\
        L_{-b',+g}&=A(k,h) \ \longrightarrow\ G(b',g)
 \end{aligned}                                                       \tag{2}
$$
依概率成立。第一行在 $m=0$ 按零取值。额外再取一枚或两枚正荷导数，极限都是零。确实，正荷方向将 $C_n$ 的参数从 $b$ 改成 $b+s b h/t$。由[实根估计](transport.md#实根和比值)，对数的纯正荷 $j$ 阶导数在 $j\ge2$ 时至多 $C_j m/t^j$，混合测试可极化。
而
$$
         \partial^-_{b'} L(s g,0)
            = t\sum_i k_i b_i
                 \frac{C_{n+e_i}(b+s b h/t)}{C_n(b+s b h/t)}
                        -tG(f,b').
$$
同一[比值的部分分式](transport.md#实根和比值)对 $j\ge1$ 枚正荷导数给出 $C_j t^{1-j} V_1$。于是 (2) 中的等式由定义成立，极限由[两张表的集中 (1)](transport.md#结论)、$m/t^2\to1$ 及 $V_1\to1$ 得到。这里只须在每个固定 $m$ 先取格距极限，再按 $\operatorname{Poisson}(t^2)$ 求和。$V_1$ 的二阶矩尾用[边缘矩 (4)](coupling.md#固定磁端数的矩)及稍增 $t$ 的磁矩控制，$C_n$ 固定次数上的归一在乘回电荷表质量后消去。

对只在 $U=\{f>0\}$ 中紧支的 $v$，置 $D_v=\partial^+_{v p}+\partial^-_{v p}$。则
$$
     \boxed{\qquad
           t D_v(\partial_g^+)^2\log F(0,0)
                          \longrightarrow 2\int v (G*g)^2 .
            \qquad}                                                 \tag{3}
$$
说明为何单侧源也能读出这项。使用[横向真实变量乘法 (3)–(4)](curvature.md#用真实变量乘法)的证明，保留平面外权。固定 $t$ 时，额外的横向指数仍可由原来各阶矩和 Hölder 支付。
映射只需二阶收缩和乘法交换。取两枚 $+g$ 导数后，按该页的平滑换序，(3) 左侧只需在固定平滑度 $\epsilon$ 下计算
$$
           -\int v(x)\left.
             (\partial_g^+)^2
                 \frac{\partial^+_{\varphi_{\epsilon,x}}
                       \partial^-_{\varphi_{\epsilon,x}} F}{F}
                 \right|_{0,0}dx
$$
再送 $\epsilon\downarrow0$。平滑换序中所用的是定心磁窗的各阶矩在格距极限以后不随 $t$ 变化，这一点在有平面外权的本页仍成立。固定平滑度可先用有限点求积。

对 $\phi=\varphi_{\epsilon,x}$，括号中的导数为
$$
        L_{+\phi,-\phi,+g,+g}
          + L_{+\phi,+g,+g}L_{-\phi}
          + L_{-\phi,+g,+g}L_{+\phi}
          + 2 L_{+\phi,+g}L_{-\phi,+g}.
$$
因 $\phi$ 的支撑在 $U$ 内，它可写成 $f$ 乘光滑测试。因此由 (2) 及其后导数界，只有最后一项留下 $-2G(\phi,g)^2$。放开平滑即为 (3)。特别，这里从未要求掌握两枚负荷导数的极限。

## 取回删除时的条件方差

用[删根后的概率](resolvent.md#在删去的磁端处取根)，记
$$
        S_i(n)=\int\lambda^2\,d\pi_i-d_i(h)^2\ge0 .
$$
取 $k$ 光滑紧支于 $U$，在 (3) 代入 $v=fk/p$。左侧除以二以后恰为
$$
         \frac m{t^2} T_3(k,h,h)
                   - \sum_i v_i(n) k_i S_i(n+e_i).
                                                                    \tag{4}
$$
此处 $v_i(n)$ 表[插入权](coupling.md#固定一张表)，$k_i=k(i/R)$。第一项由纯正荷的三次对数导数给出，第二项由上节的比值给出，其 Taylor 二次系数是删根后概率方差的负数，见[逆核页 (6)](resolvent.md#四次系数与两种相关)。在 $m=0$ 取第一项为零。

(4) 绝对值由 $C(m/t^2+V_1)$ 控制，因此 (3) 也可以取均值。对第二项将 $n$ 平移到 $n+e_i$，由
$$
        t^{2m} C_n^2 v_i(n)
             = t^{-2} t^{2(m+1)} C_{n+e_i}^2 u_i(n+e_i)
$$
可知 (4) 均值正好为
$$
          \mathbb E_t\frac m{t^2}\sum_i\mu_i k_i d_i(h)^2 .
$$
这里已用[根矩 (2)](resolvent.md#在删去的磁端处取根)将两项中的 $\int\lambda^2\,d\pi_i$ 抵消。故
$$
            \mathbb E_t\frac m{t^2}\sum_i\mu_i k_i d_i(h)^2
                        \longrightarrow\int k(Ph)^2\,d\nu .
$$
由于 $|d_i(h)|\le\|h\|_\infty$，按 (2) 中 $D$ 的边缘收敛，可以将 $k$ 取成一。具体地用 $U$ 内的紧支截断逼近一，所遗漏的 $\mu$ 质量在极限由 $\nu$ 支付，而 $\nu(U)=1$。又可去掉 $m/t^2$，因其在二阶均方趋于一。对混合项用
$\sum_i\mu_i d_i(h)Ph(i/R)=D(Ph,h)$
和[输运集中](transport.md#结论)。于是有
$$
              \lim_{t\to\infty}\limsup_R \mathbb E_t B(n)=0,
       \qquad B(n)=\sum_i\mu_i [d_i(h)-Ph(i/R)]^2 .                  \tag{5}
$$
约定 $m=0$ 时 $B=0$。此处的量逐表有统一上界。

## 去掉磁端数的随机化

证明相邻两阶的比较
$$
          \limsup_R\left|\mathbb E_m B-\mathbb E_{m-1} B\right|
                              \le C_h m^{-1/2},\qquad m\ge2 .         \tag{6}
$$
先按 $\mathbb E_m$ 抽取表，并按 $\mu_j$ 删一枚。删后的表相对 $\mathbb E_{m-1}$ 的密度为 $V_1/\mathbb E_{m-1}V_1$，与一的距离按[边缘方差](coupling.md#高斯反设的后果)在格距极限后至多 $C/\sqrt m$ 于一次均值。所以只须比较 $B(n)$ 及删后的 $B(n-e_j)$。

在 $b_i,b_j>0$ 处写
$$
             q_{ij}=\frac{C_n C_{n-e_i-e_j}}
                             {C_{n-e_i}C_{n-e_j}}\in(0,1] .
$$
上界由 Rayleigh，且
$$
       \sum_j\mu_j(1-q_{ij})=\frac1m,\qquad
       \mu_i(n-e_j)=\frac m{m-1}\mu_i(n) q_{ij}.
$$
这两式由 $u_i$ 定义及齐次性直接得出。令 $b$ 变为 $b+s b h$，则
$$
           (\log q_{ij})'(0)=d_i(h;n)-d_i(h;n-e_j).
$$
在 $|s|\le c_h$ 的固定小区间中，$q_{ij}$ 是两个相邻系数比的比，各个相邻系数比除以其零点值后有一致有界的前两阶导数，且有统一正下界。这由[部分分式](transport.md#实根和比值)及 $|\lambda|\le\|h\|_\infty$ 可见。因为 $q_{ij}(0)\le1$，有 $|q_{ij}''|\le C_h$。用 $q_{ij}(s)\le1$ 和两侧 Taylor 展开，按步长 $c_h\sqrt{1-q_{ij}(0)}$ 得
$$
                q_{ij}\,|d_i(h;n)-d_i(h;n-e_j)|
                            \le C_h\sqrt{1-q_{ij}} .
$$
等于一时导数为零。故以 $\mu_j$ 平均 $B(n-e_j)$ 后改用旧表的 $d_i$，按 Cauchy 至多付 $C_h/\sqrt m$，此时再平均 $\mu_i(n-e_j)$ 正好得到 $\mu_i(n)$。这样证明 (6)。

若 (1) 失败，有 $m\to\infty$ 的一列使 $\mathbb E_m B$ 的格距上极限有正下界。对每个固定的该 $m$ 取实现下界的子列，由 (6) 逐步比较，凡 $|l-m|\le c\sqrt m$，只要 $c$ 足够小，同一列上 $\mathbb E_l B$ 的下极限仍有一致正下界。取 $t^2=m$，上述区间的 Poisson 质量有固定正下界，例如由 Stirling 公式逐项下估。因 $B\ge0$，这与 (5) 矛盾。固定磁端数的结论得证。插入版本只须用 (4) 后的移位公式在 $m,m+1$ 两层之间换算，所多的因子 $\mathbb E_m V_1\to1$。

上述论证对双向正分配一致。对一般定向，改为和双向均分作小幅凸组合。固定图上，原来被抽到的表及其任何正概率的删除，系数在改动中都连续且极限分母严格正。插入正权处也是如此。因此对 (1) 及其插入版本的非负积分用 Fatou 即可。
