# 一次磁点的低温尾与质量窗的最大间距

**条件定理，研究推导待复核。** 三维零场自由 XY 在 $\beta_\chi$ 取 [W](../normalization.md)。只用一枚磁分量的[一次质量空间和外楔交半径](../atlas/causal.md)，
$$
     d=\Delta-1/2\in(0,1/4),\quad \nu=1-d,\quad
     I:L^2((0,\infty),m^{2d-1}dm)\to\mathcal K,\quad R=\widehat R .
$$
$R_1$ 表示一次空间自身的半径。这里不要求[物理曲率的耦合宽度](transfer.md)有限，亦不需要弱交换子的界。

## 固定一只窗

取
$$
    f(m)=(m^{-2}-m^{-4})\mathbf1_{\{m\ge1\}},\qquad
    g_t(m)=e^{-t m^b},\qquad A(t)=\langle RI f,RI g_t\rangle .
$$
$b$ 可任取固定的 $b>\nu$，特别可用 $1$ 或 $2$。$I g_t=e^{-t\mathsf M^b}\gamma$ 是[磁点标签](../copy/oscillator.md)的热平移。第一槽只占质量一以上。

定义 $D_1$ 为使
$$
 \langle RI u,RI v\rangle\ne0,\qquad
 \operatorname{supp}u\subset[a,\infty),\qquad
 \operatorname{supp}v\subset(0,c],\qquad 0<c<a
$$
的一切 $u,v\in C_c^\infty(0,\infty)$ 上 $\log(a/c)$ 的上确界，空集取零。则有以下二择一。

* 若 $D_1>0$，则
$$
     \boxed{\quad
       \limsup_{n\to\infty}|A(n)|^{1/n}
                       =\exp(-e^{-bD_1})>e^{-1}.
     \quad}                                                         \tag{1}
$$
当 $D_1=\infty$ 时右侧为一。
* 若 $D_1=0$，则存在 $\alpha\in[0,1]$，对全部一次半径形式域输入有
$$
       \langle RI u,RI v\rangle=\alpha\langle R_1 u,R_1 v\rangle ,
       \qquad
       \boxed{\quad\lim_{t\to\infty}e^t A(t)=-2\alpha.\quad}          \tag{2}
$$

所以只要
$$
                    \boxed{\quad e^n A(n)\longrightarrow -2,\quad}   \tag{3}
