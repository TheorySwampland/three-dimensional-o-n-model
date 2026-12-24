# 秩一增边前后的磁团簇小权上界

**研究推导，待复核。** 用[增边空档](../skew/pole.md)的四个极限条件，其中 $N\ge3$ 任意固定，三维周期磁化率端点 $\beta_*$，W、可积二荷牛顿纪录，故 $K_0=0$。利用[局部三次式](localmode.md)将小权的平方和压到 $\delta^2$ 量级，并保留可随 $\delta$ 变化的窗。这里不用任何格距一致的高斯场近似速度。

## 试验

非零非负光滑紧支磁窗 $f$ 按 $G(f,f)=1$ 定标。写 $\mathbf X_R$ 为全部实色的磁场，各格点带 $\sqrt2$，第一个实色为 $X_R$。在有限偶周期图可对 $f$ 作趋于一的确定调整，使每根实色在增边前方差精确为一。用
$$
          \exp\{\tau|\mathbf X_R(f)|^2/2\},\qquad
                              \delta=1-\tau,\quad 0<\delta<1/2
$$
作真实增边并归一。给第一色的完整绝对值 $\mathcal A$，按该色[符号开边](../skew/pole.md#增边后的整套开块)取 FK 图。$u_C(h)$ 是开块 $C$ 对磁窗 $h$ 的权，仍用原磁单位。对任意固定紧区 $K$，下文 $h$ 为紧支于 $K$ 的实光滑窗，可随 $\delta$ 改变。先固定 $\delta,h$，取热力学及格距上极限，简记 $\limsup_R$。

同时介绍一种只在原最近邻上开边的方法。另给出独立标准正态向量 $\mathbf Z'$ 及
$$
        \mathbf H=\tau\mathbf X_R(f)+\sqrt\tau\,\mathbf Z',
              \qquad H=\mathbf H_1,\quad t=|H| .
$$
给定 $\mathbf H$，原图只多真实一次场 $\mathbf H\cdot\mathbf X_R(f)$，由配方即得。此时按原边开 FK，给定 $\mathcal A$ 及开边，第一色块符号独立且均值为 $\tanh(H u_C(f))$。增边后开全图时则不披露 $\mathbf H$，各块符号独立等概。写 $\mathbb E_\delta$ 表各自的概率。

## 结论

在只开原边的试验，对任意 $0<a<A<\infty$ 和 $B<\infty$，
$$
 \boxed{\quad
   \limsup_R\mathbb E_\delta\left[
       \mathbf1_{\{a\le\sqrt\delta\,t\le A\}}
                \sum_{C:\ u_C(f)\le B\sqrt\delta} u_C(h)^2\right]
                \lesssim_{a,A,B,f,K} \delta^2\|h\|_2^2 .
       \quad}                                                       \tag{1}
$$
在全图开边试验中，取 $C_*$ 使 $u_{C_*}(f)$ 最大。有只依赖 $\mathcal A$ 的权 $0\le w\le1$，可在取极限时作对角选择，满足
$$
 \begin{aligned}
    &(\sqrt\delta\,u_{C_*}(f),w)\Longrightarrow
                       (|Z|,\min(1,Z^2))\quad
               \text{在格距后再送 }\delta\downarrow0,\qquad
                    Z\sim\mathcal N(0,1),\\
    &\boxed{\quad
       \limsup_R\mathbb E_\delta\left[
          w\,\delta u_{C_*}(f)^2\sum_{C\ne C_*}u_C(h)^2\right]
                         \lesssim_{f,K}\delta^2\|h\|_2^2 .
              \quad}
 \end{aligned}                                                       \tag{2}
$$
因此在两种试验里，把相应的平方和除以 $\delta^2\|h\|_2^2$ 都依概率有界。原边试验中 $B$ 可任取固定值，$a,A$ 分别送零和无穷。任意预定有限套窗可用同一权。比如 $h(x)=\epsilon^{-1}\rho(x_1/\epsilon)h_0(x')$，固定紧支光滑母窗，$\epsilon=L\delta\le1$，则两项的相应上界都是 $O(\delta/L)$。取到厚度 $\delta$ 时没有给出 $o(\delta)$。

## 已给外场

在固定 $\delta$ 的极限中 $\mathbf H$ 为协方差 $(\tau/\delta)I$ 的中心高斯。给定它的连续场是独立各色中心牛顿场，加上相应的均值 $\mathbf H p$，$p=G*f$。这由[固定增边参数](../arrival/polemode.md#固定增边参数)及高斯配方得到，任意固定阶磁矩也收敛。给定 $\mathbf H$ 和 $\mathcal A$，(1) 内的和只多付 $\cosh(AB)^2$ 即可用 $X_R(h)$ 的条件方差上控。确实再给出开边后的条件方差是
$\sum_C u_C(h)^2/\cosh^2(Hu_C(f))$，取条件均值不超过原条件方差。[单色预测 (1)](localmode.md#结论)给所需上界，大于零而小于一的 $t$ 用中心场方差即可。

为明确这里可以按 $\mathbf H$ 积分，固定 $\delta$ 后，增边律下 $\mathbf H$ 相对协方差为 $\tau I$ 的中心高斯的密度由 $\exp(|\mathbf H|^2/2)$ 上控。每个确定实场的结论可先限制在一个固定紧区，有限图的磁高矩在该紧区一致有界，再按反向 Fatou。撤去紧区时只用固定 $\delta$ 下磁窗高矩的一致界、Cauchy 和上述高斯尾即可。因此得到 (1)。

## 不披露外场的估计

关键是连 $t$ 也不必事先给出。在连续联合律中读
$$
     \Phi={:X^2:},\qquad
        b=\left[\left(\int(f/p)\Phi\right)_+\right]^{1/2},
        \qquad w=\min(1,\delta b^2).
$$
定心按增边前的中心场。给定 $\mathbf H$，可将 $\operatorname{sgn}(H)X$ 写为 $\zeta+tp$，其中 $\zeta$ 为中心牛顿场。若 $H=0$，符号取正。于是
$$
       \int(f/p)\Phi=t^2+2t\zeta(f)+\int(f/p){:\zeta^2:}.
$$
因此 $b-t$ 的每个固定阶条件范数都有与 $t$ 无关的上界。$t\ge1$ 时用平方差除以 $t$，另对右侧末项可用其绝对值的平方根作界，$0\le t\le1$ 时直接由上式得出。

对每个整数 $j\ge0$，用[积分估计式](localmode.md#积分误差)在预设外场 $j f$ 的估计器，记为 $L_j(h)$。小的 $j$ 改用确定均值。它是 $\Phi$ 的三次以下多项式，允许用连续位置均方积分。若给定真实场 $H$，则对任意固定 $q\ge2$，
$$
    \left\|L_j(h)-\operatorname{sgn}(H)X(h)\right\|_{q\mid\mathbf H}
           \lesssim_{q,f,K}\frac{(1+|j-t|)^6}{(1+j)^2}\|h\|_2 .
                                                                    \tag{3}
$$
确实在 $t=j$，二阶界由所引页给出，误差在常数及前六阶高斯混沌之和中，故其固定高矩也有同一上界乘固定常数。可用 Wick 缩并先在有限维验证，把每个配对的张量收缩逐边用 Cauchy，其界为各张量二范数的乘积。改变 $t$ 只平移 $\zeta(f)$ 这一枚标准高斯，误差是它的六次以下多项式，系数与它独立。平移量 $t-j$ 在六次以下多项式空间的二阶范数算子界至多 $C(1+|t-j|)^6$，逐单项式展开和有限维范数等价即得。再作高矩比较，得 (3)。

在 $j\le b\le j+1$ 对 $L_j,L_{j+1}$ 作线性插值，所得只读 $\Phi$ 的量记作 $L(h)$。由 (3) 有
$$
       \left\|L(h)-\operatorname{sgn}(H) X(h)\right\|_{q\mid\mathbf H}
                 \lesssim_{q,f,K}(1+t)^{-2}\|h\|_2 .               \tag{4}
$$
具体对每个编号使用 (3) 的 $2q$ 阶及 $\{|j-b|\le1\}$ 的概率，再对编号求和。按 $b-t$ 的任意高矩，该概率的 $1/(2q)$ 次幂至多 $C_q(1+|j-t|)^{-10}$。又 $(1+j)^{-2}\le(1+t)^{-2}(1+|j-t|)^2$，故剩下的次数可和。

将 $f$ 也取在放大的固定紧区上。由 (4) 和磁窗条件高矩，
$$
 \begin{aligned}
    \|X(f)X(h)-L(f)L(h)\|_{4\mid\mathbf H}
                             &\lesssim_{f,K}(1+t)^{-1}\|h\|_2,\\
    \|w\|_{2\mid\mathbf H} &\lesssim_f \delta(1+t)^2 .
 \end{aligned}
$$
所以 $w$ 加权的乘积估计误差平方均值至多 $C_{f,K}\delta\|h\|_2^2$。固定 $\delta,h$ 后，$\Phi$ 的固定有限套读数可用 $\mathcal A$ 逼近，由[增边后的回代](../skew/pole.md#用平方恢复正交磁场再回来恢复平方)。对 $L$ 先截断 $b$ 和插值编号，再作位置积分的有限和逼近，由 (3)、$b$ 的尾界与固定增边下的有限高矩可按所需精度撤销。故可在格点选只读 $\mathcal A$ 的估计器及权，使上面的加权均方上界传回去，也使 $w$ 与 $X_R(f)$ 的联合律按所述逼近取限。

## 条件方差

在增边后开全图，给定 $\mathcal A$ 和 FK 表，$X_R(f)X_R(h)$ 的条件方差至少为
$$
                 u_{C_*}(f)^2\sum_{C\ne C_*}u_C(h)^2
$$
对 $h\ge0$ 成立，因不同无序块对的符号乘积互相正交。实窗可用非负包络，从上逼近 $|h|$，二阶积分代价可取任意接近 $\|h\|_2^2$。例如用固定紧支截断乘 $\sqrt{h^2+\epsilon^2}$，让截断在 $h$ 支撑上为一。乘上只依赖绝对值的 $w$，再乘 $\delta$，得 (2) 第二行。由[最大块的磁权](../arrival/polemode.md#条件符号的后果)，$\sqrt\delta(u_{C_*}(f)-|X_R(f)|)$ 趋零于概率，而 $\sqrt\delta(b-|X(f)|)$ 也趋零，因为给定 $\mathbf H$ 后两项都距 $\sqrt\delta\,t$ 为 $O_{L^2}(\sqrt\delta)$。故第一行成立。
