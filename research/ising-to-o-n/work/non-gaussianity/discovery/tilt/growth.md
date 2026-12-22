# 异常点对还须有足够长的相对二次变差

**研究推导，待复核。** 用[点对选择](pair.md)的实验，仍取 $0<\eta\le1/100$。原来已要求当前协方差超过一份随间距变化的阈值。下面的限制还涉及读到当前点以前的整条历史，只用振幅矩。

给三种先验加标号 $m\in\{AB,A,B\}$，记 $r_{AB}=1$，其它 $r_m$ 同上页，$\widehat q_k^m,C_{ij}^m,\kappa_{ijk}^m$ 分别是原有三份后验的均值、协方差和第三累积量。没有上标时用 $AB$。取
$$
 \begin{aligned}
      V_{ij}&=\sum_m r_m C_{ij}^m ,\\
      \theta_{ij;k}
         &=\frac{\sqrt{\lambda_k}}{V_{ij}}
           \sum_m r_m
             \left(\kappa_{ijk}^m+
                 C_{ij}^m(\widehat q_k^m-\widehat q_k)\right),\\
      E_{ij}(s)&=\int_0^s\sum_k\theta_{ij;k}^2\,du .
 \end{aligned}
$$
分母为零定义相应项为零。在[入选条件 (2)](pair.md#点对选择)外，再要求
$$
       \boxed{\qquad E_{ij}(s)\ge \tfrac1{64}\log(1/(\tau t)),
                                     \qquad t=l/R .\qquad}          \tag{1}
$$
用两项条件的交重定义 $L_i(\epsilon)$，[几乎每个目标的必要下界 (3)](pair.md#几乎每个目标都需要这些点对)仍然成立。特别 $\tau\to0$ 时，一份一致有界的相对二次变差就足以排除 $D/\tau\to0$。

## 测度变换

在 $\nu$ 的创新 $W$ 下，
$$
    dV_{ij}=V_{ij}\sum_k\theta_{ij;k}\,dW_k
       -\sum_{m,k} r_m\lambda_k C_{ik}^m C_{jk}^m\,ds .
$$
确实 $dr_m=r_m\sum_k\sqrt{\lambda_k}(\widehat q_k^m-\widehat q_k)dW_k$。把第 $m$ 种创新改写为 $dW_k-\sqrt{\lambda_k}(\widehat q_k^m-\widehat q_k)ds$，多出的项与 $dr_m\,dC_{ij}^m$ 抵消。由[拆分为两份后验](../../symmetric/rank.md#先删去短距对)的同一单点倾斜，有 $|\kappa_{ijk}^m|\le C_{ij}^m$，这里各 $q$ 的值域长度为一。因此 $|\theta_{ij;k}|\le2\sqrt{\lambda_k}$，在零分母处鞅系数也为零。

由 Itô 公式，$V_{ij}^3\exp(-3 E_{ij})$ 为非负超鞅，因为二阶项完全抵消且有限变差部分非增。于是对任何确定时刻，
$$
   \mathbb E_\nu\left[
     V_{ij}^3\,\mathbf1_{\{E_{ij}<\log(1/(\tau t))/64\}}\right]
                   \le (\tau t)^{-3/64} V_{ij}(0)^3 .
$$

## 去掉低变差部分

在原来的入选条件上，$V_{ij}\ge c b^2 z^{-2\rho} t^{-3/10}$。由上页的初值上界，入选而不满足 (1) 的 $V_{ij}^2$ 期望至多
$$
             C b^4 z^{-4\rho} t^{3/10}(\tau t)^{-3/64} .
$$
用 $\lambda_j\le\tau/Y$，按 $i$ 固定后求和，原 $L_i(\epsilon)$ 因加条件 (1) 而删去的均值至多
$$
      C b^2 \tau^{1-3/64}
             \sum_t t^{1+3/10-3/64}
                       \sum_{z>t^\alpha/2} z^{2-4\rho}
       \lesssim b^2 \tau^{1-3/64}.
$$
确实 $\alpha\le3/5,\ \rho\le101/100$，故 $1+3/10-3/64-\alpha(4\rho-2)>0$。由 Markov 即得结论。这里用于判别的是相对变差，单纯逐点上界 $|\theta_{ij;k}|\le2\sqrt{\lambda_k}$ 求和会多付整个报告体积，尚不足以排除 (1)。
