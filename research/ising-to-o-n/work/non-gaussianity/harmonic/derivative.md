# 余报告对极点参数的全部固定阶导数

**研究推导，待复核。** 沿用[逐次余张量](degree.md)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、可积二荷纪录及共同子列。仍用该页的 $M,X,G,h=u/\eta,\nu_h,l_R$。此处只对实 $u$ 在固定紧集上工作。$w$ 是余空间标准实高斯噪声，律为 $\gamma$。设
$$
 \begin{aligned}
        F_{\beta,\lambda}(u,w)
          &=\int e^{-\beta|M-h|^2/2}
              e^{\sqrt\lambda\langle w,X\rangle-\lambda\|X\|^2/2}
                                                  \,d\nu_h,\\
        P_\lambda(w)&=\mathbb E e^{\sqrt\lambda\langle w,G\rangle
                                                -\lambda\|G\|^2/2}.
 \end{aligned}
$$
$\beta\ge0$。$P_\lambda$ 保留当前格距的协方差。$\beta=\lambda=1$ 就是[临界报告](../onset/report.md#整份密度)，$\beta=0$ 只固定单层磁场参数。

## 结论

取任意固定的 $j,k\ge0,\ 2\le p<\infty$。在 $u,\beta$ 的任意固定紧集上，有 $a,c>0$ 使
$$
 \boxed{\qquad
  \left\|\partial_u^k\nabla_w^j
      \left(F_{\beta,\lambda}(u,w)
                -(1+\beta)^{-N/2}l_R(u)P_\lambda(w)\right)
          \right\|_{L^p(d\gamma;\mathrm{HS})}
                    \le C\eta^a,\qquad
           0\le\lambda\le\frac{1+c\tau}{p-1}.
       \qquad}                                                      \tag{1}
$$
导数按有序指标张量计费。$u$ 是缩放后的参数，换成 $h$ 求导时右边再多出 $\eta^k$。取 $\lambda\to\lambda_*$ 后，若将 $l_R,P_\lambda$ 换成[磁根剖面与余高斯密度](../onset/report.md#整份密度)的极限版本，误差也趋零，未要求后两者有幂次收敛速度。

## 二阶范数

先取 $p=2,\ \beta=0$。用[阶乘等距](fiber.md#报告的平方)，(1) 的左侧平方恰为
$$
      \sum_{l\ge j}(l)_j\lambda^l
           \left\|\partial_u^k\left(A_l(u)-l_R(u)A_l^*\right)
                                              \right\|_{\rm F}^2 ,
$$
其中 $(l)_j=l!/(l-j)!$。由[逐次余张量 (2)](degree.md#极点参数的小复邻域)得到所需。对复 $u$ 在该式的小邻域内也成立。

为给主磁读数加负平方，在实 $u$ 用独立 $N$ 维高斯 $z$，协方差 $\beta I$。则
$$
        F_{\beta,\lambda}(u,w)
          =\mathbb E_z e^{-|z|^2/2} F_{0,\lambda}(u+\mathrm i\eta z,w).
                                                                    \tag{2}
$$
确实复主磁场平移带来 $e^{\mathrm i z\cdot(M-h)+|z|^2/2}$。$\beta=0$ 允许退化为零。给任意固定 $B$，在 $|z|\le B\sqrt{\log(1/\eta)}$ 上可按上一步换成 $l_R(u+\mathrm i\eta z)P_\lambda(w)$。

说明外面的高斯尾。对任意实 $z$，在 $u+\mathrm i\eta z$ 周围取半径 $\eta$ 的多圆周，在实部仍有界时，报告的 $\nabla_w^j$ 二阶范数至多
$$
                     C_j\exp\big((|z|+\sqrt N)^2/2\big) .
$$
因为平方后对两层取绝对值，多付的正是纯虚主磁场的补偿。带 $j$ 阶导数可用[大次数的平方估计](degree.md#大次数)对绝对重叠求和，乘 $(l)_j\lambda^l$ 后仍有界，只须 $c$ 充分小。故再取 $k$ 次 $u$ 导数，Cauchy 至多多付 $C_k\eta^{-k}$。高斯项同样成立。乘 (2) 的 $e^{-|z|^2/2}$ 后，只剩固定线性指数和 $\eta^{-k}$，按 $\beta$ 所在的紧集取 $B$ 足够大即可。

$l_R$ 在固定复球上一致有界，直接用[根乘积](../continuation/response/ising.md#固定空间分块的双层窗口)和 $\log|1+w|\le\Re w+|w|^2/2$，得 $|l_R(u)|\le e^{|u|^4/8}$，此处只用于固定复球。因此主区内把 $l_R(u+\mathrm i\eta z)$ 及各阶导数换成在 $u$ 的值至多损失 $C_{k,L}\eta |z|$。最后 $\mathbb E_z e^{-|z|^2/2}=(1+\beta)^{-N/2}$，完成 $p=2$。

## 其它阶及极限的更换

取 $a_p=(p-1)^{-1/2}$，令 $T_{a_p}$ 为余噪声上的 Ornstein–Uhlenbeck 算子。以 $\lambda'=(p-1)\lambda$，
$$
       F_{\beta,\lambda}=T_{a_p}F_{\beta,\lambda'},\qquad
           P_\lambda=T_{a_p}P_{\lambda'}.
$$
每次 $\nabla_w$ 只产生因子 $a_p$，用 Jensen 和[高斯超收缩](free.md#任意实数阶的报告)于张量范数，即得 (1)。要将 $l_R$ 换成极限剖面，对复紧集使用磁根乘积的正规族与 Cauchy 公式。对 $P_\lambda$ 可先在 $p=2$ 对高斯信号用相同的阶乘等距。$\lambda'\to(p-1)\lambda_*\le1$，各有限次数由协方差在二范数下收敛及高斯配对得到，尾项有统一指数衰减，再用同一半群即可。

## 看完整报告后测试主磁读数

以 $\beta=0$ 为例。按实际 $\mu_h=\nu_h/l_R(u)$ 抽一层，并读
$W=\sqrt\lambda X+w$。令 $\mathcal H_k$ 为标准高斯的有序 Hermite 张量，即 $e^{t\cdot x-|t|^2/2}$ 的 $k$ 阶原点导数。对 $0\le\lambda\le1+c\tau$，在真实的报告律中有
$$
   \boxed{\quad
     \mathbb E\left\|
       \eta^{-k}\mathbb E_{\mu_h}[\mathcal H_k(M-h)\mid W]
                -\frac{\partial_u^k l_R(u)}{l_R(u)}
            \right\|_{\rm F}
                              \le C_{k,L}\eta^a.
         \quad}                                                     \tag{3}
$$
事实上条件矩乘真实报告密度正是 $\eta^k\partial_u^k F_{0,\lambda}/l_R(u)$。扣除常数项后用 (1) 的 $j=0$ 及 $l_R$ 在实紧集上的正下界即可，无须控制随机密度的倒数。对数导数按上述原始导数的比值书写，$k\ge2$ 不将此比值改成对数的高阶导数。

在 $u=0$ 和任意单位实色 $e$ 上，取 $k=4$ 并收缩到 $e^{\otimes4}$，得到
$$
   \mathbb E\left|
        \mathbb E_{\mathbb P}[(e\cdot M)^4-6(e\cdot M)^2+3\mid W]
                        +3\eta^4\right|=O(\eta^{4+a}).
$$
该式允许读完报告再选取有界权。若要求对中心化以后的条件四阶累积量本身作比较，还需控制低阶条件矩的乘积。

## 条件累积量

对固定 $k,k'\ge1$，在 $\lambda\le c_{k'}$ 的固定小剂量下，(3) 还给 $L^{k'}$ 同阶界。只需证 $k'\ge2$。令 $L_\lambda=F_{0,\lambda}/l_R(u)$ 为真实报告密度。$\int L_1=1$，$\|L_1\|_2$ 一致有界，故 $\int \sqrt{L_1}$ 有一致正下界。由[反向超收缩](../transport/density.md#把分母从匹配高斯换成真报告)，当 $\lambda\le1/(2(2k'-1))$ 时 $\int L_\lambda^{-2(k'-1)}d\gamma$ 一致有界。记 (3) 的差为 $Y_k$，则
$$
        \mathbb E\|Y_k\|^{k'}
            \le \|Y_k L_\lambda\|_{L^{2k'}(\gamma)}^{k'}
                       \left(\int L_\lambda^{-2(k'-1)}d\gamma\right)^{1/2}.
$$
首项仍由 (1) 给出幂次界。

用 $b\in\mathbb R^N$ 的形式幂级数，令
$$
   D_k(W)=\left.\partial_b^k\right|_{b=0}
         \log\mathbb E_{\mu_h}
                    \left[e^{b\cdot(M-h)-|b|^2/2}\mid W\right] .
$$
则对 $u$ 的固定紧集及所有 $\lambda\le1+c\tau$，
$$
            \eta^{-k}D_k(W)-\partial_u^k\log l_R(u)\to0
                       \qquad\text{依报告概率}.                       \tag{4}
$$
对任意指定的 $p\ge1$，若 $\lambda$ 充分小，(4) 在 $L^p$ 中也有幂次速度。确实 $\eta^{-k}D_k$ 是以 $\eta^{-j}\mathbb E[\mathcal H_j(M-h)\mid W]$ 为变量的固定多项式，按 $j$ 加权次数为 $k$。在概率下直接代入 (3)，在 $L^p$ 下用上段的 $k'\ge kp$ 及 Hölder。

特别在 $u=0$，任一固定方向的条件第四累积量除以 $\eta^4$ 趋于 $-3$，条件方差为 $1+o_{\Pr}(\eta^2)$。式 (4) 的大剂量部分没有自动给出均值收敛。所有这些观测都只读 $P Y$ 加高斯噪声，未读取主磁坐标本身。
