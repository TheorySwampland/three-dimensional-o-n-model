# 全分量体化学势与零场半径表上的实场刚度

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定有限 $N\ge3$ 和正逆温 $\beta$，假定 $m_*(\beta)=0$。用边长 $L$ 的偶周期立方体，点数 $V=L^3$。记 $g(t)$ 为固定内部平面 $XY$、沿第一格轴的[体化学势增压](../../continuity/density-energy.md)。以下不假设四点 Wick 极限。

## 比较

指定 $k\in\{2,3,4\}$ 且 $k\le N$，取含 $X,Y$ 的固定 $k$ 维子空间。在**零场无偏移**真实周期图上，只取各点在该子空间的投影长度 $r_i$，记整张表的律为 $\mu_L$。给定这张表，另在各点半径 $r_i$ 的 $k$ 分量球面上取真实同轴场 $hX_i$，边强 $\beta$ 不改。用 $\langle\cdot\rangle_{r,h}$ 记该条件模型。置
$$
 \begin{aligned}
   \rho_{r,L}(h)
      &= V^{-1}\left(\beta\sum_{j=i+e_1}
                    \langle X_i X_j+Y_iY_j\rangle_{r,h}
             -\left\langle\left[\beta\sum_{j=i+e_1}
                     (X_i Y_j-Y_i X_j)\right]^2\right\rangle_{r,h}\right),\\
   Q_k(h)&=\limsup_{L\to\infty}\int\rho_{r,L}(h)\,d\mu_L(r).
 \end{aligned}                                                       \tag{1}
$$
$0\le\rho_{r,L}(h)\le\beta$，下界由条件整数流方差，且对 $h$ 不减。半径表不按正场配分再次加权。

存在 $a,\delta>0$，使 $0<t,h\le1$ 时有
$$
 \boxed{\qquad
    \frac{2g(t)}{t^2}\le Q_k(t^a)+C t^\delta,\qquad
      Q_k(h)\le \frac{2g(t)}{t^2}+2h/t^2 .
 \qquad}                                                            \tag{2}
$$
于是对于**任意一个**上述 $k$，下列两条件等价，幂可不同。

* 对某个 $\eta>0$，$g(t)\le C t^{2+\eta}$。
* 对某个 $\sigma>0$，$Q_k(h)\le C h^\sigma$。

第二个上界只需取 $t=h^{1/4}$ 即得必要性。取 $k=N=3,4$ 时半径恒为一，(1) 就是通常的正场刚度，这两个情形已有[平板比较](../../uniform-phase-diagram/ordering/slab.md)。一般 $N$ 在这里留下实际零场半径的条件平均。特别是用 $k=3$ 时可以保留一根独立于旋转平面的轴，用于下面的同号荷根。

## 条件增压

令 $P_r(t,h)$ 为固定半径表后、在全部正向第一轴边加同一纯虚转角 $-\mathrm it$ 的每点对数配分，定义
$$
           a_r(t,h)=P_r(t,h)-P_r(0,h),\qquad
                    \partial_t^2P_r(0,h)=\rho_{r,L}(h).
