# 高度权一次的迹势与等时次数

**条件定理，研究推导待复核。** 取[等时磁多项式](equal.md)和[应力迹的中面乘法表示](../pruning/potential.md)的三维自由 XY、$\beta_\chi$、W、U、H 和单盒检验。对支撑互离的等时磁词，迹势有一个弱 Poisson 等式。其与磁词的时间差之积还给出完整的等时反对称型。这里先撤势的两端截断，再取时间导数。

## 两种时间差

$A,B$ 为时间零的实磁词，次数分别为 $n,m$，每腿用光滑紧支平面密度，所有不同腿的支撑两两有正距。允许空词。记 $\tau_s$ 为移至高度 $s$，$P_s=e^{-sH}$ 为完整面上的条件半群，$N$ 在齐次词上按次数相乘。对有限线性组合逐项使用，只把 $N$ 当作所列多项式表达式上的操作。写
$$
    \theta=\operatorname{tr}T,\qquad c_0=3\lambda+\Delta,\qquad
    v_{\epsilon,R}=-2\int_\epsilon^R\!\!\int_{|x|_\infty<R}
                                     z\,u_z(x)\,d^2x\,dz
$$
如[等时通量](../pruning/flux.md)及[二阶向量](../pruning/potential.md#反射空间的实现)。在期望中写 $v$ 表先令 $\epsilon\downarrow0,R\uparrow\infty$ 的配对极限，$\tau_s v$ 同样理解，$v$ 本身未被当成一枚二阶变量。

有
$$
 \boxed{\qquad
       \lim_{s\downarrow0}\frac1s E[v(1-P_s)A]
                                   =c_0 E[N A].
       \qquad}                                                       \tag{1}
$$
以及
$$
 \boxed{\begin{aligned}
     \lim_{s\downarrow0}\frac1s E[(\tau_s v-v)(\tau_s A)B]
            &=D_{\rm mag}(A,B)+c_0 E[(NA)B-A(NB)],\\
     \lim_{s\downarrow0}\frac1s E[(\tau_s v-v)(\tau_s A-A)B]
            &=D_{\rm mag}(A,B)+2c_0 E[(NA)B].
       \end{aligned}}                                                \tag{2}
$$
$D_{\rm mag}$ 按[同面一次项](equal.md#等时乘法的双交换子)的次序。与[夹在热预测之间的一次磁腿](../pruning/potential.md#结论)相比，(2) 允许两边本身都是等时多项式，各自任意固定次数。这里仍须留不同腿的切向正隙。若 $A$ 是一枚线性磁迹，$D_{\rm mag}(A,B)=-\ell(B,A)$，与前文符号一致。

## 先取势的配对

为不混淆接触项，令
$$
    Y_s=A\,(\tau_{-s} B),\qquad
    T_s(x,z)=\langle\theta(x,z)Y_s\rangle ,
$$
$T_s$ 只表示离开各腿的函数，在开半空间积分时不包括接触测度。以下用 $\int$ 表在所列高度范围和整个切向平面按 $d^2x\,dz$ 积分。对 $0\le s\le1$，$(1+|z|)T_s$ 绝对可积，且在 $s\downarrow0$ 时一阶收敛到 $(1+|z|)T_0$。

确实在每个互离的紧支窗附近，[单磁腿融合 (1)–(2)](../separated/sensor-ward.md#伸缩与单磁腿)的领先张量在取迹时为零。距一枚源点为 $d$ 时余项由 $C d^{-3+\zeta}$ 上盖，有固定 $\zeta>0$，其余外词与这条腿留一致正距。先对每个源点积分再对窗平均，在各源位置半径 $\rho$ 球中的贡献一致为 $O(\rho^\zeta)$。若删除的是 $\rho$ 宽高度带，也可以先删略大的小球再在余下紧集上令带宽趋零。远端用[无穷远 (4)](../separated/moment.md#无穷远的估计)，其 $|y|^{-3-2\Delta}$ 乘对数幂可再乘一次 $|y|$。所需磁词有统一的支撑和固定高矩。其余地方用分离点的连续性及有界收敛。以上也允许先把各平面窗作法向磨平，在各小球内使用同一融合估计再撤去。由此可应用[带接触 Ward 式 (3)、(4)](../separated/sensor-ward.md#一般速度与接触)得到
$$
 \begin{aligned}
          \int T_s &=-c_0(n+m)E[Y_s],\\
     2\int z T_s-2s c_0 m E[Y_s]&=- B_s(A,B) \qquad(s>0).
 \end{aligned}                                                       \tag{3}
$$
这里 $B_s$ 是[两面配对](limit.md#连续性与两面的特殊情形)。因它把 $B$ 放在正高度，而 $Y_s$ 把 $B$ 放在负高度，法向特殊共形导数在反射下变号。第二行只计负侧 $m$ 条腿的接触，其高度恰为 $-s$。特别地
$$
             2\int_{z>0} T_0
                 =2\int_{z<0} T_0=-c_0(n+m)E[AB].                 \tag{4}
$$

按 $v$ 的定义，若 $B=1$，则
$$
       E[v P_s A]=-2\int_{z>s}(z-s)T_0,\qquad s\ge0.                \tag{5}
$$
这是因为正高度的迹向量配 $P_s A$ 时可将 $A$ 置于高度 $-s$，再平移整组。$s=0$ 时同样只取正侧的普通迹函数。对有限截断，这是由 $P_s u_z(x)=u_{z+s}(x)$ 和反射配对得到，撤截断用上面的绝对可积性。右差商 $\{E[v A]-E[v P_s A]\}/s$ 因此趋于 $-2\int_{z>0}T_0$，由 (4) 即得 (1)。可见 (1) 的意义不需要 $A\in\operatorname{Dom}H$。

## 负侧改用同一个迹函数

重新允许 $B$ 非空。利用整面分隔以及将 $z=0,-s$ 互换的反射，
$$
 \begin{aligned}
       E[v\, A P_s B]&=-2\int_{z>0} z T_s,\\
       E[v\, B P_s A]&=\phantom{-}2\int_{z<-s} (z+s) T_s .
 \end{aligned}                                                       \tag{6}
$$
第一行将迹向量的体内近似取在正侧，$A$ 可由零面读出，负侧的 $B$ 用条件预测。第二行把 $A,B$ 对调，再映射 $z\mapsto-s-z$。当截断固定时只使用分离处的迹向量，撤截断仍由绝对可积性。

$\tau_s v$ 配 $(\tau_s A) B$ 等于第一行，$v$ 配 $(\tau_s A) B$ 等于第二行。两式相减并用 (3) 得到精确的等式
$$
 \begin{aligned}
       E[(\tau_s v-v)(\tau_s A)B]
         ={}& B_s(A,B)-2s c_0 m E[Y_s]\\
            &-2s\int_{z<-s}T_s+2\int_{-s<z<0} z T_s .
 \end{aligned}                                                       \tag{7}
$$
最后一项除以 $s$ 后趋零，因带中 $|z|/s\le1$ 且 $T_s\to T_0$ 在一阶成立。倒数第二项除以 $s$ 趋于 $c_0(n+m) E[AB]$。由 $B_s(A,B)/s\to D_{\rm mag}(A,B)$，得 (2) 第一行。又因
$$
           E[(\tau_s v-v)AB]=-E[v(1-P_s)(AB)],
$$
再用 (1) 即得第二行。

这两条公式给有限差分意义的梯度配对。它们未证明 $c_0=0$，也未把 $v_{\epsilon,R}$ 在二阶中作为有界族。尤其[迹势的精确对数项](../pruning/potential.md#对数费用)仍须另行处理。
