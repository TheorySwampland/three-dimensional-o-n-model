# 从弱交换子和原点作用接到共形

**条件定理，研究推导待复核。** 取[正振子](oscillator.md)的三维临界自由 XY、W 及全部记号，$d=\Delta-1/2\in(0,1/4)$。设[弱交换子](../weakform/operator.md#两个结论)满足
$$
       |i\{b(w,Cw)-b(Cw,w)\}|
                       \le K_0 C[w]+K_1\|w\|^2                      \tag{1}
$$
于 $C$ 的有界谱段并，$K_0,K_1\ge0$。令 $Z_t$ 是[楔自同构](../modulus/criterion.md#同一个楔自同构群)。第一实磁场的原点形式记为 $\phi(0)$。再设
$$
        \boxed{\quad
          Z_t\phi(0) Z_t^*=c_t\phi(0) \qquad(t\in\mathbb R).
             \quad}                                                 \tag{2}
$$
形式域按[标量性定理](../weakform/scalar.md#平衡能带上的点形式)。已知 (1) 使左端在原平移下给出同维 Lorentz 标量。是否与原磁点成比例是新增条件。以下甚至只需 (2) 测右槽真空。

## 结论

$c_t=e^{a t}$，某个实数 $a$。若
$$
            \boxed{\quad K_0\le 2(1-d),\qquad a\ge0 ,\quad}        \tag{3}
$$
则全部磁矩共形。更一般地，在 $K_0<2$ 时，若记 $\lambda_\gamma$ 为磁点 $\gamma$ 所见的 $K_*=\mathsf M^2/4+R^2$ 谱底，则
$$
       \min\{1-K_0/2,\ d+a\}\ \le\ \lambda_\gamma .                 \tag{4}
$$
若 $K_0\le2(1-d)$ 且不共形，必有 $a<0$，并且有从单个一次质量窗测量此项的幂次后果，见下节。反过来，取
$$
                    \psi=e^{-\mathsf M^2/4}\gamma .
$$
在 (1)、(2) 和 (3) 的第一个条件下，只要
$$
       \boxed{\quad
           \limsup_{r\downarrow0}
             \frac{\log\|\mathbf1_{[0,r]}(R)\psi\|}{\log r}
                                \ \ge\ d ,
             \quad}                                                \tag{5}
$$
就有全阶共形。这里的上极限只要求沿一列小半径，对数因子不影响检验。谱序和一次高斯的显式式子给 $\|\mathbf1_{[0,r]}(R)\psi\|\gtrsim r^d$，故 (5) 是反向的指数比较。这些附加条件均未在 XY 原格上证明。

## 从物理时间转到质量

由[物理能量图界](../weakform/energy.md#低阶项)，在 $p>0$ 空间中
$$
     P_u[Z_t\xi]\le e^{K_0|t|} P_u[\xi] .
$$
该文的低阶项论证允许 (1) 中的 $K_1$ 任意固定。因 $Z_t$ 在 $p,k$ 坐标上作恒等，$4p P_u=k^2+\mathsf M^2$，取横动量趋于零的单位包，即有 $H_*[Z_t\xi]\le e^{K_0|t|}H_*[\xi]$，其中 $H_*=\mathsf M^2/4$。由 (1) 还知 $b$ 在角形式域有算子实现。取 $U_t=S_t Z_t$，$S_t$ 仍为重数空间中的伸缩。正半径上 $Z_t=e^{-itb}$，在零端 $Z_t=S_{-t}$，所以[向外传播 (1)](drift.md#一个向外传播条件)成立，$h=1-K_0/2$。不需先排除正质量的零半径分量。

右槽取真空时 $\phi(0)$ 对应 $\gamma$ 乘 $p,k$ 上的常数。用光滑紧支的 $p,k$ 测试且 $p$ 远离零，即有 $Z_t\gamma=c_t\gamma$ 于 $E^*$，其中 $E=\operatorname{Dom}H_*^{1/2}$。系数为实，这是由于实结构保持两份点场，可用[楔共轭](../action/pair.md)对反射下不动的原点及其真空向量。具体地，原点实测试由楔内和反楔内分别逼近，在总能量热截断后可用[两面模条带](../weakform/scalar.md#对任意推进粘合两条带)的上边界取得同一实结构。$Z_t$ 保真空及该楔，故与其模共轭交换。若直接假设完整 (2)，也由对称形式即得实性。强连续与群律给 $c_t=e^{at}$，因 $c_0=1$ 且 $\gamma\ne0$。这里 $Z_t$ 的 $E$ 图范数强连续同[向外传播](drift.md)。

在质量坐标中 $S_t$ 作用为 $f(m)\mapsto e^{dt} f(e^t m)$，故 $S_t\gamma=e^{dt}\gamma$。于是 $U_t\gamma=e^{(d+a)t}\gamma$。当 $d+a>0$ 时正是[磁点伸缩 (2)](drift.md#一个向外传播条件)，得到 (4)。否则 (4) 已由非负性成立。在 (3) 下应用[正振子低谱](oscillator.md#结论)即证共形。

## 若伸缩因子非平凡

对每个 $\eta\in E$，从一次磁半径 $R_1$ 的球内作径向平均，得到
$$
   |\langle\gamma,\eta\rangle|
     \le C r^{-d}\|\mathbf1_{[0,r]}(R)\eta\|
                        +C r^{1-d}\|\mathsf M\eta\| .                \tag{6}
$$
确实若 $I^*\eta=f$ 是一次的质量表示，$u=\mathcal H_{2d} f$ 为[Hankel 对合](../atlas/causal.md#标量的一次坐标)，则 $\langle\gamma,\eta\rangle$ 是 $u(0)$ 乘固定正常数。并且
$$
                 \int_0^\infty |u'(s)|^2 s^{2d-1}ds
                     \le \|\mathsf M\eta\|^2 .
$$
先对高斯的张成验证，微分用对合的显式式子，能量式用径向微分的分部积分。在 $f$ 的 $\operatorname{Dom}m$ 图范数中高斯张成稠密，按 Laplace 唯一性即可。零点读数按质量形式图范数连续。由
$$
         |u(s)-u(0)|\le
            \left(\int_0^s t^{1-2d}dt\right)^{1/2}\|\mathsf M\eta\|
$$
可把 $u(0)$ 换成半径 $r$ 内的均值。均值用 Cauchy 付 $C r^{-d}$ 乘该段 $L^2$ 范数，再用[两份半径的谱序](../atlas/causal.md#三种半径)将此范数上盖为 $\|\mathbf1_{[0,r]}(R)\eta\|$。这是因一次段的嵌入落在相应外楔段内，并未假设两份半径交换。

在 (6) 用 $\eta=Z_t\psi$，并利用 $Z_t$ 保持 $R$。若 $a\ne0$，取 $t=-\operatorname{sgn}(a)\theta\log(1/r)$，$0<\theta<2(1-d)/(1+K_0)$。则
$$
       r^{-|a|\theta}|\langle\gamma,\psi\rangle|
          \le C r^{-d}\|\mathbf1_{[0,r]}(R)\psi\|
                       + C_\psi r^{1-d-\theta K_0/2}.
$$
所选 $\psi$ 的左侧系数为正，故每个充分小的 $r$ 都满足
$$
                 \|\mathbf1_{[0,r]}(R)\psi\|
                                     \gtrsim r^{d-|a|\theta}.
$$
这与 (5) 矛盾。于是 (5) 强迫 $a=0$，再用 (3)。此处也可以使用任一 $\psi\in E$，只要 $\langle\gamma,\psi\rangle\ne0$。
