# 只在一份等价的质量形式中保持角向群

**条件定理，研究推导待复核。** 三维零场自由 XY 于 $\beta_\chi$，取[全格距磁极限 W](../normalization.md)。在质量重数空间上改记
$$
           H=\mathsf M^2/4,\quad Q=R^2,\quad K=H+Q,\quad
       E=\operatorname{Dom}\sqrt H,\quad V=E\cap\operatorname{Dom}R .
$$
$R$ 为[外楔交半径](../atlas/causal.md)，和取闭形式。取[向外伸缩](drift.md#一个向外传播条件)中的
$$
        U_t=S_t Z_t,\qquad
        Z_t=e^{-itb}\ (R>0),\qquad Z_t=S_{-t}^0\ (R=0).
$$
要求 $b$ 有自伴实现，在 $\mathcal D$ 上表示一次形式的一半，且 $Z_t$ 双向保持 $E$，在紧时间段的图范数一致有界。不要求该页的严格收缩指数。$S_t,Z_t$ 交换，$S_t$ 为物理伸缩，$Z_t$ 与 $Q$ 强交换。

## 一份参照形式

设有非负闭形式 $A$，也以 $A$ 表对应的自伴算子。取
$$
 \begin{gathered}
       \operatorname{Dom}\sqrt A=E,\qquad cH\le A\le CH,
                       \qquad 0<c\le C<\infty,\\
       A[S_t v]=e^{-2t}A[v],\qquad A[Z_t v]=A[v].
 \end{gathered}                                                     \tag{1}
$$
再设差形式 $D=H-A$ 在有界半径的 $E$ 两槽上满足
$$
       D(e^{-isQ}v,e^{-isQ}w)=D(v,w)\qquad(s\in\mathbb R).           \tag{2}
$$
则全部磁矩共形。这个条件在[角向群的统一界](uniform.md)下成立，此处没有从 W 推出它，也不需要压强或反向曲率上界。关键是只在定义域中承认一份具有精确伸缩的等价能量；最后仍须把它的一枚磁热轨道还原为真实能量的热轨道。

## 参照能量的热算子

记 $K_A=A+Q$。有
$$
     e^{-s K_A}=e^{-q A}U_r e^{-q Q},\qquad
             q=\tanh s,\quad r=-\log\cosh s,\qquad s>0 .              \tag{3}
$$
下面说明为什么[分裂后振子的证明](../weakform/active.md#两个热算子的交换)在此处可用，其中 $H_a=A,\ H_b=0$。以
$$
         L(v,w)=i\{H(Qv,w)-H(v,Qw)\}
$$
记有界半径测试上的一次项。由 (2)，改用 $A$ 给同一形式，且
$$
        A[e^{-isQ}v]=A[v]+sL[v]+s^2 Q[v]\qquad (v\in V).
$$
先用[相位的二次式](drift.md#加权后的一步)，再用等价形式域按大半径截断在 $V$ 逼近。截断的图逼近可由[径向截断](harmonic.md)对 $H$ 取得；相位像的 $A$ 形式上界由非负二次式给出。此式还给 $L$ 在 $V$ 两槽的连续性。由[径向一次项 (4)](drift.md#径向一次项)，
$$
      \partial_t\langle v,U_t w\rangle=iL(v,U_t w)\qquad(v,w\in V).
$$
其证明在正半径段只用一次项的实现，在零端用 $U_t$ 固定该部分及紧时间段图界。因而不须对真实 $H$ 有正的收缩率。

为应用热算子的交换式，给出 $e^{-sA}$ 保持 $V$ 及图强连续性的细节。(2) 意味着
$$
               D(v,F(Q)w)=D(\overline F(Q)v,w)                     \tag{4}
$$
对有界半径上的光滑函数成立，先对指数，再对光滑紧支延伸作 Fourier 积分，在共同有界半径上相位图界至多线性增长。由[质量的乘相位公式](../modular/pencil.md#局部相位的精确系数)，对实光滑 $F(R)$，在零端为常数、无穷远也为常数且 $|F'|\le1$，
$$
           \Re A(e^{-u F(R)}v,e^{uF(R)}v)
                                \ge A[v]-u^2\|v\|^2/4 .
$$
对 $D$ 用 (4)，对 $H$ 用二重交换子的上界，先在有界半径再按图闭包放开。故
$\|e^{uF(R)}e^{-sA}e^{-uF(R)}\|\le e^{su^2/4}$
由热范数的平方求导。以径向段间距离优化 $u$，按[热核到余弦](../action/radial.md#热核的支撑结论)，$\cos(t\sqrt A)$ 对 $R$ 的传播宽度至多 $|t|/2$。于是沿用[余弦的一次交换子和高斯积分](../weakform/curvature.md#把下界用在整条平移轨道上)，$e^{-sA}$ 保持 $R$ 的图域并在零强连续，其任意固定阶时间导数在正时间保持该图域。显然也保持 $E$。另由 (4) 及有界半径图逼近，(4) 对 $F(Q)=e^{-qQ}$ 及 $E$ 中任意两槽成立，因这些高斯是 $E$ 上的有界乘子，对有界 $q\ge0$ 图范数一致有界。

至此 $A[U_t v]=e^{-2t}A[v]$，$U_t^*Q U_t=e^{2t}Q$，弱导数、相位及热图域条件均已具备。[两个热算子的交换 (4)–(5)](../weakform/active.md#两个热算子的交换)按相同证明给
$$
 Q(v,e^{-q A}w)-Q(e^{-q A}v,w)
        =i q L(e^{-q A}v,w)-q^2\langle v,Ae^{-q A}w\rangle .
$$
用到 $L=i[Q,A]$ 时可先给两槽乘半径截断。对直接取热后向量的配对，截断误差按上述有界乘相位界趋零，亦可用刚得到的余弦传播照[曲率图逼近](harmonic.md#用预解式保留曲率符号)作。于是对 $e^{-q A}U_r e^{-qQ}$ 在 $V$ 中作弱微分给生成元 $-K_A$，详见[高斯分解](../weakform/active.md#高斯分解)，得 (3)。

## 磁点的作用和热轨道

取[单分量磁点](oscillator.md#只在一枚磁点上测正振子的谱底) $\gamma$ 和 $d=\Delta-1/2$。在 $E^*$ 中取 $\{Z_t\gamma\}$ 的闭线性包 $\mathcal G$。其上 $S_t v=e^{dt}v,\ e^{-qQ}v=v$，见[在整步上读取磁点](drift.md#在整步上读取磁点)。由 (1)，
$$
          [v,w]=\langle v,e^{-A}w\rangle
$$
给出等价内积。确实 $\langle v,e^{-sA}w\rangle=s^{-d}[v,w]$，乘 $e^{-s}$ 积分即与 $(1+A)^{-1}$ 的内积相差常数 $\Gamma(1-d)$。$Z_t$ 在此内积为酉。用 (3) 得
$$
         \langle v,e^{-sK_A}w\rangle
                     =(\sinh s)^{-d}[v,Z_rw] .
$$
两侧配对对 $E^*$ 连续，因 $K_A\ge A$，且高斯及伸缩保域。左端为正，故 $Z_r$ 在 $\mathcal G$ 上是正酉，只能为一。$r$ 取遍负轴，于是 $Z_t\gamma=\gamma$ 对所有 $t$ 成立。

令 $w_t=e^{-tA}\gamma$。由 (3) 有 $e^{-sK_A}\gamma=e^{dr}w_q$，并且
$$
 \boxed{\qquad
     w_s=(t/s)^d e^{-(1/s-1/t)Q}w_t\qquad(0<s<t).
      \qquad}                                                       \tag{5}
$$
为看后式，令 $q_s=\tanh s,\ r_s=-\log\cosh s$，用 $e^{-(s+l)K_A}=e^{-sK_A}e^{-lK_A}$，得到
$$
   e^{dr_{s+l}}w_{q_{s+l}}
        = e^{dr_l}e^{-q_s A}U_{r_s} e^{-q_s Q}w_{q_l}.
$$
$q_{s+l}-q_s=e^{2r_s} q_l/(1+q_s q_l)>0$，故可用热算子的单射性去掉 $e^{-q_s A}$。再用 $U_r w_t=e^{dr}w_{e^{2r}t}$，得
$$
      e^{-uQ} w_t=(1+ut)^{-d}w_{t/(1+ut)}
                                  \qquad(0<u,t<1).
$$
反复应用可令 $u$ 任意正，因输出时间只会变小。再用 $U_r$ 伸缩放开 $t$，得 (5)。

## 真实质量形式与参照形式的差

固定 $s>0,\ v\in E$，在 (5) 用 (4) 得
$$
 \begin{aligned}
     |D(v,w_s)|
       &=(t/s)^d\big|D(e^{-(1/s-1/t)Q}v,w_t)\big|\\
       &\le C_{v,s} t^d \sqrt{A[w_t]}
        = C'_{v,s} t^{(d-1)/2}\qquad(t>s).
 \end{aligned}
$$
不等式来自 (1) 及高斯图界，末式对 $\langle\gamma,e^{-2tA}\gamma\rangle=(2t)^{-d}[\gamma,\gamma]$ 求导即可。因 $d<1$，取 $t\to\infty$ 得 $D(\cdot,w_s)=0$。这里同样处理零半径边界，没有把它从方程中删去。

因此 $K_A$ 的整个磁热轨道 $e^{-s K_A}\gamma=e^{dr_s}w_{q_s}$ 也满足 $K$ 的热方程。具体地两个形式域相同，正时间中该轨道属于 $\operatorname{Dom}K_A$，用 $D(\cdot,w_{q_s})=0$ 得它属于 $\operatorname{Dom}K$，两个作用相同。在 $K$ 的任意有界谱段上解热方程，初值由 $e^{-sK_A}\gamma\to\gamma$ 在 $V^*$ 上成立。此收敛由 $K_A$ 的谱定理及等价图范数得到。于是
$$
              \langle\gamma,e^{-sK}\gamma\rangle
                              =(\sinh s)^{-d}[\gamma,\gamma].
$$
故 $[0,d)$ 上没有磁点谱质量，由[正振子低谱判据](oscillator.md#只在一枚磁点上测正振子的谱底)得全阶磁共形。
