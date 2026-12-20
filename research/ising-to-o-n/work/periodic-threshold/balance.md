# 固定两侧原律的梯度耦合

取三维有限周期立方格，$V=L^3$，$N\ge1$，$0<t\le1$。对构形 $s,r$ 置
$$
           K(s,r)=\exp\{t\langle\nabla s,\nabla r\rangle\}.
$$
本页把[双副本比较](contrast.md)用于两侧边缘预先给定的情形。设 $\mu,\nu$ 是格点单位自旋的概率律，不必相同。各自在给定所有其余自旋后有单点条件下界 $\rho>0$，即支配该点均匀概率的 $\rho$ 倍。用 $m_\mu,m_\nu$ 记它们的自旋均值向量场。

设 $\mathcal C(\mu,\nu)$ 是以这两种律为边缘的耦合集，定义
$$
 \mathcal P_t(\mu,\nu)=\sup_{\Gamma\in\mathcal C(\mu,\nu)}
         \left[\Gamma(\log K)-D(\Gamma\Vert \mu\otimes\nu)\right],
 \qquad
 S_t(\mu,\nu)=\frac{\mathcal P_t(\mu,\mu)+\mathcal P_t(\nu,\nu)}2-
                            \mathcal P_t(\mu,\nu).
$$
等价地，这是以梯度平方距离为代价的熵正则输运，$S_t$ 中单侧能量消去。

## 结论

当两侧都为 $\mu$，最优耦合唯一，记为 $\Gamma_\mu$。它满足
$$
 \boxed{\quad
   \log\Gamma_\mu\exp\langle f,s-r\rangle\le C t^{-3}\|f\|_2^2
                        \qquad(f\text{ 任意}) .
 \quad}                                                             \tag{1}
$$
特别对原始零场周期 Gibbs 律，$F(s)=V^{-1/2}\sum_i X_i$，有
$$
   0\le 1-\frac{\Gamma_\mu[F(s)F(r)]}{\operatorname{Var}_\mu F}
                                      \le\frac{C}{t^3\chi_L}.
                                                                         \tag{2}
$$
所以即使 $t=t_L\downarrow0$，只要 $t_L^3\chi_L\to\infty$，这个只在梯度上使用两份交叉作用的耦合使归一化磁化之差在二阶均值下趋零。原始边缘并没有改变。

对于两种给定的律，
$$
 \boxed{\quad
    S_t(\mu,\nu)\ \ge\
       c t^3\left(\|m_\mu-m_\nu\|_2-C\sqrt V e^{-c t^2 V}\right)_+^2.
 \quad}                                                             \tag{3}
$$
常数只依赖 $N,\rho$。这里的平方是对所有格点求和的欧氏范数平方。两种律可以含有不同的非均匀实场或有限程相互作用。

## 一　配平

对 $\lambda=\mu$ 或 $\nu$，存在正连续函数 $a_\lambda$ 使
$$
        a_\lambda(s)\int K(s,r)a_\lambda(r)\,d\lambda(r)=1
                           \qquad\text{对一切 }s.                    \tag{4}
$$
为直接说明存在性，在实连续函数模常数的空间上以振幅 $\max g-\min g$ 为范数，作用
$$
      g\longmapsto -\log\int K(s,r)e^{g(r)}\,d\lambda(r).
$$
在任意 $g$ 的导数是对某个概率取负平均。对不同 $s$ 的这些概率都支配同一个 $e^g\lambda/\lambda(e^g)$ 的 $\min K/\max K$ 倍。故导数在振幅范数下至多为 $1-\min K/\max K$。沿线段积分即为严格收缩。模常数空间完备，故有唯一不动类。取代表后调节一个加法常数即可使上式精确不动，取指数得到 (4)。

单点改变 $s_i$ 时，$\log K(s,r)$ 变化至多 $24t$，因为最多六条边，每个向量差和自旋变化的长度均至多二。由 (4)，$\log a_\lambda$ 的单点振幅亦至多 $24t$。令 $\eta_\lambda=a_\lambda\lambda$，则
$$
    d\Gamma_\lambda=K(s,r)\,d\eta_\lambda(s)d\eta_\lambda(r)
$$
为概率，边缘都是 $\lambda$。对任意 $\Gamma\in\mathcal C(\lambda,\lambda)$ 有
$$
  \Gamma(\log K)-D(\Gamma\Vert\lambda\otimes\lambda)
           =-2\lambda(\log a_\lambda)-D(\Gamma\Vert\Gamma_\lambda).
