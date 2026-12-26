# 按每枚场腿的相位平移根谱后再展开

研究推导，待复核。沿用[任意场腿相位](phasefield.md)的实场 $u_i X_i$，写
$$
       F(a)=\log\frac{Z(-\mathrm i a)}{Z(0)},\qquad
                     W_{ij}=u_i u_j T_{ij}.
$$
先取任意有限图。令 $w_i=0$，其余 $w_j$ 为任意实数。对 $k\ge1$ 定义关于 $w$ 的齐次多项式
$$
          M_{ik}(w)=(-1)^k [z^k]\,
                \partial_{a_i}F(a)\big|_{a_j=\log(1+z w_j)} .
$$
取 $a$ 为目标虚角表时，用
$$
      w_j^{(i)}=e^{a_j-a_i}-1,\qquad
        M_k=\sum_i M_{ik}(w^{(i)}).
$$
这里 $w$ 总以第 $i$ 条腿的相位为基准，允许 $\max_i|a_i|$ 很大。

## 结论

有
$$
 \begin{aligned}
       M_1&=\sum_{i,j}W_{ij}[\cosh(a_j-a_i)-1],\\
      0&\le M_{i,2l}(w)\quad(l\ge1),\\
  |M_{ik}(w)|&\le \|w\|_\infty^{k-2}\sum_{j\ne i} W_{ij} w_j^2
                                             \qquad(k\ge2).
 \end{aligned}                                                       \tag{1}
$$
而且对每个固定 $n\ge2$，
$$
 \boxed{\qquad
   \left|F(a)-\sum_{k=1}^n\frac{(-1)^{k+1}}k M_k\right|
        \le C_n\sqrt{M_{2n}}\,
                         (\sqrt{M_1}+\sqrt{M_2}).
         \qquad}                                                     \tag{2}
$$
因此右侧只需到**未加偏移**时的有限阶导数。没有角表直径的显式因子。对 $a=\mu f$，中间的有限和在 $\mu=0$ 直到 $n$ 次的系数与 $F(\mu f)$ 完全相同，因为 $M_k=O_{f,k}(\mu^k)$ 且 $M_1=O_f(\mu^2)$。若仅求上界，取奇数 $n$ 时误差可以删去。下文将证明实轴两侧的估计。

## 为每条腿分配一份正谱

在[反演后的实稳定逼近](phasefield.md#两类腿的反演)中，令每条腿的两种变量相同，得到次数 $d=\sum_i d_i$ 的齐次实稳定多项式 $P$。此时 $P(x)$ 等于 $\prod x_i^{d_i}$ 乘虚角 $a_i=\log x_i$ 的配分逼近。置 $G=\log P,\ e=\mathbf1,\ C_{ij}=-G_{ij}(e)$。对任意实列 $w$，有非负测度 $\eta_i^w$ 使
$$
   G_i(t e+w)=\int\frac{d\eta_i^w(\lambda)}{t+\lambda},
       \qquad \operatorname{supp}\eta_i^w\subset
                         [\min_j w_j,\max_j w_j].
                                                                    \tag{3}
$$
确实左侧在上半平面虚部非正，由实稳定性按第 $i$ 个变量取对数导数得到。它在无穷远为 $O(1/t)$，极点只能在 $P(t e+w)$ 的实根上，且为单极点、留数非负。所有坐标同号时多项式非零，故有支撑界。这也处理重根。齐次性及 $\sum_iG_i(t e+w)=\partial_t\log P(t e+w)$ 给
$$
  \int d\eta_i^w=G_i(e)=m_i,\qquad
       \sum_i\eta_i^w=\sum_{b=1}^d\delta_{\lambda_b},\qquad
       P(t e+w)/P(e)=\prod_{b=1}^d(t+\lambda_b).
$$

特别地，$\int \lambda^k d\eta_i^w=(-1)^k[z^k]G_i(e+zw)$。当 $w_i=0$、$k\ge1$ 时，单项式 $d_i\log x_i$ 的偏导不贡献，右边正是 $M_{ik}(w)$ 的逼近。一次矩为 $\sum_j C_{ij} w_j$。二次矩至多为 $\sum_j C_{ij} w_j^2$，可用[相位二阶型的对偶](../pressure/phase.md#齐次实稳定多项式的公式)或直接对
$$
              P^*(x)=\prod_i x_i^{b_i}P(1/x)
$$
使用 (3)，$b_i$ 不小于各自次数。$G_i^*(e+zw)=b_i-G_i(1/(e+zw))$，其二次系数等于 $\sum_j C_{ij}w_j^2-\int\lambda^2d\eta_i^w$，必非负。其余高阶用 (3) 的支撑。$i\ne j$ 时 $C_{ij}\to W_{ij}$，由两腿的角度导数。于是取极限得到 (1)。

## 极小根的代价

置 $v_i=e^{a_i}$，在 (3) 中用 $w=v$，再在第 $i$ 份谱上记 $y=\lambda/v_i>0$。下文以 $\int^*$ 表示在这些变量上对所有 $\eta_i^v$ 积分后相加。由 (3) 和齐次性，
$$
 \begin{aligned}
    G(v)-G(e)-\sum_i m_i\log v_i &=\int^* \log y,\\
              \int^* 1 &=d,\qquad
        \int^* y^{-1}=\sum_i v_i G_i(v)=d .
 \end{aligned}
$$
按每个 $i$ 将方向 $v$ 换为 $v/v_i-e$，极点位置平移缩放，留数不变。因此 $\int^*(y-1)^k$ 为 $M_k$ 的逼近，仍以 $M_k$ 记。特别
$$
                 \int^*(y-1)^2/y=M_1 .
$$
这一步消去不能统一估计的总次数 $d$。对每个 $y>0$，
$$
     \left|\log y-\sum_{k=1}^n(-1)^{k+1}\frac{(y-1)^k}k\right|
               \le C_n |y-1|^{n+1}(1+y^{-1/2}).
$$
在 $[1/2,2]$ 用 Taylor 公式，其外用对数增长。积分后用 Cauchy 即得到 (2) 的右端。若 $n$ 为奇数，Taylor 余项处处非正。最后送逼近极限，$G(v)-G(e)-\sum m_i\log v_i$ 趋向 $F(a)$，因虚角的一次导数在零处消失。所有正阶矩均用固定阶配分导数取极限，完成证明。

对非齐次强度表的使用同样只在 $w_i=0$ 的情形需要高阶界。特别 $\sum_{j\ne i}W_{ij}\le u_i$，由 Ward 行和。因此 (1) 在有限范围内给出不随腿数增大的多项式范数上界。用于线性增长的折线时，再用[有序区展开](slope.md)中的实场尾处理远端。
