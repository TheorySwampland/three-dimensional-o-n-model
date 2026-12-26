# 稀疏点列在有限传播区间释放的能量

**研究推导，待复核。** 接[相邻列的共同复错位](shear.md#同一个复错位)及[长时松弛](release.md)。仍取原 GG 的任一实质量、任一单侧连续点词真空。$k\ge2$ 与 $b\ge1$ 先固定。这里把方差积分的上端从无穷改为列距的常数倍，代价是在每组点中给相邻两点留一份小的时间差，并在一个明确的矩形上平均。常数不要求对 $k$ 一致。

## 读数

取[点板](../bound/sandwich.md#结论)的固定正余量 $a$。取 $D>0$，$0<\alpha<1$，令
$$
             x=D u,\quad s=\alpha D v,\qquad 1\le u,v\le2 .
$$
在横坐标 $(jx,0)$、时间 $a+js$ 处放荷 $b$ 的点，$0\le j<k$。这给一个反射向量 $V(s,x)$。与相反端配对并在两端间再推进 $r$，令
$$
   C(r;s,x)=\big(V(s,x),e^{-r H_{kb}} V(s,x)\big),\quad
   E=-\partial_r\log C,\quad \mathcal V=\partial_r^2\log C .
$$
荷的整体反号约定对谱底无影响。$C$ 为全部 $2k$ 枚定标点的实际配对，第 $j$ 对点的距离为 $r+2a+2js$。用 $\|\cdot\|_1$ 表对 $(u,v)\in[1,2]^2$ 的一范数。则
$$
  \boxed{\quad
    \lim_{\delta\downarrow0}\limsup_{\alpha\downarrow0}
          \limsup_{A\to\infty}\limsup_{D\to\infty}
      \left\|
        \int_{\delta D}^{A D}\mathcal V(r;s,x)\,dr
                   -(k m_b-m_{kb})\right\|_1=0 .
        \quad}                                                       \tag{1}
$$
特别，取 $b=1$，再除以 $k$ 送 $k\to\infty$，得到 $m_1-h_*$。在 $m_1>0=h_*$ 的假设下，任给损失比例 $\eta>0$，取 $k$ 足够大，有一份固定的 $0<\alpha<\delta<A<\infty$，使所有充分大 $D$ 上，除面积至多 $\eta$ 的参数外，每列实际下降量超过 $(1-\eta)m_1$。这里取大 $k$ 后才选三个比例，故不声称松弛所需的倍数对点数一致。

## 两个能带的重叠

记 $P_\lambda$ 为 $H_{kb}$ 的 $[0,\lambda]$ 投影。对每个固定 $\epsilon>0$，有
$$
 \begin{aligned}
   \int_{[1,2]^2}-\log\|P_{k m_b+\epsilon}V(s,x)\|\,du\,dv
                                   &\le C_\epsilon(1+\alpha D),\\
   \int_{[1,2]^2}-\log\|P_{m_{kb}+\epsilon}V(s,x)\|\,du\,dv
                                   &\le C_{\epsilon,\alpha}(1+D).
 \end{aligned}                                                       \tag{2}
$$
第一项的常数独立于 $\alpha$。$\alpha D$ 充分大即可。向量范数有与参数无关的上界，故负对数的负部不成问题。第二项结合[低能权的指数上界](shear.md#低于各列之和的能带)的下述变形，表明有严格束缚时，选定短能带在这类稀疏制备中的对数损失恰为列距阶。

只需一个标量事实。对单位盘上 $|f|\le1$ 的全纯函数，任给 $0<r_0<1$ 及盘内 $z_*$，
$$
          \int_{-r_0}^{r_0}-\log|f(y)|\,dy
                       \ \le \frac{C_{r_0}}{1-|z_*|}
                                             (-\log|f(z_*)|).
                                                                    \tag{3}
$$
可假设 $f(z_*)\ne0$。对半径 $R$ 略小于一的无零点边界盘，在内部按每个零点 $\lambda$ 减去 Green 函数
$\log|(R^2-\bar\lambda z)/(R(z-\lambda))|$，重数照计，余下为非负调和函数。余项由 Harnack 从 $z_*$ 到原点再到实段控制。取 $R>(1+|z_*|)/2$，且 $R$ 比 $r_0$ 大固定余量。靠近实段的各个零点，其 Green 函数的实段积分因对数可积而有共同上界。模大于某固定 $r_1\in(r_0,R)$ 的零点则先从原点用 Harnack 给上界 $C(R-|\lambda|)$。两种情形在 $z_*$ 的值都至少为 $c(1-|z_*|)(R-|\lambda|)$，由
$$
  1-\left|\frac{R(z_*-\lambda)}{R^2-\bar\lambda z_*}\right|^2
       =\frac{(R^2-|z_*|^2)(R^2-|\lambda|^2)}
                       {|R^2-\bar\lambda z_*|^2}
$$
立即得到，故可逐项求和。

沿原时间方向作点板拼接，$V$ 是 $k$ 张固定宽度的板，在相邻板之间用
$$
                        e^{-(s-2a)H+i x P}
$$
相连，$P$ 指第一横向动量。按[速度一](../mass/addition.md#尖锥常数)在 $\Re s>2a+|\Im x|$ 一致有界全纯。取固定 $s_0>4a$。因此有两条 (3) 的用法，对任一投影 $P_\lambda$ 皆可。记
$U(s,x)=-\log(\|P_\lambda V(s,x)\|/C_0)$，$C_0$ 是前述统一上界。用测试处的单位向量将投影向量标量化，在其它点用向量范数不小于标量模，得
$$
 \begin{aligned}
     \int_1^2 U(\alpha D v,x)\,dv
                       &\le C\alpha D\, U(s_0,x) \qquad(x\text{ 实}),\\
     \int_1^2 U(s,D u)\,du
                       &\le C_\alpha U(s,0)
                         \qquad(\alpha D\le s\le2\alpha D).
 \end{aligned}                                                       \tag{4}
$$
第一行在右半平面用 $(s-2a)/(\alpha D)$ 后作单位盘变换，$s_0$ 到盘边的距离与 $1/(\alpha D)$ 同阶。第二行用 $x/D$ 的固定条带 $|\Im (x/D)|<\alpha/2$，双曲正切送往单位盘，锚点为零，积分段及 Jacobian 均按给定 $\alpha$ 计。锚点范数为零时不等式按无穷读。

用 $\lambda=m_{kb}+\epsilon$，在 $x=0,s=s_0$ 的 $k$ 枚点仍全互异。由[每份纯表看见谱底](../current/visible.md#能带与全部端点形状)有 $U(s_0,0)<\infty$。先对 $x$ 用 (4) 第二行，随后在零横距用第一行，得 (2) 的第二式。此处若只在固定 $x$ 有低能带正权而没有复错位的共同界，就得不到 $D$ 的一次幂。

再用 $\lambda=k m_b+\epsilon$。对每个固定 $r\ge0$，
$$
         C(r;s_0,x)\longrightarrow
                        \prod_{j=0}^{k-1} S_b(r+2a+2js_0)
                         \qquad (x\to+\infty).
$$
确实按横向 $x$ 作转移，每一列是有界的零荷双点板，同[两点同列](shear.md#同一个复错位)，板宽可换成 $2a/5$。相邻板间的传播算子在中性扇区强趋于真空投影，由[中性表聚类](../mass/addition.md#中性表聚类)给零能量部分只有真空。点数固定，逐个取极限。因而在变量 $e^{-H_{kb}}\in[0,1]$ 上，全部非负整数矩收敛到右侧相应的谱卷积读数。该极限谱的能量下端为 $k m_b$，故 $U(s_0,x)$ 对全部充分大 $x$ 一致有界。用 (4) 第一行即得 (2) 的第一式。

## 传播割线

写 $f(r)=-\log C(r;s,x)$，$m=k m_b$，$l=m_{kb}$。按时间正谱，$f$ 凹且 $f'(r)\ge l$。因 $\|V\|$ 一致有界，$f(0)\ge-C$。在 (2) 的两个能带上各保留正谱得
$$
 \begin{aligned}
    \int f(r)\,du\,dv&\le(m+\epsilon)r+C_\epsilon(1+\alpha D),\\
    \int f(r)\,du\,dv&\le(l+\epsilon)r+C_{\epsilon,\alpha}(1+D).
 \end{aligned}                                                       \tag{5}
$$
从 $[0,AD]$ 的割线估计
$$
       \|E(AD;s,x)-l\|_1
                   \le \epsilon+\frac{C_{\epsilon,\alpha}(1+D)}{AD}.
                                                                    \tag{6}
$$

短端再用[错时法](shear.md#同一个复错位)。将各列连同两端平移 $jz$。原时间的竖边只需取在 $\Re z=\pm(r+2(k-1)s+4a)$，此时相邻两列的时间段已互离并留板余量。列内每次传播长度 $r+2js$，至少是 $r$。横向上各列为时间相距 $r+2a+2js$ 的两点，对应横板一致有界。沿用同一调和测度得
$$
       f(r)\ge
          m r\,\omega\!\left(\frac{x-2a}{r+2(k-1)s+4a}\right)-C
                                   \qquad(r\ge4a).                \tag{7}
$$
特别对 $m>l$ 和 $0<\epsilon<m-l$，先取小的固定 $\delta$，再取 $\alpha$ 充分小，代 $r=\delta D$，(7) 的主项系数严格高于 $l+\epsilon$。和低能带对 $C$ 的贡献比较，得到 $\|P_{l+\epsilon} V\|\le C e^{-c_\epsilon D}$，与 (2) 的平均对数下界同阶。

最后取 $R=\delta D$，对 $r=R,2R$，分别将 (5) 第一式和 (7) 合并，得
$$
       \limsup_{\alpha\downarrow0}\limsup_{D\to\infty}
               \|f(r)/r-m\|_1
                   \le\epsilon+C m e^{-c/\delta}.
$$
确实负部由 (7) 逐点控制，正部用均值再加负部。由 $E(R)\le(f(R)-f(0))/R$ 和 $E(R)\ge(f(2R)-f(R))/R$ 得
$$
       \lim_{\delta\downarrow0}\limsup_{\alpha\downarrow0}
           \limsup_{D\to\infty}\|E(\delta D)-m\|_1=0 ,
$$
这里对任意固定 $\epsilon>0$ 使用上述估计，最后送零。减去 (6)，用 $\partial_r E=-\mathcal V$，即得 (1)。

## 有限区间的充分条件

将 (1) 用在 $k=2,b=2^j$，令 $b$ 上标注明所用的单点荷。若有 $0\le \lambda_j<1$、$\sum_j\lambda_j<\infty$，使每个 $j$ 有
$$
 \limsup_{\delta\downarrow0}\limsup_{\alpha\downarrow0}
    \limsup_{A\to\infty}\limsup_{D\to\infty}
 \frac{\displaystyle
          \int_1^2\int_1^2\int_{\delta D}^{A D}
                            \mathcal V^{(b)}(r;s,x)\,dr\,du\,dv}
       {\displaystyle 2[-\partial_r\log S_b(r)]_{r=\delta D}}
                          \le\lambda_j ,
$$
则 $m_1>0$ 蕴含 $h_*>0$，由[两列的乘积判据 (6)](release.md#只用两列的检验)。这里只用有限物理间隔的四点和二点，没有无穷时间尾积分。缺口是对 $j$ 的可和性和逐级严格小于一，(1) 自身没有给出它们。
