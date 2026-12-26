# 一枚四分之一转角的热准备

**条件定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$。把[有号窄窗积分](signed.md)中的趋零角与整条能量轴换成**一枚固定向量和一个实数**。只比较它自己的平方范数。没有使用二点幂律、复返、低能端、全场伸缩或 W。实图比较在原格平静列上仍待证明。

## 一份标量

在[任意方差单位场的聚点](../normalization.md) $P$ 上，取第一分量的轴一次空间 $\mathcal A$，时间能量 $H$，开过去锥 $t+|y|<0$ 的全部形式自伴磁词真空向量的实闭包 $E_-$，其中的第一分量过去时间轴实一次空间 $A_-$。对任意实闭空间 $L$ 定义
$$
 \begin{aligned}
   R_L(t;x)&=\sup_{u,v\in L}
       \{2\Re\langle x,u+iv\rangle-t\|u+iv\|^2-\|u-iv\|^2\},\\
   B_L(x)&=\frac1\pi\int_0^\infty
                        [\|x\|^2-t R_L(t;x)]\frac{dt}{\sqrt t}.
 \end{aligned}                                                       \tag{1}
$$
方括号非负。$L$ 增大时 $B_L$ 不增。给定
$$
          G(E)=(1+e^{i\pi/4} E)^{-3/2},\qquad
          x=G(H)\phi^1(0)\Omega ,
$$
复幂取主值。向量只在谱乘子作用后定义。所需上界按 (1) 的互补量写成下界，
$$
        \boxed{\qquad B_{E_-}(x)\ge\|x\|^2
               \quad\text{对每一份整段平静场 }P\in E_\infty .\qquad} \tag{2}
