# 等时直线阵列的低能重叠和有限区间松弛

**条件定理，研究推导待复核。** 此处另用[全部整数点核的旋转 (1)](../radial/rotation.md#结论)，尤其依赖该页所列的待复核管内估计。只需所给 $2k$ 点纯核在时间和第一空间坐标平面内可转动。取真实 GG 连续单侧真空，质量平方增量任意。下文不使用零荷空间由磁通真空生成的断言。

## 等时制备

$k\ge2$，$b_j\ne0$ 为固定整数，$j=0,\ldots,k-1$。在同一张底面、位置 $j x$ 放 $b_j$，时间 $r$ 后同位置放 $-b_j$。第二空间坐标一直取零。令
$$
  S(r,x)=\int e^{-(r-2a)E}\,d\nu_x(E),\qquad
  l=m_{\sum b_j},\qquad M=\sum m_{b_j}.
$$
$\nu_x$ 用各端预留固定 $a>0$ 的制备，支在 $[l,\infty)$。给 $\epsilon>0$。则
$$
  \boxed{\quad
      \int_1^2 -\log\nu_{Dw}([l,l+\epsilon])\,dw
                                            \le C_\epsilon D
                      \qquad (D\text{ 充分大}).
      \quad}                                                        \tag{1}
$$
配合[错时上界 (4)](shear.md#低于各列之和的能带)，若 $l+\epsilon<M$，这里的平均对数费用恰为 $D$ 阶，低能谱没有在比列距更高的幂阶上消失。

记 $E(r,x)=-\partial_r\log S(r,x)$，$\mathcal V=\partial_r^2\log S$。进一步，
$$
  \boxed{\begin{aligned}
      &\lim_{D\to\infty}\int_1^2 |E(R_D,Dw)-l|\,dw=0
                                       &&(R_D/D\to\infty),\\
      &\lim_{\delta\downarrow0}\limsup_{A\to\infty}\limsup_{D\to\infty}
       \int_1^2 \left|\int_{\delta D}^{A D}\mathcal V(r,Dw)\,dr
                                  -(M-l)\right|dw=0 .
  \end{aligned}}                                                     \tag{2}
$$
只平均**横向点距**。作为比较，[一般的有限时段公式](capture.md#读数)不要求点核旋转，但在那里还要让各枚点在同组内部错开小的传播时间。这里的全部间隔均为实际物理间隔。没有给单个指定 $w$ 的一致误差。

## 转平一组点

用距原反射面 $a+js$、横向位置 $j x$ 的一组点制备 $V(s,x)$，设 $P_\lambda$ 是总荷空间的 $[0,\lambda]$ 投影。对 $\lambda>l$ 以及任意固定 $0<\alpha<1/8$，
$$
    \int_1^2\int_{1/2}^2
           \log\frac{C_0}{\|P_\lambda V(\alpha D v,D u)\|}\,du\,dv
                        \le C_{\alpha,\lambda} D .
                                                                    \tag{3}
$$
这是[两个能带的重叠 (2)](capture.md#两个能带的重叠)的第二项。其证明对这里的不同整数荷完全相同，固定 $s_0>4a$ 且 $x=0$ 时纯点表均互异，故相应的投影非零。沿原时间的解析传播可用每段各自的荷空间，横向 $u$ 积分允许任何正紧区间。$C_0\ge1$ 统一上控 $\|V\|$，使被积量非负。

取 $s=\alpha D v$，$z=D w$，$1\le v,w\le2$，$x=\sqrt{z^2-s^2}$。令 $\cos\gamma=x/z,\ \sin\gamma=s/z$。在 (3) 中换 $u=x/D$ 可知
$$
         U(v,w)=\log\frac{C_0}{\|P_\lambda V(s,x)\|},\qquad
               \int_1^2\int_1^2 U(v,w)\,dv\,dw\le C_{\alpha,\lambda}D .
$$
确实 $u\in[1/2,2]$，Jacobian 有共同上下界。

把不等时向量同自己以额外传播 $R>0$ 配对。其下端点可写为 $(t,y)=(-a-js,jx)$，上端为 $(R+a+js,jx)$，按反射各取相应符号。将时间轴改成 $t'=t\cos\gamma+y\sin\gamma$。下端点全在 $-a\cos\gamma$ 时刻，横向间隔恰为 $z$。上端各点到该时刻的距离为
$$
                         (R+2a+2js)\cos\gamma.
$$
给任意充分大的 $T$，令 $R=T/\cos\gamma-2a$。在下端与最近上端中间作时间反射，Cauchy–Schwarz 给
$$
 \begin{aligned}
    \|P_\lambda V(s,x)\|^2\,e^{-\lambda R}
     &\le (V(s,x),e^{-R H} V(s,x))\\
     &\le S(T,z)^{1/2} C e^{-lT/2}.
 \end{aligned}                                                       \tag{4}
$$
上半向量范数的估计只在距离最近点的空带使用总荷谱底，保留各点的固定余量。它们沿转后时间相邻间距 $2s\cos\gamma$，足够使用[有界单点板](../bound/sandwich.md#结论)，所有横向错位都是酉平移。下半反射平方正是等时 $S(T,z)$，整体反号不改变配对。

取 $\lambda>l$ 足够近，再取 $\alpha>0$ 足够小，使所有 $\gamma$ 均有 $2\lambda/\cos\gamma-l\le l+\epsilon/2$。于是
$$
             S(T,z)\ge c\, e^{-4U(v,w)-(l+\epsilon/2)T}.
$$
另一方面 $\nu_z$ 的总质量一致有界，由[双点板](shear.md#同一个复错位)按横轴传播即可。因此 $[l,l+\epsilon]$ 以上谱对 $S(T,z)$ 的贡献至多 $C_\epsilon e^{-(l+\epsilon)T}$。在 $U$ 有限的每个位置取 $T=C_\epsilon'(1+U)$，常数足够大，以上尾部就不超过下界的一半。由低能带读数至多为 $e^{-l(T-2a)}\nu_z([l,l+\epsilon])$ 得
$$
         -\log\nu_z([l,l+\epsilon])\le C_\epsilon''(1+U(v,w)).
$$
左边不读 $v$，积分即得 (1)。允许 $T$ 逐点选择是因为 (4) 没有对传播时间的上限。

## 两端的割线

记 $f(r,x)=-\log S(r,x)$。由 (1) 及总质量有界，
$$
      \int_1^2 E(A D,Dw)\,dw
                 \le l+\epsilon+\frac{C_\epsilon}{A}
                       \qquad(A\ge1,\ D\text{ 充分大}).
$$
确实 $f(2a,x)$ 有统一下界，再用凹性及 $[2a,AD]$ 割线。因 $E\ge l$，得 (2) 第一行，且在相同次序下 $f(R_D,Dw)/R_D$ 也趋于 $l$ 于一范数。

在短端，固定任意 $r\ge4a$，当 $x\to\infty$，
$$
                      S(r,x)\longrightarrow\prod_{j=0}^{k-1} S_{b_j}(r).
$$
这是按横向作转移后每一相邻空带在零荷空间趋于真空投影，见[固定时间的投影](capture.md#两个能带的重叠)。由固定两时刻的凹割线再送时刻到无穷，有 $E(\delta D,Dw)\le M+o(1)$ 和 $f(\delta D,Dw)/(\delta D)\le M+o(1)$，对每个固定 $\delta>0$ 在 $w$ 上一致。反向用 $[\delta D,2\delta D]$ 割线和[错时下界 (1)](shear.md#任意多列)，得 $E(\delta D,Dw)\ge M-CM e^{-c/\delta}-o(1)$。在 $r$ 上积分方差即得 (2)。

## 只需要单位点

令 $b_j=1$，记
$$
       Y_k(\delta,A,D)
          =\frac1k\int_1^2\int_{\delta D}^{A D}
                                      \mathcal V(r,Dw)\,dr\,dw .
$$
于是
$$
    m_1-h_*=\lim_{k\to\infty}
       \lim_{\delta\downarrow0}\limsup_{A\to\infty}
                                  \limsup_{D\to\infty}Y_k(\delta,A,D).
$$
内层上极限都可以改为下极限。若 $m_1>0=h_*$，则对每个 $\eta>0$，$k$ 充分大后有一段固定的形状比 $[\delta,A]$，使全部充分大的 $D$ 上，$Y_k>(1-\eta)m_1$。反向若能证明某个 $\eta>0$ 及无界多个 $k$ 满足
$$
       \sup_{0<\delta<A<\infty}\limsup_{D\to\infty}
          \frac{Y_k(\delta,A,D)}
                {[-\partial_r \log S_1(r)]_{r=D}}
                    \le1-\eta ,
$$
则 $m_1>0$ 给 $h_*\ge\eta m_1$。只用等时点列在各自尺度下的分离读数即可检验。此处各 $k$ 的常数、充分大距离及适用形状比都可以不同。