$$
按[三、四分量的正源比较](../../ising-ii/vector.md#对源强的-rayleigh-比较)或[两分量偏移单调性](../../lee/potential.md#纯虚偏移的单调性)及[二次下界](../../continuity/density-energy.md#二与齐次磁场的联合凸性)，有
$$
       0\le a_r(t,0)\le a_r(t,h),\qquad
       \tfrac12t^2\rho_{r,L}(h)\le a_r(t,h)\le C t^2 .
                                                                    \tag{3}
$$
将半径吸收到相邻边及点场即可，上界直接对边权取模。按 $\mu_L$ 积分后用 Jensen，再利用 $P_r(0,h)\ge P_r(0,0)$，有
$$
 \frac{t^2}2\int\rho_{r,L}(h)\,d\mu_L
 \le \frac1V\log\int e^{V[P_r(t,h)-P_r(0,0)]}\,d\mu_L .
$$
右侧是真实全分量周期图的联合增压。它至多为该图无场偏移增压加 $h$，例如按时间转移给未加场算子两端各乘半层实场，取 Schatten 范数。时间步数同周期长度，范数取该次幂，故单步代价至多 $hL^2$。周期立方图的无场偏移增压趋于 $g(t)$，见[半径表变分中的体极限](../../uniform-phase-diagram/ordering/potential.md#上界)。这就给 (2) 的第二式。

## 倾斜后退回零场

按 $e^{V a_r(t,0)}$ 倾斜 $\mu_L$ 得 $\lambda_L$。无偏移整球面周期律也用同一因子倾斜，其相对熵与半径律相同，按 (3) 至多 $C V t^2$。由[整盒耦合 (1)](../../uniform-phase-diagram/center/hamming.md#结论)，两份半径表可耦合使
$$
             V^{-1}\mathbb E\#\{i:r_i\ne r'_i\}
                 \le C (t^2+L^{-1})^\kappa
                       \qquad(\kappa>0).                           \tag{4}
$$
在[正场局部累积量 (2)](directed.md#有限阶控制)中取常偏移表得到
$$
 \begin{aligned}
     a_r(t,h)&\le \tfrac12 t^2\rho_{r,L}(h)+C t^3 h^{-12},\\
    |\rho_{r,L}(h)-\rho_{r',L}(h)|
         &\le C h^{-10} V^{-1}\#\{i:r_i\ne r'_i\}.
 \end{aligned}
$$
该页按三分量写出，在 $k=2,4$ 只需把 $W$ 改成 $k-2$ 维，边作用的该项用点积。大实场的单点估计仍为 $O(H^{-1/2})$，因为对 $H r_i\ge1$，$1-X_i/r_i$ 在倾斜后的一次矩至多为 $C/(H r_i)$，可在 $[0,2]$ 上直接积分 $e^{-H r_i u}[u(2-u)]^{(k-3)/2}$。$H r_i<1$ 时用 $2r_i$ 控制到北极的距离。

由熵变分、(3) 及 (4)，
$$
 \begin{aligned}
   \frac1V\log\int e^{V a_r(t,0)}\,d\mu_L
      &\le \int a_r(t,h)\,d\lambda_L\\
      &\le \frac{t^2}{2}\int\rho_{r,L}(h)\,d\mu_L+
           C t^2\big[h^{-10}(t^2+L^{-1})^\kappa+t h^{-12}\big].
 \end{aligned}
$$
先固定 $t,h$ 送 $L\to\infty$。取 $h=t^a$，$0<a<\min(\kappa/5,1/12)$，得到 (2) 第一式。这里需要整表平均的单点改动界，单独对每个固定半径表取小偏移极限不会给出 (2)。

## 只看三轴剩余图上的稀疏记录

现在固定 $k=3$，第三轴记为 $W$。设 $0<\alpha\le1$ 满足真实全模型 $M(h)\lesssim h^\alpha$，可用[磁化幂界](../../../../phase-diagram/work/anisotropy/modulus.md#结论)。写 $m_i(r,h)=\langle X_i\rangle_{r,h}$。由实场凸性再用 Jensen，
$$
      \limsup_L\int V^{-1}\sum_i m_i(r,h)\,d\mu_L(r)
          \le \limsup_L\frac1{hV}
                  \log\int e^{V[P_r(0,2h)-P_r(0,0)]}\,d\mu_L(r)
          \lesssim h^\alpha .                                       \tag{5}
$$
转回梯度边表时，用 $q=2\pi/L$ 和两份势
$$
       f_i^1=\frac{\sin(q i_1)}{2\sin(q/2)},\qquad
       f_i^2=\frac{\cos(q i_1)}{2\sin(q/2)} .
$$
各份的边差平方和都是 $V/2$。记 $\Gamma_r(f)$ 为该表的 $XY$ 旋转曲率，按[两角流之差](shear.md#从实根到两个角流)等于
$$
     h\sum_i m_i(r,h)f_i^2
          -h^2\left\langle\left(\sum_i f_i Y_i\right)^2\right\rangle_{r,h}.
$$
两份边差的交叉权相加为 $\cos(q(i_1-j_1))$。接触权相加为一。由[有向局部累积量 (1)](directed.md#有限阶控制)在零偏移下的两边连通估计，固定 $h>0$ 有
$$
        \rho_{r,L}(h)=V^{-1}\sum_{\ell=1}^2 \Gamma_r(f^\ell)+o_L(1)
$$
一致于半径表。确实每对边的权误差至多 $C q^2 d(i,j)^2$，乘上指数尾后逐行可和。无须单份表平移不变。

对每份势，按[稀疏观察的实根](shear.md#观测与带符号的源)给定半径后观察 $Y$，根参数记为 $\lambda_j^\ell$。选 $0<\epsilon<1$，
$$
                h^{\alpha(1-\epsilon)}\le p\le1,
                         \qquad H=h^{-\alpha(1-\epsilon)} .
$$
$\mathbb E$ 先用零场半径律，再用给定半径的真实正场与观察随机数。则
$$
 \boxed{\qquad
       Q_3(h)\le C h^{\alpha\epsilon}+
           \limsup_L V^{-1}\mathbb E
                  \sum_{\ell=1}^2\sum_{|\lambda_j^\ell|>H}
                                      (\lambda_j^\ell)^2 .
 \qquad}                                                            \tag{6}
$$
沿用[同号荷推导](shear.md)的实根式 (1)、(3) 和角流及抽样式 (4)、(5)。对不同半径，点场仍为实际坐标 $hX_i$，缩放后的标签和矩公式只须保留外腿半径。上界中的 $M_L^2$ 改为 $V^{-1}\sum_i m_i(r,h)$，因为每项 $m_i m_j\le m_i$ 且相关下标只相差有界步数。第一矩的 $M_L$ 同样换为该平均。故接触与抽样项、截断根项合计至多 $C(p^{-1}+H)h^\alpha$，即 (6) 的首项。

在此范围，全部根平方和除以体积的平均有界，而大根数的平均密度至多 $C h^{\alpha(2-\epsilon)}$。因此只需对一种允许的观察率取得 $2+\gamma$ 阶根的绝对幂和每体积有界，$\gamma>0$，便对全部固定有限 $N\ge3$ 得出 $g(t)\lesssim t^{2+\eta}$。这里的半径律和两份势均已给定。尚缺大根尾界，即便得到这样的小幂增益也不直接给出三次上界。
