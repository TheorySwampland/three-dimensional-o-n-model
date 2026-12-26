# 任意弱磁密度放大的质量、动量和临界谱率

**研究定理，推导待复核。** 取[连续点单极](spectral.md#谱读数)，固定 GG 参数与连续真空。物理时间 $D=T\sqrt k$，先 $k\to\infty$，再 $T\to\infty$。此页细化了平台半宽为零时[速度 $kD$ 的结论](motion.md)，不交换两步。

## 所有曲线聚点

用[第二重缩放](window.md#实际单点的第二重缩放)的 $B_T,d_T$。也允许将 $d_T$ 替成 $d'_T>0$ 且 $d_T/d'_T\to a\in(0,\infty)$。沿任意 $B_T\to B$ 局部一致的列，置
$$
 \begin{aligned}
          s&=k^{3/2}d'_T,\qquad X=Dm/s,\quad Y=DE/s,\quad Q=DP/s,\\
          F_B(r)&=a\,[m_B(r)-m_B(1)],\qquad b=a B'_+(0),
 \end{aligned}
$$
$m_B(r)$ 是两端单位荷、距离 $r$ 的 $E_B$ 最小值。则 $X$ 和 $Y$ 均有速度 $s$ 的好大偏差，率为
$$
    \boxed{\qquad I(x)=x+\sup_{r>0}\{F_B(r)-rx\}.\qquad}           \tag{1}
$$
$(Y,Q)$ 在 $y\ge|q|$ 的好率为
$$
            I\big(\sqrt{y^2-|q|^2}\big)
                      +y-\sqrt{y^2-|q|^2} ,                       \tag{2}
$$
锥外为无穷。式 (1) 在 $(b,\infty)$ 有限，在 $x<b$ 无穷。零集为 $[F'_{B,+}(1),F'_{B,-}(1)]$。

**证明。** 固定 $T$，由[整条质量带](spectral.md#谱读数)的 (1)，$X,Y$ 的好率均为
$$
       I_T^*(x)=x+\sup_{r>0}\{F_T(r)-rx\},\qquad
          F_T(r)=\frac{M(rT)-M(T)}{d'_T}.
$$
由[单位对的缩放 (1)–(2)](window.md#实际单点的第二重缩放)，$F_T(r)\to F_B(r)$ 在每个 $r>0$ 成立，凹性给开半轴上局部一致。再有 $F_B(r)/r\to b$ 于 $r\to\infty$。确实在 $B$ 本身重作同一缩放，$B(r^{-2}s)/B(r^{-2})$ 仍属[归一曲线族](spine.md)，且 $m_B(2r)-m_B(r)$ 等于 $r^3 B(r^{-2})$ 乘新曲线在 $1,2$ 之间的费用差。奇异测度部分按一次齐次同样换元。后一个差有共同上界，若 $B'_+(0)>0$，新曲线趋于 $s$，其差趋于 $1$，因为单位线段是最小总变差流，径向扣项两距离相消。故弦斜率趋于 $B'_+(0)$，凹性即足够。

于是 $x_T\to x$ 时逐个 $r$ 给下界 $\liminf I_T^*(x_T)\ge I(x)$。取 $r=1/2,2$ 得共同紧性。对 $x>b$，上确界的尾部由凹性后一条斜率小于 $x$ 的固定弦共同截住。在 $0<r<\delta$，由单调性，
$$
              F_T(r)-r x\le F_T(\delta)-\delta x+\delta x .
$$
所以 $\lim I_T^*(x)=I(x)$。$I$ 在 $x=b$ 为其右极限。由共同紧性与下界得闭集上界，开集只需在 $x>b$ 逐点使用下界。零集由在 $1$ 的支撑斜率给出。(2) 再用[从质量到动量](spectral.md#从质量到动量)。这一论证在 $F_B$ 有仿射段或折点时仍可用，尤其能给一次幂曲线的高质量偏离下界。

另有对任意 $\theta<1$，
$$
         \lim_T\lim_k s^{-1}\log \mathbb E \exp(s\theta X)
          =\lim_T\lim_k s^{-1}\log \mathbb E \exp(s\theta Y)
          =-F_B(1-\theta)
$$
由[正谱式 (5)](spectral.md#只用分离点的正谱)即得。故固定阶矩尾部同样受控。当 $F_B$ 在 $1$ 可微，$X,Y$ 及全部矩收敛到 $F'_B(1)>0$ 对应的值，正性用[排除平段](axis.md#排除平段)。于是[中心极限 (3)](motion.md#横向动量的中心极限)成立，$x_*=F'_B(1)$。所有先后取限均指相应上、下极限相合。

## 正则变化

若 $B_T\to s^p$，$1\le p\le2$，则不需再选子列。记 $\gamma=3-2p$，
$$
         f_\gamma(r)=
            \begin{cases}
                (r^\gamma-1)/\gamma,&\gamma\ne0,\\
                \log r,&\gamma=0.
            \end{cases}
$$
则 $F_B(r)=c f_\gamma(r)$，其中 $c>0$，并且
$$
      c=
      \begin{cases}
           a,&p=1,\\
           2a/\sqrt{4\pi},&p=3/2,\\
           a/(2\pi),&p=2 .
      \end{cases}                                                   \tag{3}
$$
事实上同一缩放给 $F_B(ru)=F_B(r)+r^\gamma F_B(u)$，交换 $r,u$ 立得非零 $\gamma$ 的形式。$\gamma=0$ 用连续乘加方程。常数正由严格递增。$p=1$ 由线段。$p=3/2$ 时缩放费用不变，单端的径向扣项改变 $\log r/\sqrt{4\pi}$，共两枚。$p=2$ 用[线性 Coulomb 场](residue.md#计算有限部分)。

$p=1$ 的率是 $x-c$ 于 $x\ge c$，其余无穷。即使 $A(s e_1)/s\to0$，只要 $B_T\to s$，以 $d'_T=d_T$ 仍得这份非退化率。$p>1$ 的率在 $x>0$ 为
$$
 I(x)=\begin{cases}
       x-c/\gamma+(1/\gamma-1)c(x/c)^{-\gamma/(1-\gamma)},
                                          &\gamma\ne0,\\
       x-c-c\log(x/c),&\gamma=0 .
       \end{cases}                                                  \tag{4}
$$
这是取 $r=(c/x)^{1/(1-\gamma)}$。负轴上取无穷，$I(0)$ 在 $\gamma>0$ 时是 $c/\gamma$，其余为无穷。全部幂律的横向动量 $D P/\sqrt s$ 皆有协方差 $c I_2$ 的中心高斯极限。

在[正 Maxwell 留数](residue.md#结论) $W>0$ 情形，$p=2$。取 $d'_T=1/T$，则 $a=1/(2 C W)$，有
$$
                 I(x)=(\sqrt x-\sqrt{1/(4\pi C W)})^2
                                              \qquad (x\ge0).
$$
其零点给的是实际单点带荷态的质量读数，需先送 $k$。不能由此式识别固定荷谱底是否为零。

## 与 XY 的临界读数

若 GG 小源 $G(H)\sim c_* |H|^3$ 于 $H\to0$，凸共轭给 $A(z)\sim a_* |z|^{3/2}$，$a_*=2/(3\sqrt{3c_*})$。取 $d'_T=1$，则 $s=k^{3/2}$，$c=2a_*/\sqrt{4\pi}$。质量和能量的率是 (4) 第二行，联合率用 (2)。

在[自由临界 XY 真谐波](../current/harmonic.md#结论)的条件下，先取每个 $k$ 的实际分离极限。若两边 $c_*$ 相同，上述两份率及横向中心极限在 XY 同样成立。这边 $D>0$ 可随 $k$ 任意变动。确实单位二点为 $S_k(D)=D^{-2L_k}$，由[磁径向大荷首项](../current/stereo.md)得 $2L_k/k^{3/2}\to c$。在平面反射空间中用[同一正谱分解](spectral.md#只用分离点的正谱)，对 $2L_k>1$ 精确有
$$
        DE\sim\operatorname{Gamma}(2L_k,1),\qquad
        Dm\sim\operatorname{Gamma}(2L_k-1,1)
$$
且 $D(E-m)$ 是独立于 $m$ 的参数一指数变量。第一式由时间平移，第二式由 $D S_k(D)$ 的 Laplace 反演，此处无原点原子。两份变量除以 $s$，对数矩母函数按 $s$ 归一都趋于 $-c\log(1-\theta)$，$\theta<1$。导数覆盖正半轴，按[质量带的倾斜证明](spectral.md#任意质量带的下界)得 (4)，再用正谱分解即得其它两项。

此匹配只涉及真实点向量的主阶谱率和横向中心极限。GG 的小源条件及其系数同一性仍待证。XY 端保留共形磁极限、标准柱界和单盒恢复条件。两边的单荷时间谱、次阶系数及全点核都没有由此确定。