$$
平静集取[固定时间窗内的势振幅均趋零](past.md#整段取等与纯不动场)的全部极限。同一条件可以弱化为每次只在 $A_-$ 内另加一枚自伴磁单项词的真空向量，详见末节。

则存在全部聚点上的连续实函数 $D$，在 $E_\infty$ 内满足
$$
            D(S_1P)\ge D(P),\qquad
            D(S_1P)=D(P)\quad\Longrightarrow\quad
           P\text{ 伸缩不动，若非白噪声则全词共形}.                   \tag{3}
$$
给[两次排除下降](order.md#选择定理)所列的势、端点及局部访问条件，即得 W 及全阶共形。允许经过非平凡的平静过渡。端点只检验真正的不动场。

## 真二点的上盖

沿用[轴谱和接触](axis.md#只读时间轴的试验)的参数 $c_0,\mu$ 及 $m(E)=\mu([0,E^2])/(4\pi)$。由 $\int(1+\lambda)^{-1}d\mu<\infty$，
$$
                   \|x\|^2=\int_0^\infty |G(E)|^2m(E)dE<\infty .
$$
置
$$
 \begin{aligned}
   M_P(s)&=c_0+8\pi e^{2s}\int_0^\infty
                                   |G(E)|^2m(e^{-s}E)dE,\\
   L_P(s)&=\log M_P(s),\qquad d\kappa(v)=\frac{dv}{\pi\cosh v}.
 \end{aligned}                                                       \tag{4}
$$
$\kappa$ 是偶概率。对**每一份聚点**都有
$$
 \boxed{\quad
      c_0+8\pi B_{E_-}(x)
           \le c_0+8\pi B_{A_-}(x)
           \le\exp\int L_P(-v)d\kappa(v) .
 \quad}                                                             \tag{5}
$$
若非纯白噪声或无接触纯幂二点，则末个不等式严格。

先核对 $M_P$ 的连续性。用
$$
       U(r)=2\int_r^\infty (1+\sqrt2 E+E^2)^{-3/2}dE
$$
写成 $M_P(s)=c_0+e^{2s}\int U(e^s\sqrt\lambda)d\mu(\lambda)$。$U(r)\asymp(1+r^2)^{-1}$ 且 $r^2 U(r)\to1$ 于无穷远。又 $-rU'(r)\le2U(r)$，因 $E^3|G(E)|^2$ 不减，对 $E\ge r$ 用 $|G(E)|^2\ge(r/E)^3|G(r)|^2$ 积分即可。于是 $0\le L_P'\le2$。由[质量谱的单点紧化](axis.md#把接触质量放回同一个读数)，$(1+\lambda)^{-1}d\mu+c_0\delta_\infty$ 依场律连续。$e^{2s}U(e^s\sqrt\lambda)$ 与其 $s$ 导数乘 $1+\lambda$ 后，在无穷点分别趋一、零，故 $M_P,M_P'$ 都连续。伸缩后 $L_{S_sP}(t)=L_P(t+s)$ 加一个与 $t$ 无关的常数。

若 $m=0$，场为纯白噪声，(5) 为等式。若 $m\ne0$ 而 $\int_0^1[\log m]_- =\infty$，则由[半轴的非零余项](outer.md#只看两份实投影和窗的范数)，$A_-$ 在整个 $\mathcal A$ 内实稠密。此时 $R_{A_-}(t;x)=\|x\|^2/t$，故 $B_{A_-}=0$，而 $M_P(s)>c_0$，已得严格上界。

## 模的四分之一次幂

余下取非零且对数可积的轴谱。按[因果外因子](outer.md#只用二点作因果分解) $w$，在正频率上乘以 $w(E)/\sqrt\pi$ 即把轴空间酉送到 $L^2(\mathbb R_+,dE)$，$A_-$ 送到平坦的实负时间窗。再用 $E=e^u$，乘 $e^{u/2}$ 转到 $L^2(du)$。按[平坦半轴的谱计算](../axis/outer.md#平坦半轴的带导数)，以 $e^{-i\ell u}/\sqrt{2\pi}$ 作 Fourier 变换，实半轴标准，模算子 $\delta_A$ 是乘子 $e^{2\pi\ell}$。这里只用该文平坦一节，不用它的两端指数条件。

因此 $R_{A_-}(t;x)=\langle x,(t+\delta_A)^{-1}x\rangle$，由谱定理及
$$
           \frac1\pi\int_0^\infty
                       \frac{\lambda}{t+\lambda}\frac{dt}{\sqrt t}
                         =\sqrt\lambda
$$
可知 $B_{A_-}(x)=\|\delta_A^{1/4}x\|^2$。下面直接计算，允许原先未给出定义域。

对 $0<\theta\le\pi/2$，写
$$
       F(u-i\theta)=\pi^{-1/2}
             e^{(u-i\theta)/2}w(e^{u-i\theta})G(e^{u-i\theta}).
$$
因为 $G$ 的相位偏置为 $\pi/4$，
$$
        |G(E e^{-i\theta})|\le|G(E)|,\qquad
                         |G(-iE)|=|G(E)| .                           \tag{6}
$$
实轴上 $F$ 恰是 $x$ 的新坐标。下半平面 Poisson 公式给
$$
 \begin{aligned}
       |w(Ee^{-i\theta})|^2/\pi
         &=\exp\int\log m(Ee^v)d\kappa_\theta(v),\\
       d\kappa_\theta(v)
         &=\frac{\sin\theta}{2\pi}
            \left(\frac1{\cosh v-\cos\theta}
                   +\frac1{\cosh v+\cos\theta}\right)dv.
 \end{aligned}                                                       \tag{7}
$$
这是正负两半频轴换元 $|t|=Ee^v$。每份 $\kappa_\theta$ 都是偶概率，在 $\theta=\pi/2$ 时就是 (4) 的 $\kappa$。因此
$$
      \|F(\cdot-i\theta)\|_2^2
          \le \int_0^\infty |G(E)|^2
                    \exp\int\log m(Ee^v)d\kappa_\theta(v)\,dE ,
                                                                    \tag{8}
$$
在 $\pi/2$ 取等。下一节将给右端一致上界。

说明沿水平线的二次范数给模算子的幂。$F$ 在开带全纯，由 $|w(z)|\le C|1+iz|$ 和 (6) 在整带一致有界，实轴边值可在 $u$ 的紧段按 $L^2$ 取得，见[半轴边值](half.md#法向导数的符号)。对温和分布的 Fourier 变换在 $\ell$ 的紧段内解 Cauchy–Riemann 方程，得到
$$
            \widehat{F(\cdot-i\theta)}(\ell)
                         = e^{\theta\ell}\widehat F(\ell).
$$
具体地 $\partial_\theta F(u-i\theta)=-i\partial_u F(u-i\theta)$，先在内带求导，再由有界性和边值取到两端。沿射线趋实轴的局部 $L^2$ 边值也可直接由下半平面 Poisson 核取得，在 $E$ 的紧正段上高度 $E\sin\theta$ 与 $\sin\theta$ 可比，故 Poisson 平均在该段一致 $L^2$ 有界，先逼近连续边值即可。由 (8) 的有限性，在 $\theta=\pi/2$ 用 Plancherel 即得
$$
                   B_{A_-}(x)=\|F(\cdot-i\pi/2)\|_2^2 .
$$

## 取等的两项

在 $E>0$ 上取密度 $a_v(E)=8\pi |G(E)|^2 m(Ee^v)$，另在一个单点放 $a_v(*)=c_0e^{2v}$。用 $d\tau$ 记 Lebesgue 测度加该点的单位质量，无接触时略去单点。其总量为
$$
           N_v=e^{2v}M_P(-v),\qquad p_v=a_v/N_v .
$$
所以 $c_0$ 加 (8) 右端的 $8\pi$ 倍，正好等于
$$
    \exp\left(\int L_P(-v)d\kappa_\theta(v)\right)
             \int\exp\left(\int\log p_v\,d\kappa_\theta(v)\right)d\tau .
                                                                    \tag{9}
$$
由 $\int v\,d\kappa_\theta=0$，两处 $e^{2v}$ 都没有留下常数。第一因子一致有界，由 $L_P$ 的 Lipschitz 界和核在 $|v|\ge1$ 的共同指数尾即得。第二因子至多一。按[归一化后几何均值的严格性](signed.md#先混合能量再取几何均值)，它还至多为
$$
        1-\frac12\iint\|\sqrt{p_v}-\sqrt{p_{v'}}\|_2^2
                                   d\kappa_\theta(v)d\kappa_\theta(v').
$$
$p_v$ 按 $L^1$ 连续，因 $m$ 单调，任一紧倍率范围可用更大倍率的密度控制。因此在 $\theta=\pi/2$，取等时所有 $p_v$ 相同。于是 $m(E)=cE^p$ 由连续乘法方程得到，$0\le p<2$ 由 (4) 及递增性得到。若有接触质量则同一比例又强制 $p=2$，不可能。这证明了 (5)。

由 (2)、(4)、(5)，平静集上 $\int L_P(-v)d\kappa(v)\ge L_P(0)$，只有纯白和上述纯幂二点可能取等。定义
$$
        K(u)=\int_{v>|u|}(v-|u|)d\kappa(v),
          \qquad D(P)=\frac{\int K(u)L_P'(u)du}{\int K(u)du}.
$$
$K$ 正可积，分布二阶导数为 $\kappa-\delta_0$，$D$ 连续。由 (4) 中的伸缩关系，
$$
           \frac{d}{ds}D(S_sP)
             =\frac{\int L_P(s+v)d\kappa(v)-L_P(s)}{\int K(u)du}.
$$
平静集伸缩不变，故 $D$ 在其每条轨道上不减。若原场不属上述两种，导数在零点严格为正，故 $D(S_1P)>D(P)$。

## 一枚向量张满整根轴

设分离二点为纯幂、无接触，$m(E)=cE^{2\alpha}$，$0\le\alpha<1$。此时 $L_P$ 仿射，(2) 和 (5) 迫使
$$
                       B_{E_-}(x)=B_{A_-}(x).
$$
因 (1) 的预解式差非负且在 $t>0$ 连续，两个预解式的标量值对所有 $t$ 相同。由[图投影差的平方范数](../equality/mean.md#两层正差)，对应的图向量也相同。尤其首槽有
$$
                     R_{E_-}(t)x=R_{A_-}(t)x
                                 \qquad(t>0),                        \tag{10}
$$
这里 $R_L(t)$ 表示 (1) 对应的正算子。即使 $E_-$ 含有复退化部，仍有[等权图的函数演算](../equality/compression.md#压缩的模读数与虚幂)
$$
             R_L(t)=R_L(1)(1+(t-1)R_L(1))^{-1}.
$$
在 $t=1$ 逐阶求导，便知 $R_{E_-}(1)$ 与 $R_{A_-}(1)$ 的各次幂在 $x$ 上相同。

现在取 $w(E)=\sqrt{\pi c}(iE)^\alpha$，它有[平坦半轴的满射性](projection.md#两个半轴恰好正交)。在 $u=\log E$ 坐标对 $F$ 作 Fourier 变换，除非零常数外得到
$$
             e^{-i\pi z/4}
                    \frac{\Gamma(z)\Gamma(3/2-z)}{\Gamma(3/2)},
                        \qquad z=\alpha+1/2-i\ell .
$$
这是 Beta 积分，将正实射线转到辐角 $\pi/4$ 即可，因 $0<\Re z<3/2$。该函数处处非零。而 $R_{A_-}(1)$ 是严格单调的乘子 $(1+e^{2\pi\ell})^{-1}$。故 $x$ 对其多项式作用为循环向量，理由是把 $|\widehat F|^2d\ell$ 推至 $[0,1]$ 后多项式在二次范数中稠密。由 (10) 得 $R_{E_-}(1)$ 在整个 $\mathcal A$ 上恰为 $R_{A_-}(1)$。

对所有 $y\in\mathcal A$，有
$$
          2\langle y,R_L(1)y\rangle
                      =\|p_Ly\|^2+\|p_L(iy)\|^2 .
$$
所以两份实投影都没有增益。由[过去锥的轴上压缩与全词相位](outer.md#全词与低能端)，得全部分离磁矩共形。$\alpha=0$ 也可直接用[调和性判别](../axis/lower.md)。没有接触项，故给出磁场律伸缩。纯白噪声本身不动，(3) 证毕。

若将 (2) 限为对[每次只加一份自伴单项词](poisson.md#每次只添一份单项词)的 $L=A_-+\mathbb R P_0\Omega$ 使用，则 (5) 仍给同一二点比较。纯幂时对每个这样的 $L$ 单独作 (10)，得 $p_L|_{\mathcal A}=p_{A_-}|_{\mathcal A}$。因而 $P_0\Omega$ 压到 $\mathcal A$ 后属于 $A_-$，由实闭张成即得相同的轴上压缩。可只取总角荷 $\pm1$ 部分。

## 原格与极限次序

正热表示为
$$
       x=\frac1{\Gamma(3/2)}\int_0^\infty
                   t^{1/2}e^{-t}e^{-t e^{i\pi/4}H}\phi^1(0)\Omega\,dt .
$$
该式先限制 $\epsilon<t<T$，再在轴谱二次范数中去掉截断。截断积分的谱函数模至多 $C(1+E)^{-3/2}$，平方按 $m(E)dE$ 可积。由[真实复热隙和边界](../stress/heat.md#复隙与边界)，固定截断和任意给定磁词的 Gram 表可从原格同一转移的复热准备取极限。无需原格的高能尾一致可积，尤其允许从高能逃逸形成接触项。

对 (1) 的 $t$ 积分先限在 $[1/n,n]$。用给定的实稠密表前若干项分别在两个槽取最大，包含零向量。先固定这些有限表及热截断取格距极限，再去热截断，再增加表的精度。被积式非负且在此段有共同可积上盖，故得到该段的精确值。最后送 $n\to\infty$ 用单调收敛。不能以固定小 $n$ 的部分积分反推上界失败。本页尚未取得 (2) 所需的物理比较。
