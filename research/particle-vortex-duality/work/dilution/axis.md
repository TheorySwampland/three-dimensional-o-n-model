# 一对单点的距离差与两相参数

**分析定理，研究推导待复核。** 接[单点的第二重放大](window.md)。给原 GG 物理费用 $A=A(t,\cdot)$，任意实质量平方增量 $t$，固定 $b>0$。置
$$
           M_{A,b}(T)=\min\mathcal I_{b(\delta_0-\delta_{T e_1})},
           \qquad
           \Delta_{A,b}(T,\lambda)=M_{A,b}(\lambda T)-M_{A,b}(T)
\quad(\lambda>1).
$$
每个位置只有一个点荷。$\Delta$ 自动消去点荷独立的全部加法常数。记 $C=c_e^2$，$W=w_{t+}$ 是右侧真空的零质量原子，$h=h_*(t)$ 是恒磁源平台半宽。

## 结论

$M_{A,b}$ 在 $(0,\infty)$ 严格递增、凹。固定 $\lambda>1$，有
$$
 \boxed{\begin{aligned}
       \Delta_{A,b}(T,\lambda)&\asymp_\lambda
                                    T^3 A(t,bT^{-2}e_1),\\
       (M_{A,b})'_\pm(T)&\asymp T^2 A(t,bT^{-2}e_1).
 \end{aligned}}                                                    \tag{1}
$$
常数对 $T,b,t$ 及物理参数统一。两个单侧导数分别满足第二式。另有
$$
 \boxed{\begin{aligned}
     \lim_{T\to\infty}\frac{\Delta_{A,b}(T,\lambda)}{T}
                           &=(\lambda-1)h b,\\
     \lim_{T\to\infty} T\Delta_{A,b}(T,\lambda)
                           &=\frac{(1-\lambda^{-1}) b^2}{4\pi C W}.
 \end{aligned}}                                                    \tag{2}
$$
$W=0$ 时第二个极限为正无穷。相应的 $(M_{A,b})'_\pm(T)$ 趋于 $h b$，$T^2(M_{A,b})'_\pm(T)$ 趋于 $b^2/(4\pi C W)$。在两个参数都为零的情形，距离差严格低于线性阶而严格高于反距离阶。固定一个 $\lambda>1$ 即可作这些判别。例如 $\Delta_{A,b}(T,\lambda)$ 有正下界及有限上界，恰等价于原点 $A(t,x e_1)\asymp x^{3/2}$，或 $G(t,x e_1)\asymp x^3$。

