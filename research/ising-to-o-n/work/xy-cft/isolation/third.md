# 匹配布朗路径的伸长只需一项后验三次矩

**条件推导，研究稿待复核。** 接[真实布朗观测与桥](../exit/bridge.md#真实观测及其微分)。给出用三次矩取代最大协方差的充分条件，同时允许信号无界。以下条件只需在同一份真实信号和噪声的逐时后验上检验。尚未在三维 XY 上取得所需三次矩估计。

## 一项可测量的量

令 $X\in\mathbb R^n$ 各坐标有共同的正阶平方指数矩，$Y_t=tX+B_t$，$B$ 为独立标准布朗运动，$0\le t\le1$。记给定 $Y_t$ 后的均值为 $m_t$，协方差为 $C_t$，第三中心矩写为一组对称矩阵
$$
    (T_{i,t})_{ab}=\mathbb E[
         (X_i-m_{t,i})(X_a-m_{t,a})(X_b-m_{t,b})\mid Y_t].
$$
取 $\rho_t=(t+1/n)^{-1}$，$G_t=C_t+\rho_t\operatorname{Id}$，
$$
     N_t=G_t^{-1}\Big(\sum_i T_{i,t}^2\Big) G_t^{-1},
       \qquad V=\int_0^1\|N_t\|_{\rm op}\,dt .
$$
对固定 $1<q<p<\infty$，取 $1/r<1/q-1/p$，$P=5r$。若
$$
                   \boxed{\qquad
       \mathbb E\exp\{(2P+4P^2)V\}\le C n^A ,
                          \qquad}                                  \tag{1}
$$
则[一至四次的加权原函数](../exit/bridge.md#一个桥判据)有 $L^p$ 到 $L^q$ 的多项式界。因而可接[四次交叠](../exit/assemble.md)。例如逐时有
$$
             \sum_i T_{i,t}^2\ \preceq\
                           C_0\rho_t(C_t+\rho_t\operatorname{Id})^2
                                                                    \tag{2}
$$
即可。右边允许任意大的协方差特征值。这里不要求各时刻的后验对数凹，也不必给后验协方差的最小特征值下界。

## 抵消二次漂移

给定 $Y_t=x$ 后对先验的密度比为 $\exp(x\cdot X-t|X|^2/2)/h_t(x)$，$h_t$ 为归一化因子。给定全部历史有同一后验，$dY_t=m_t\,dt+dW_t$，其中 $W$ 为创新布朗运动。任意固定多项式 $f$ 的后验均值为鞅，扩散系数为 $\operatorname{Cov}(f(X),X\mid Y_t)$，直接对条件密度微分即可。因此
$$
            dm_t=C_t\,dW_t,\qquad
            d C_t=-C_t^2\,dt+\sum_i T_{i,t}\,dW_{t,i}.
$$
从时刻 $s$ 起保持创新不变，令 $J_{s,t}$ 为终值对初值的微分。它满足 $\partial_t J_{s,t}=C_t J_{s,t}$，$J_{s,s}=\operatorname{Id}$。对 $H_t=G_t J_{s,t}$，因 $d\rho_t=-\rho_t^2dt$，乘积法则给
$$
      \boxed{\quad
       d H_t=\rho_t(C_t-\rho_t\operatorname{Id})G_t^{-1}H_t\,dt
                    +\sum_i T_{i,t}G_t^{-1}H_t\,dW_{t,i}.
                    \quad}                                         \tag{3}
$$
特别是 $-C_t^2$ 与微分的正向漂移精确抵消。确定项的算子范数至多 $\rho_t$，扩散项在任意单位方向上的平方和至多 $\|N_t\|_{\rm op}$。

对任意固定单位向量 $v$，$|H_tv|>0$。按 Itô 公式，
$$
        \log |H_t v|\le
          \log|G_s v|+\log(1+n)+V/2+M_t,\qquad
          [M]_t\le V ,
$$
其中 $M_s=0$，$[M]$ 为二次变差。利用非负指数局部鞅期望不超过一，先以 $e^{P M_t-P^2[M]_t}$ 为一因子用 Cauchy，再用一次 Cauchy，得
$$
       \mathbb E|H_t v|^P
       \le (1+n)^P(\mathbb E|G_s v|^{4P})^{1/4}
                          (\mathbb E e^{(2P+4P^2)V})^{1/4}.
$$
初值矩至多为 $n$ 的固定幂，只用 $C_s\preceq \mathbb E[XX^\top\mid Y_s]$ 和条件 Jensen。$G_t^{-1}$ 范数至多二，对一组坐标向量求和即给
$$
           \sup_{0\le s\le t\le1}
                         \mathbb E\|J_{s,t}\|_{\rm op}^P
                                     \le C' n^{A'} .                \tag{4}
$$
故直至五次的外幂在 $r$ 阶均有多项式界。再给定两端取桥平均，由 Jensen 仍有这些界。权重 $s^{l-1}/\sqrt{1-s}$ 可积，得到[桥判据 (1)](../exit/bridge.md#一个桥判据)。

## 信号无界时直接使用真实路径

说明在 (4) 下如何不用另作先验截断的一致估计。以下固定 $n$，对紧支光滑测试先证[原函数公式 (3)](../exit/bridge.md#回到同一观测)，界仍按 (4) 的多项式。写 $\mu_s$ 为 $Y_s$ 的律，$J^*_{s,t}$ 表与当前次数 $l$ 对应的外幂拉回，定义
$$
       U_s\beta(x)=\mathbb E[J^*_{s,1}\beta(Y_1)\mid Y_s=x].
$$
在 $0<s\le1$ 上 $\mu_s$ 有正光滑密度，在 $s$ 的任一紧子区间上对 $x$ 的紧集有正下界。速度 $m_s(x)$ 的增长至多线性，一切固定阶空间导数至多多项式增长。确实用
$h_s(x)\ge\exp(x\cdot\mathbb E X-s\mathbb E |X|^2/2)$，
再在先验尾上用 $x\cdot X\le c_n |X|^2+C_n |x|^2$，得到后验第 $k$ 阶矩至多 $C_{n,k}(1+|x|)^k$。因此给定创新路径时，初值至后续各时刻的流为光滑微分同胚。固定路径先在紧集上解普通积分方程，正反两向均无爆炸。

对 $1\le l\le5$，(4) 和终点的任意固定阶矩给 $U_s\beta$ 在 $L^{p_*}(\mu_s)$ 中的一致界，其中 $1<p_*<r$ 固定，$\beta$ 可有多项式增长。对 $l\le4$，$U_s d\beta=d U_s\beta$ 作为分布成立。对每份创新路径拉回与微分可交换，积分初值后在任意紧集上由刚得的可积性允许再积路径。

这里还需要弱的后退方程
$$
       \partial_s U_s\beta=
             -(\mathcal L_{m_s}+\tfrac12\Delta_{\rm flat})U_s\beta .
                                                                    \tag{5}
$$
给出局部化细节。取 $s$ 支在 $(0,1)$ 的紧子区间，以紧支光滑形式 $\varphi(x)$ 在 Lebesgue 测度下检验。对 $0<a\ll1$，流的复合给
$$
       U_s\beta(x)=\mathbb E[
             J_{s,s+a}^*(U_{s+a}\beta)(Y_{s+a})\mid Y_s=x].
$$
右边的创新路径只用 $[s,s+a]$。取比 $\operatorname{supp}\varphi$ 大两层固定单位距离的紧集，乘空间截断把速度换成有界、各阶导数有界的速度，使其在该集内不变。对 $U_{s+a}\beta$ 的输入也乘一枚紧支截断，在距 $\operatorname{supp}\varphi$ 一层单位距离内不变。此替换对配对只产生 $o(a)$，理由如下。

* 真实流离开第一层的概率至多 $C e^{-c/a}$，由到达第一层以前的有界漂移和布朗最大值界。对真实项先并回 $J_{s,1}^*\beta(Y_1)$，再用 (4)、Hölder 和初值紧集上的密度下界。故离开事件的总贡献为 $o(a)$。
* 对截断流，初值导数及逆矩阵一致有界。将配对的 $x$ 按固定路径推至 $Y_{s+a}$，所得 Lebesgue 密度权一致有界，终端测试只在紧集取值。离开事件要求创新增量上确界超过固定正数，故这项的误差也为 $o(a)$。

在截断流上可对转置算子作一步展开，误差在上述配对下为 $o(a)$。具体地，若该步的流为 $\Psi$，布朗增量为 $Z_a$，则在任一固定阶矩中有一致的
$$
   \Psi(x)=x+Z_a+a m_s(x)+O(a^{3/2}),\qquad
        D\Psi=\operatorname{Id}+a Dm_s(x)+O(a^{3/2})
$$
（这里使用截断后的速度）。对逆流将 $Z_a,a m_s$ 改负号，有同样余量。将 $\varphi$、逆雅可比行列式及外幂放在逆流一侧 Taylor，用 $\mathbb E Z_a=0$，$\mathbb E Z_a Z_a^\top=a\operatorname{Id}$，得到
$$
       \varphi+a(\mathcal L_{m_s}+\tfrac12\Delta_{\rm flat})^\dagger
                          \varphi+o(a)
$$
在终端截断支撑上一致，其中 $\dagger$ 是对 Lebesgue 的转置。因 $U_{s+a}\beta$ 在该紧集有一致积分界，误差仍为 $o(a)$。乘光滑时间测试后求差商，得 (5)。

令 $R_s$ 如[桥上反向高斯平均](../exit/bridge.md#回到同一观测)。在 $s$ 的内部紧区间，对固定紧集上的 $y$，其核 $N(sy,s(1-s)\operatorname{Id})$ 及任意固定阶参数导数相对于 $\mu_s$ 的密度均具有高斯尾。因为 $\mu_s$ 是 $N(0,s\operatorname{Id})$ 乘 $h_s$，后者已有 Jensen 下界。故 (5) 可与该核配对，先截断再用 $U_s\beta$ 的矩界，按分布微分 $R_sU_s$ 得到[桥公式 (3) 的微分式](../exit/bridge.md#回到同一观测)。零端因 $R_s$ 带有 $s^l$，在 $L^1(\mu_1)$ 趋零。另一端由真实连续路径及 $J_{s,1}\to\operatorname{Id}$ 几乎处处、(4) 给出一致可积性，故 $R_sU_s\beta\to\beta$ 于同一范数。对 $[0,1]$ 积分及桥上高斯分部积分的原有论证遂适用。以 $1/q>1/p+1/r$ 及 (4) 即取得 $L^p$ 到 $L^q$ 的界。

## 后验矩的方向形式

条件 (2) 等价于对所有向量 $v$ 有
$$
     \left\|\mathbb E[
         (X-m_t)(X-m_t)^\top\,v\cdot(X-m_t)\mid Y_t]\right\|_{\rm HS}^2
                     \le C_0\rho_t\,|(C_t+\rho_t\operatorname{Id})v|^2 .
$$
这是一个线性方向和任一单位 Hilbert–Schmidt 二次型的后验协方差上界。对高斯信号左侧恒为零，(1) 不需要任何先验谱截断。对于一般信号，还有一项无条件的总量恒等式。若 $A_t=G_t^{-1/2}T_{i,t}G_t^{-1/2}$ 在下式按 $i$ 写成 $A_{i,t}$，则
$$
    \mathbb E\!\int_0^1\left(
         \operatorname{Tr}(G_t^{-1}(C_t^2+\rho_t^2\operatorname{Id}))
                     +\tfrac12\sum_i\|A_{i,t}\|_{\rm HS}^2\right)dt
        =\log\det G_0-\mathbb E\log\det G_1
        \le C n\log(2n).
$$
直接对 $\log\det G_t$ 作 Itô 微分，随机积分有二阶矩，因为 $\|G_t^{-1}\|\le2$ 且所有后验固定矩有积分界。上界用 $G_1\ge\tfrac12\operatorname{Id}$ 和 $G_0\le C n\operatorname{Id}$。这个总迹估计含有维数因子，而且左右各放一个平方根逆，尚不足以控制 (1) 中沿最坏方向的指数矩。
