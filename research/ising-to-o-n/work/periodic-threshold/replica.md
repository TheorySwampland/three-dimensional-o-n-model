# 梯度耦合的两个副本只有一个磁化方向可以长程涨落

## 结论

在三维周期立方格上的两份单位球面自旋 $s,s'$，$1\le N<\infty$，取
$$
 d\Pi(s,s')=\frac1Z\exp\big(t\langle\nabla s,\nabla s'\rangle\big)\,
                                      d\mu(s)\,d\mu(s'),\qquad t>0 .  \tag{1}
$$
两个先验相同，可以依赖体积。只要求 $\Pi$ 的单份边缘给定其余点后，单点条件分布支配球面均匀概率的 $\rho>0$ 倍。则对任意确定性向量值实系数 $f$，
$$
 \boxed{\qquad
        \mathbb E_\Pi\langle f,s-s'\rangle^2
                 \le C_{N,\rho}(1+t^{-3})\|f\|_2^2 .
 \qquad}                                                            \tag{2}
$$
例如 $\mu$ 是普通铁磁单位球面模型，最近邻逆温度 $\alpha$ 在紧区间内，允许逐点有界的共同外场。$0<t\le1$ 时单点条件场额外增加的模长至多 $12t$，故条件下界一致。若先给定另一份副本，单点条件下界对该副本一致，去掉这个条件后下界仍在。

式 (1) 是把对应格边的向量差作内积，没有直接给均匀零模加耦合。在任意固定 $t>0$ 的局部极限中，(2) 传给每个有限支撑的 $f$。特别地，增大盒中的两个经验磁化之差在二阶均值下趋于零，在 $R^{-5/2}$ 尺度上两份自旋的任意同一紧支测试之差也趋于零。结论未给出两者平均值的磁化率上界或下界。零场对称时 $t<0$ 可反转第二份全部自旋，(2) 中的差改为和，系数用 $|t|$。

## 一　正核的微分

先在任意有限维欧氏空间上，取紧支撑概率 $\eta$，写
$$
              K(x,y)=e^{t x\cdot y},\qquad
              d\pi=K(x,y)\,d\eta(x)d\eta(y)/\iint K .
$$
对每个实多项式 $P$，有
$$
 \boxed{\quad
 \mathbb E_\pi(P(x)-P(y))^2
 \le\sum_{|\gamma|\ge1}\frac{t^{-|\gamma|}}{\gamma!}\,
            \mathbb E_\pi[(\partial^\gamma P)(x)(\partial^\gamma P)(y)]
 \le\mathbb E_{\pi,\zeta}|P(x+\zeta/\sqrt t)-P(x)|^2 .
 \quad}                                                             \tag{3}
$$
$\zeta$ 的各坐标为独立标准圆对称复高斯，$\mathbb E|\zeta_i|^2=1$。证明用
$$
                      L_x=P(x)-P(t^{-1}\partial_x).
$$
有 $L_xK=(P(x)-P(y))K$，再用乘积公式，
$$
 L_y L_x K=
 K\left[-(P(x)-P(y))^2+
       \sum_{|\gamma|\ge1}\frac{t^{-|\gamma|}}{\gamma!}
                  (\partial^\gamma P)(x)(\partial^\gamma P)(y)\right].
$$
而 $\iint L_y L_x K\,d\eta(x)d\eta(y)\ge0$，因 $K$ 的展开为
$\sum_\lambda t^{|\lambda|}x^\lambda y^\lambda/\lambda!$，各项施加两个算子再积分是非负系数乘同一个实数的平方。展开和固定有限阶微分在紧集上一致收敛。于是得到第一个不等式。第二步用两个边缘相同与 Cauchy，再按 Taylor 展开用
$\mathbb E\zeta^\gamma\overline{\zeta^\delta}=\gamma!\mathbf1_{\gamma=\delta}$。
式 (3) 也适用于 $K(x,y)=\exp(-t|x-y|^2/2)$，因为两个单侧因子可吸入共同先验。

## 二　恢复绝对自旋

将 $\eta$ 取为 $\mu$ 在梯度变量上的推前，则 $\pi$ 是 $\Pi$ 在两份梯度上的推前。对[参考边构造的多项式 (2)](edge.md#结论)使用 (3)，有
$$
 \mathbb E_\Pi|P_f(\nabla s)-P_f(\nabla s')|^2
                      \le C_{N,\rho}(1+t^{-3})\|f\|_2^2 .
$$
注意复高斯代价在 $\Pi$ 的一个边缘上测量，因此条件密度下界也只对该边缘要求。按同页 (2) 第一行，两边各自换回 $\langle f,s\rangle$ 和 $\langle f,s'\rangle$ 所需的二阶误差至多 $C V e^{-c(t\wedge1)^2 V}\|f\|_2^2$。它可吸收进所需上界。三角不等式给出 (2)。

## 三　固定次数的梯度多项式及更多副本

若 $P$ 是半径 $l$ 内梯度变量的 $k$ 次固定实多项式，令 $P_x$ 为其平移，则直接由 (3) 有
$$
     \mathbb E_\Pi\left|\sum_x a_x(P_x(\nabla s)-P_x(\nabla s'))\right|^2
                 \le C_{P,l,N}(1+t^{-k})\sum_x a_x^2 .
$$
因为给定第一份自旋后，每个复高斯增量均值为零，且距离超过 $2l+2$ 时所读噪声不交，单项的二阶矩至多 $C(1+t^{-k})$。这一步不需要条件密度下界。

在 $q\ge2$ 份相同的普通 Gibbs 律上加上
$$
                 t\sum_{1\le a<b\le q}
                             \langle\nabla s^a,\nabla s^b\rangle .
$$
对任意两份给定所有其余副本，两份条件先验各自增加同一外场，逐点模长至多 $12t(q-2)$。所以若 $qt$ 有统一上界，原耦合度与场一致有界，则 (2) 对每一对副本成立，常数不再依赖 $q$。特别地，零场且单层最近邻强度为 $\alpha$ 时，沿层方向的耦合只使一个公共模式可能携带不可和的磁化率。确切地，对 $\sum_a c_a=0$，
$$
 \mathbb E\left|\sum_a c_a\langle f,s^a\rangle\right|^2
 \le \tfrac12 C_{N,\rho}(1+t^{-3})\|f\|_2^2\sum_a c_a^2 ,
$$
用层置换对称性展开即得。这里的可和性表述指非负的方差二次型在计数 $\ell^2$ 上有界，未声称不同位置的反对称核逐项非负或绝对可和。

## 四　与单层背景的关系

在两份最近邻逆温度为 $\alpha$ 的零场图上，另取标准实高斯边变量 $y$，按下式取其概率，
$$
       d\lambda(y)\propto Z_{L,\alpha+t}(\sqrt t\,\nabla^*y)^2
                                                e^{-|y|^2/2}\,dy .
$$
给定 $y$，独立取两份场为 $\sqrt t\,\nabla^*y$、逆温度 $\alpha+t$ 的真实 Gibbs 律。高斯积分给
$\exp\{t|\nabla s+\nabla s'|^2/2\}$，其中两个单层平方项恰好把 $\alpha+t$ 降回 $\alpha$，余下的交叉项正是 (1)。故
$$
 \mathbb E_\lambda\operatorname{Var}_{L,\alpha+t,\sqrt t\,\nabla^*y}
                        \langle f,s\rangle
       \le \tfrac12 C_{N,\rho}(1+t^{-3})\|f\|_2^2 .
$$
[单份观测](edge.md)中对应的密度只有一次配分函数。本页的平方权结论由正核微分得到，不需把两种记录密度之比作与体积无关的估计。