在[固定 $T$ 的单点大荷输入](window.md#测度的读法)下，取同模反荷 $\pm n$，$n/L^2\to b$。物理距离分别取 $LT$ 和 $L\lambda T$。每组都先按该输入送内层极限，在同一真空中
$$
       \lim_{\rm in} \frac1{L^3}\log
                 \frac{z(q_{LT})}{z(q_{L\lambda T})}
                              =\Delta_{A,b}(T,\lambda).
$$
所以两项 (2) 来自同一种配分比，仅改变它的外层倍率。此处的 $W$ 不需当层零动量留数收敛，$h$ 也只定位[大荷单位谱底](../current/width.md#结论)。

## 对穿过点间的平面折叠

先令 $B$ 遍历[归一曲线 (1)](spine.md)，对 $0,D e_1$ 上的单位反号点对记 $m_B(D)=\min E_B$。它处处有限，正半轴内局部有下界。取 $0<p<D$。对任一有限费用测度 $v$，在平面 $x_1=p$ 左边取开半空间限制 $u$。设 $R$ 是镜像，令 $R_*u$ 兼取向量的正交推前。则
$$
                     \operatorname{div}(u-R_*u)
                            =\delta_0-\delta_{2p e_1}.
$$
确实测试函数 $\phi-\phi\circ R$ 在平面上为零，可从左侧向内一层宽度 $\epsilon$ 的带逐渐截到零。截断后梯度一致有界，收敛到开半空间内的原梯度并在平面上恒为零，对局部有限测度可传极限。故即使原测度给平面正质量也可用。右边同理。两侧折叠后的费用之和至多是原费用的两倍。体积密度的模及奇异质量在刚性推前和反号下均不变，平面上舍去的费用非负，端部扣项精确各重复一次。由此
$$
                    2m_B(D)\ge m_B(2p)+m_B(2D-2p).
$$
中点凹且局部有下界，故凹。$D>2$ 时 $m_B(D)\ge0$，因各单位球互离。凹函数在无穷远有下界，故非降。

## 排除平段

记 $g=x/(4\pi |x|^3)$，$W_B$ 是单端单位荷的[径向扣项](spine.md#允许测度集中)。由每侧球壳下界，
$$
                     m_B(D)\ge 2 W_B(1,D/2)\qquad (D>2).           \tag{3}
$$
若 $W_B(1,\infty)=\infty$，非降凹函数无平段。若它有限，则取 $D/2$ 左侧的 $g$，按前节反射得到试场。原场只有零处的正荷，反射后多出所需的负荷。这给任意 $D>0$ 的严格上界
$$
         m_B(D)\le2W_B(1,\infty)
                        -2\int_{x_1>D/2} B(g)\,dx
                   <2 W_B(1,\infty).
$$
合 (3)，$m_B$ 在任何有限点都小于无穷远极限，故仍然严格递增。特别有
$$
                \lim_{D\to\infty}m_B(D)=2W_B(1,\infty).
$$
依赖 $B$ 的这一论证传至未经归一的 $A$ 也成立，且将单位荷换成 $b$ 只需把 $v$ 除以 $b$，将 $A$ 换成 $A(b\,\cdot)$。因而 $M_{A,b}(\infty)$ 有限的充要条件是
$$
                      \int_0^1 A(t,u e_1)\,u^{-5/2}\,du<\infty .   \tag{4}
$$
这判定的是先前内层实验的极小费用，尚未直接控制任何固定磁荷的远距平台。

## 统一距离差

由[归一曲线的紧性和极小值连续性](spine.md#共同紧性与下界)，
$$
        0<\min_B\{m_B(\lambda)-m_B(1)\}
         \le\max_B\{m_B(\lambda)-m_B(1)\}<\infty .
$$
取 $B_{T,b}(s)=A(bT^{-2}s)/A(bT^{-2})$，径向记法省去 $e_1$。由[精确缩放 (1)](window.md#实际单点的第二重缩放)，
$$
     \Delta_{A,b}(T,\lambda)
        = T^3 A(bT^{-2})\big[m_{B_{T,b}}(\lambda)-m_{B_{T,b}}(1)\big].
                                                                    \tag{5}
$$
这里两张表的端部 $H_T$ 完全相同。即得 (1) 第一式。第二式取
$$
     \frac{\Delta_{A,b}(T,\lambda)}{(\lambda-1)T}
                 \le (M_{A,b})'_+(T)\le (M_{A,b})'_-(T)
                 \le \frac{\Delta_{A,b}(T/\lambda,\lambda)}
                               {(1-1/\lambda)T},                   \tag{6}
$$
令 $\lambda=2$，再用[曲线增长界](spine.md)。

式 (2) 第一行由[运输极限 (1)](route.md#结论)相减。第二行在 $W>0$ 时由[交叉项 (2)](residue.md#结论)，$W=0$ 时则用 (1) 及[原点二次比值 (3)](../guard/physical.md#平行四边形)。代回 (6) 并令 $\lambda\downarrow1$，便得单侧导数。最后两幂次的比较先用 (1) 直接读 $A$，再用[恒源与密度的凸共轭](../convex/constant.md#结论)，在充分小的输入下逐项优化即可。若 $A(u)\asymp u^{3/2}$ 或 $G(H)\asymp |H|^3$ 成立，对应共轭极值都落在趋零的邻域内，由凸性及函数在所取小球面上的正下界保证。