$$
便有全阶磁共形。还可只要求 (1) 的上极限不超过 $e^{-1}$，且某一列上 $\liminf e^n A(n)\le-2$。前一项正好等价于 $D_1=0$，若已知[外标准部分占满一次](../weakform/local.md#只在一枚磁腿上假定局域性)，可免后一项。没有从 W 得到所需的衰减或端点值。单凭衰减还会留下[两份径向质量](../weakform/product.md)中出现的常数亏损。

## 对数质量的一个可逆卷积

记 $r=\log m$，$(Tu)(r)=e^{d r}u(e^r)$，撇号为对 $m$ 的导数。由[一次谱序和质量差 (6)–(7)](../atlas/causal.md#质量差与零半径)，有实偶函数 $0\le q(s)\le1$，使
$$
       \langle RI u,RI v\rangle
            =\langle Tu', q(-i\partial_r)Tv'\rangle_{L^2(dr)} .
                                                                    \tag{4}
$$
这里 $q(s)=\|\mathfrak u(s+i)\|^2$，$\mathfrak u$ 为该页的解析嵌入向量，偶性亦见[一次乘子](../weakform/radial.md#质量变量的两个乘子)的 $b_o$。所用 (4) 只需 W。$q=1$ 时右侧是 $\langle R_1 u,R_1 v\rangle$。本页所用 $f,g_t$ 在该域内。确实光滑的质量平方函数、远端紧支时用[一次微分表达](../coboundary/parabola.md#一次生成元)及分部积分。$f$ 可在拐点附近光滑化并作远端截断。$g_t$ 近零先换成常值 $1$，在 $[\epsilon,2\epsilon]$ 光滑过渡，导数平方的加权误差为 $O_t(\epsilon^{2(b-\nu)})$，远端可直接截止。由闭性得到所称域及配对。

取卷积核 $k=\check q$，约定 $q(-i\partial_r)w=k*w$。$k$ 为实偶温和分布。记
$$
       D_k=\sup\big(\{0\}\cup\{|x|:x\in\operatorname{supp}k\}\big).
$$
先证 $D_k=D_1$。对紧质量窗 $u$，令 $h_u(r)=e^{-r}Tu(r)$，则 $Tu'=(\partial_r+\nu)h_u$，故 (4) 在 $h_u,h_v$ 上的卷积核为 $j=(\nu^2-\partial_r^2)k$。这些 $h_u$ 遍历全部紧支光滑测试，因而 $D_1$ 等于 $j$ 的同一支撑半径。一个方向直接由支撑得到，另一方向在一槽取趋于原点质量的近似恒等，在另一槽取支在待测点附近的测试即可。显然 $D_1\le D_k$。

若 $D_1<\infty$，$j$ 紧支。其 Fourier 乘子 $J(z)$ 整，在实轴为 $(s^2+\nu^2)q(s)$。由 $\mathfrak u$ 的有界全纯性，在 $|\Im z|<1$ 中有
$$
           J(z)=(z^2+\nu^2)
                  \langle\mathfrak u(\bar z+i),\mathfrak u(z+i)\rangle ,
      \qquad J(\pm i\nu)=0 .
$$
在温和分布上可唯一解出 $k=e^{-\nu|\cdot|}*j/(2\nu)$，因 $\nu^2+s^2$ 在实轴严格正。对 $x>D_1$，此式为 $e^{-\nu x}J(i\nu)/(2\nu)=0$，左端同理。故 $D_k=D_1$。这一步去掉了由质量导数换元可能引入的两条指数尾。

现在只用固定的 $f$。置
$$
   h=Tf'=\mathbf1_{r>0}(-2e^{-(3-d)r}+4e^{-(5-d)r}),\qquad
   Y=q(-i\partial_r)h\in L^2 .
$$
则
$$
     (\partial_r+3-d)(\partial_r+5-d)Y=2(\partial_r+\nu)k .          \tag{5}
$$
这是 $h$ 的两条单侧指数直接给出的 Fourier 恒等式。由 (5)，若 $Y$ 在 $(-\infty,a)$ 为零，则 $k$ 在该半轴解 $(\partial_r+\nu)k=0$，只能是 $c e^{-\nu r}$。$k$ 温和迫使 $c=0$。反向若 $k$ 在该半轴为零，$Y$ 在该处只可能是两条负指数的线性组合，$Y\in L^2$ 迫使两项都为零。因此当 $D_1>0$ 时，
$$
                    \inf\operatorname{supp}Y=-D_1 .                \tag{6}
$$
允许两端同为 $-\infty$。这里用 $k$ 的偶性，未要求 $Y$ 有固定符号。

## 有号热读数的精确指数

由 (4)，
$$
    -\frac{A(t)}{bt}
                =\int Y(r)e^{(b-\nu)r}e^{-t e^{br}}\,dr .           \tag{7}
$$
在 $t=n+1$ 处右侧为有限实有号测度 $\sigma$ 的 $n$ 次矩。具体是在 $z=e^{-e^{br}}$ 下推出
$$
                 Y(r)e^{(b-\nu)r}e^{-e^{br}}\,dr .
$$
有限性由 $Y\in L^2$ 和 $b>\nu$。该变换是实轴到 $(0,1)$ 的严格递减同胚，乘的权处处正。于是 $D_1>0$ 时由 (6) 得 $\sup\operatorname{supp}\sigma=\exp(-e^{-bD_1})$。

为说明抵消不降低所需的上极限，记 $\sigma$ 的矩为 $a_n$，$B=\sup\operatorname{supp}\sigma$。显然 $\limsup |a_n|^{1/n}\le B$。若严格小于，则
$$
            \int\frac{d\sigma(z)}{w-z}=\sum_{n\ge0} a_n w^{-n-1}
                         \qquad(|w|>1)
$$
右侧穿过 $B$ 附近的一段正实轴全纯，且在该段为实。由唯一性它在上下半平面的对应处都等于左侧。取负虚部除以 $\pi$，从上半平面趋近该段时，左侧按 Poisson 近似恒等在分布中给 $\sigma$，右侧为零，矛盾。故上极限恰为 $B$。回到 (7)，指标移动一位及因子 $bt$ 都不改变指数，得到 (1)。

## 端点常数

若 $D_1=0$，则 $k$ 只可能支在零，$q$ 为有界多项式即常数 $\alpha\in[0,1]$。也可直接用[质量窗局域性](../weakform/local.md)。此时
$$
       e^t A(t)=-\alpha\int_1^\infty
             f'(m)m^{2d-1} bt m^{b-1}e^{-t(m^b-1)}\,dm .
$$
作 $s=t(m^b-1)$ 的换元，按有界收敛得到 $-\alpha f'(1+)=-2\alpha$。于是 (3) 给 $q=1$，即外楔交与一次半径之间的质量差消失。由[质量差的谱序](../atlas/causal.md#质量差与零半径)和[整锥严格角差](../coboundary/mellin.md#结论)，得全阶磁共形。