$$
这证明最优性、唯一性和 $\mathcal P_t(\lambda,\lambda)=-2\lambda(\log a_\lambda)$。由振幅界，$\Gamma_\lambda$ 的单点条件下界至少 $\rho e^{-48}$，所以 (1) 直接由[反向场增压](contrast.md#结论)给出。(2) 取二阶项，使用两边缘相同及 $\operatorname{Var}_\mu F=\chi_L/N$ 即得。

取交叉的有限正测度
$$
       d\Lambda=K(s,r)\,d\eta_\mu(s)d\eta_\nu(r).
$$
由正核 Cauchy，其总质量 $z$ 至多为一，因为两个对角积分都等于一。$\Lambda/z$ 下两侧单点的条件下界仍至少为 $\rho e^{-48}$。以上相对熵计算还给出
$$
 S_t(\mu,\nu)=
       \inf_{\Gamma\in\mathcal C(\mu,\nu)}D(\Gamma\Vert\Lambda/z)-\log z .
                                                                         \tag{5}
$$
特别 $S_t\ge0$。

## 二　交叉测度的指数矩

证明
$$
 \log\int e^{\langle f,s-r\rangle}\,d\Lambda
       \le C t^{-3}\|f\|_2^2+C\sqrt V e^{-c t^2 V}\|f\|_2.            \tag{6}
$$
需要注意 $\Lambda$ 没有交换对称性，且不能把它一开始就改为归一化的交叉测度。下面逐项说明[反向场的证明](contrast.md)所需的改动。

在不交支撑比较中仍取 $T_x=\prod_i(1+L_{i,x})$，$x=\nabla s,y=\nabla r$，$L_{i,x}=P_i(x)-P_i(t^{-1}\partial_x)$。由 $K$ 幂级数的正核 Cauchy，
$$
 \begin{aligned}
 \left|\int\prod_i(1+D_i)\,d\Lambda\right|^2
 &\le \left(\iint T_yT_x K\,d\eta_\mu(s)d\eta_\mu(r)\right)
                \left(\iint K\,d\eta_\nu(s)d\eta_\nu(r)\right)\\
 &=\int\prod_i(1-D_i^2+B_i)\,d\Gamma_\mu ,
 \end{aligned}
$$
$D_i=P_i(x)-P_i(y)$，$B_i$ 如[正核微分的乘积式](contrast.md#一多个不交支撑的正核比较)。右侧只需对角测度 $\Gamma_\mu$ 的条件二阶界。把乘积左边的 $1+2D_i$ 换成指数时，第二个 Cauchy 因子是 $\int\prod_i e^{C D_i^2}\,d\Lambda$，用 $\Lambda/z$ 的条件二阶界并保留 $z\le1$ 即可。因而[同处式 (3)](contrast.md#一多个不交支撑的正核比较)对 $\Lambda$ 的未归一化积分仍成立。

[多尺度估计](contrast.md#二多尺度代入)中的大系数项只用局部真实梯度乘积的尾界，故可在 $\Lambda/z$ 上估计后乘回 $z\le1$。不同颜色和尺度的 Hölder 都在 $\Lambda$ 上作，余下常函数一的积分至多一。唯一尚需处理的是最大尺度 $M\ge c V$ 的余项。对每侧的 $R_{i,M}$，在 $\Lambda/z$ 下均有
$$
     \mathbb E |R_{i,M}|\le C e^{-c t^2 M},\qquad
     \mathbb E e^{|R_{i,M}|^2/b_M^2}\le2,\qquad
                 b_M=C(e^{-c t^2M}+M^{-1/2}).
$$
这两个界由[真实梯度尾部](exponential.md#一两种尾部)及其[有限周期格版本](exponential.md#四有限周期格)给出。扣掉各自均值后按同一证明给次高斯参数 $C b_M$，例如先引入一份独立复制再用 Jensen。两侧和各根合起来，中心化部分参数至多 $C b_M\sqrt V\|f\|_2\le C t^{-1}\|f\|_2$。未扣的均值总量至多 $C\sqrt V e^{-c t^2 V}\|f\|_2$，即 (6) 的附加项。有限多个小盒用 $|\langle f,s-r\rangle|\le2\sqrt V\|f\|_2$ 并放大常数。

## 三　磁化差

对 (5) 用相对熵的指数试验，结合 (6)，得到
$$
 S_t(\mu,\nu)\ge
       \langle f,m_\mu-m_\nu\rangle
              -C t^{-3}\|f\|_2^2-C\sqrt V e^{-c t^2 V}\|f\|_2 .
$$
取 $f$ 沿均值差方向并优化长度即得 (3)。特别地，对同一温度的正负均匀实场 $\pm h$，$0<h\le1$，固定 $t>0$ 先取偶周期体积极限，有
$$
 \liminf_L V^{-1} S_t(\mu_h,\mu_{-h})
                                   \ge c t^3 M_\alpha(h)^2 .
$$
若 $\chi(\alpha)=\infty$，则 $M_\alpha(h)/h\to\infty$。由普通压强的 $P_\alpha(h)\le hM_\alpha(h)$，上面这个代价与 $P_\alpha(h)$ 之比发散。该式目前不控制 $S_t$ 对逆温的响应，故未从它推出有序。
