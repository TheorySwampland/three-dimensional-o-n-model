# 未乘活动端响应的整桥也保留同一枚首根

**研究推导，待复核。** [带续走权的换序](../largefield/ratio.md)给出在必须接通活动点的试验中，新增整桥对首根和活动响应的影响同倍。这里在辅助桥本身的原始测度中工作，保留换序密度趋零的部分。用[反向实场的有号式 (1)](../plateau/current.md#带场的二次型界)消去一根方向，再用非负 Taylor 系数去掉所有额外根。

## 有限图列

取有限零场铁磁球面图，固定整数 $N\ge2$，任意正半径，实色 $X,Y$ 均按 $\sqrt2$ 倍实际坐标计。$f,y$ 是非负窗，$y$ 可为一枚任意弱的活动点。写 $r=\langle X_y X_f\rangle>0$，$t=\sqrt{2s}$，
$$
     P(s)=\langle e^{tX_f}\rangle,\qquad
     Q(s)=\langle X_y e^{tX_f}\rangle/(rt).
$$
两式对 $s$ 整，设沿图列有局部一致收敛
$$
          P(s)\longrightarrow e^{Gs}(1+a s),\qquad
          Q(s)\longrightarrow e^{Gs},\qquad G>0,\quad a>0 .
                                                                    \tag{1}
$$
不要求 $r$ 有统一正底。这正是[真实前缀上的单根情形](../spur/single.md)在上冲不小时的确定性候选列。

在该图上按未归一普通桥测度 $\mu$ 读 $f\to f$ 整桥 $\Gamma$，总质量 $\langle X_f^2\rangle\to G+a$，不再乘任何权。下标 $\Gamma$ 表示扣完全部实际时间后用剩余半径读数。定义
$$
       Z=\langle X_y X_f\rangle_\Gamma/r,\quad
       P_\Gamma(s)=\langle e^{t X_f}\rangle_\Gamma,\quad
       D_\Gamma(s)=\langle X_y e^{t X_f}\rangle_\Gamma/(rt).
$$
$D_\Gamma(0)=Z$，包括 $Z$ 极小时也只除原来的 $r$。则有
$$
 \boxed{\begin{aligned}
    \int Z\,d\mu &\longrightarrow G,\qquad
                        Z^2\ \text{一致可积},\\
    P_\Gamma(s)&=e^{Gs}(1+a Zs)+o_\mu(1),\\
    D_\Gamma(s)&=Z e^{Gs}+o_\mu(1).
 \end{aligned}}                                                     \tag{2}
$$
末两式在复紧集上一致依测度成立。$V_\Gamma=\langle X_f^2\rangle_\Gamma$ 还满足
$$
               \int (V_\Gamma-G-a Z)^2\,d\mu\longrightarrow0 .
$$
任一极限测度 $\lambda$ 下，$0\le Z\le 2G/(Na)$ 几乎处处。特别 $Z=0$ 的部分磁窗已完全恢复高斯。

## 消失的有号方向

给 $X_f$ 加实场 $t>0$，写 $K(u,v)=\langle Y_uY_v\rangle_t$，$C(u,v)=\operatorname{Cov}_t(X_u,X_v)$，$D=K-C$。用 $b=y/r$。平面转动给出
$$
 \begin{aligned}
     K(b,f)&=Q/P,\qquad K(f,f)=P'/P,\\
     D(b,f)&=-2s(Q/P)',\qquad
     D(f,f)=-2s(P'/P)' .
 \end{aligned}
$$
撇号是 $s$ 导数，因 $\langle X_u\rangle_t=tK(u,f)$。对非负窗 $b$ 有
$D(b,b)\le \langle X_b\rangle_t^2$，这是带正场的同号二腿非负。故由 (1)，
$$
 \limsup D(b,b)\le \frac{2s}{(1+a s)^2},\qquad
     D(b,f)\to\frac{2s a}{(1+a s)^2},\qquad
     D(f,f)\to\frac{2s a^2}{(1+a s)^2}.
$$
在反向实场界用有号探针 $f-a b$，右侧 $2t^{-4}D(f-a b,f-a b)$ 因而趋零。由于
$K(f,f)-aK(b,f)\to G$，$\int P_\Gamma(s)\,d\mu=P'(s)$，得到
$$
       \int P_\Gamma(s)
          \left|\frac{P_\Gamma'(s)}{P_\Gamma(s)}
                     -a\frac{D_\Gamma(s)}{P_\Gamma(s)}
                     -G\right|^2d\mu\longrightarrow0 .
                                                                    \tag{3}
$$
这里各个 $s>0$ 固定。配分的积分式由一轴磁腿配对选一条指定桥，或用 $\int(P_\Gamma/P)\,d\mu=K(f,f)$。同理
$\int Z\,d\mu=Q'(0)$。

## 紧性

正实轴上 $P_\Gamma(s)\ge1$，且 $P_\Gamma(s)^p\le P_\Gamma(p^2s)$ 对 $p\ge1$ 成立，故在 $\mu$ 下有全阶界。$V_\Gamma$ 也有同样的界。由[单腿交错](../plateau/current.md#无场时的任意弱探针)，
$$
        \frac{Z}{1+s V_\Gamma}\le
        \frac{D_\Gamma(s)}{P_\Gamma(s)}\le Z,\qquad
        0\le\frac{P_\Gamma'(s)}{P_\Gamma(s)}\le V_\Gamma .
$$
固定 $s=1$，用 $P_\Gamma(1)\ge c(1+V_\Gamma)^2$，由级数的低阶项和 Jensen 即知。于是 (3) 说明 $a Z$ 受 $(1+V_\Gamma)(G+V_\Gamma)$ 加一项趋零的二阶误差控制。这给 $Z^2$ 的一致可积性。

两份配分的系数非负，所以用绝对值半径的实值放大即可获得每个复紧集上确界的紧性。取聚点时可同时保留 $Z$ 与两份整函数。$P_\Gamma$ 的各固定系数及其实轴值均不丢一次矩。$P_\Gamma$ 的每个极限样本仍有
$$
                 P_\infty(s)=e^{c s}\prod_j(1+u_j s),\qquad
                           c,u_j\ge0,\quad\sum_j u_j<\infty .
$$
这由单变量 Lee–Yang 乘积的闭性，也可沿确定性收敛列对有界的 $V_\Gamma$ 将根参数按非增序取极限，余下一次和转入 $c$。

## 扣去高斯项后仍为非负级数

在任一共同聚点，(3) 先对可数稠密的 $s>0$ 成立，再按解析性给
$$
                   P_\infty'-G P_\infty=a D_\infty .
$$
右侧在正实轴上非负，故 $P_\infty'/P_\infty\ge G$。在乘积式中送 $s\to+\infty$，由可和支配得到 $c\ge G$。因此逐份 $P_\infty e^{-Gs}$ 都有非负 Taylor 系数。另一方面，其**未归一积分**由 $P'$ 的极限给
$$
          e^{-Gs}\big(e^{Gs}(1+a s)\big)'=G+a+a Gs .
$$
二次以上系数逐个积分为零，故几乎处处为零。一次项由微分式在 $s=0$ 给出，正是 $a Z$。这证明 (2) 及 $V_\Gamma$ 的二阶结论。将 $N$ 个颜色的极限特征函数按[首根的 Fourier 反演](../spur/single.md#证明)读出，得到 $aZ\le2G/N$。

## 换序后不再可见的质量

写 $\lambda$ 为任一上述极限的 $Z$ 边缘，$\lambda([0,\infty))=G+a$。对每个 $s>0$ 有
$$
         \boxed{\qquad
           \int\frac{(1-Z)^2}{1+a s Z}\,d\lambda
                           \le a+\frac1s,\qquad \lambda\{0\}\le a .
                 \qquad}                                          \tag{4}
$$
事实上回到反向实场，用非负探针 $b$，再除以 $K(f,b)^2$。右侧至多 $1/s$。左侧极限下界由 (2) 和非负性给出，是 (4) 中的积分除以 $1+a s$。送 $s\to\infty$ 便给第二式。

若 $\lambda\{0\}=a$，在 (4) 中扣掉这一项，再乘 $a s$ 送至无穷，就有
$$
             \int_{Z>0}\frac{(1-Z)^2}{Z}\,d\lambda\le a,\qquad
             \int_{Z>0}\frac1Z\,d\lambda\le G+a .
$$
这是在零点质量恰取上界时对其余部分的逆矩。若零点质量较小，同一推导有 $a s(a-\lambda\{0\})$ 的损失。特别，抽象两点测度 $G\delta_1+a\delta_0$ 符合 (2) 的质量和 (4)；尚不能把 $Z\,d\lambda$ 下的结论不加条件地反推给 $d\lambda$。
