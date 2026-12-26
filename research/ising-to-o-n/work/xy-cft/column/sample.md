# 在一份零场自由盒样本上估计共形缺损

**原格推导，待复核。** 三维临界自由 XY。给定整数 $R\to\infty$ 和任意 $M_R\to\infty$，只取一份半边长 $\lfloor M_RR\rfloor$ 的零场自由盒样本。下面的统计量使用多个分离小盒的空间平均。它在同一场律子列上依概率逼近[取补磁表的缺损](detector.md)乘一个严格正因子。磁单位也从这一份样本估计。没有把单次样本的某个精确零值作为判据。

## 位置与强度

记 $Q_s$ 为半边长 $\lfloor s\rfloor$ 的格点闭盒。取整数 $L=L_R\to\infty$ 足够慢，令 $m=\lceil e^{L^4}\rceil$，$4m^3\le M_R$。用 $m$ 个小盒 $x_j+Q_{LR}$，其中 $x_j=j m R e_1,\ 1\le j\le m$，这里 $e_1$ 为格轴。下文所有局部位置都以该小盒中心为原点。写 $X=\cos\theta,\ z=e^{i\theta}$。取
$$
   H_j^0=\sum_{u\in Q_R} X_{x_j+u},\qquad
   \widehat\beta_R^2=\frac1m\sum_{j=1}^m (H_j^0)^2,\qquad
                       \widehat h_R=1/\widehat\beta_R .              \tag{1}
$$
若分母为零，规定统计量为零。符号 $\widehat\beta_R$ 只用于盒磁矩的经验均方根。

沿用[小球中的报告表](detector.md#试验) $f_{t,\sigma}$ 和固定空间方向 $e$，取 $1\le t\le2$。可只用前 $J(R)\to\infty$ 项，速度任意。用 $z^{+}=z,\ z^{-}=\bar z$，在每个小盒计算以下三项，取 $h=\widehat h_R$，
$$
 \begin{aligned}
     V_j(t)&=\frac h2\sum_{u\in Q_{LR},\sigma}
                   (1-f_{t,\sigma}(u/R)) z_{x_j+u}^\sigma,\\
     U_j(t)&=-\frac h2\sum_{u\in Q_{LR},\sigma}
        [K_e(u/R)\cdot\nabla f_{t,\sigma}(u/R)] z_{x_j+u}^\sigma,\\
     G_j(t)&=\frac h2\sum_{u\in Q_{LR/2},\sigma}
           (e\cdot u/R)(1-f_{t,\sigma}(u/R)) z_{x_j+u}^\sigma .
 \end{aligned}                                                      \tag{2}
$$
另令 $V_j^0=h\sum_{u\in Q_{LR}}X_{x_j+u}$。这几项全由原始零场样本取得，复指数只用于计算。置
$$
 \begin{aligned}
   \widehat Z&=\max\left\{\tfrac12,\ \tfrac1m\sum_j e^{V_j^0}\right\},\\
   \widehat A(t)&=\frac1{m\widehat Z}\sum_j\Re(e^{V_j(t)}U_j(t)),\qquad
   \widehat B(t)=\frac1{m\widehat Z}\sum_j\Re(e^{V_j(t)}G_j(t)),\\
   \widehat W_R(t)&=\widehat A'(t)\widehat B(t)
                              -\widehat A(t)\widehat B'(t).
 \end{aligned}                                                      \tag{3}
$$
导数逐项对测试系数求，不改变原样本或场强。

## 结论

令 $\Phi_R\to P$ 指相应**无限零场自由态**的[轴距单位](curve.md#可以固定的试验)聚点收敛。记
$$
      t_P^*=\|\Phi^1(\mathbf1_{[-1,1]^3})\|_{L^2(P)}^{-1}>0 .
$$
在齐次强度参数 $t_P^*$ 的[有向过程](../operator/cloud.md#局部全变差)上，令 $A_P^*(t),B_P^*(t)$ 为[给定无报告后的两个均值](detector.md#试验)，$Z_P^*(t)=E F_t$ 为无报告概率。定义
$$
       W_P^*(t)=Z_P^*(t)^2\,
                 [(A_P^*)'(t) B_P^*(t)-A_P^*(t)(B_P^*)'(t)] .
$$
则对固定 $t\in[1,2]$，以及独立于样本的均匀 $T\in[1,2]$，
$$
  \boxed{\quad
      \widehat W_R(t)\longrightarrow W_P^*(t),\qquad
      \widehat W_R(T)-W_P^*(T)\longrightarrow0
                       \quad\text{依概率}.
  \quad}                                                            \tag{4}
$$
$P$ 共形协变当且仅当 $W_P^*\equiv0$，否则 $W_P^*(T)\ne0$ 几乎必然。因而
$$
 \begin{aligned}
    &\text{所有磁聚点共形协变}
               \ \Longleftrightarrow\ \widehat W_R(T)\to0
                                      \ \text{依概率},\\
    &\text{存在共形协变的磁聚点}
              \ \Longleftrightarrow\,
                 \liminf_R E\min(1,|\widehat W_R(T)|)=0 .
 \end{aligned}                                                      \tag{5}
$$
亦可消去取参随机性，在同一份样本上用 $\int_1^2\min(1,|\widehat W_R(t)|)\,dt$。这些检验没有给出 W，不同的共形场仍需判等。

这里 $t_P^*$ 不一定校准到单位场端强度，需要说明上一个判据为何可用。对任意 $s>0$，令 $\rho=s p_P'(s)$，$r=\rho^{-1/3}$。将有向点的位置乘 $1/r$，由[伸缩变元 (2)](choice.md#单位随倍率的变化)及[点表变换](../operator/activity.md#伸缩生成元)，得到 $S_rP$ 的单位强度过程。其背景参数为 $r^3 a_P(r)s$。把测试改成 $f_{t,\sigma}(r x)$，两个均值 $A,B$ 都乘 $1/r$，因为 $K_e$ 二次齐次而梯度多一个 $r$。小球、稠密性和第一项非零条件均保留，$C^1$ 界只变固定倍数。因此[一次取参判据 (2)](detector.md#试验)适用，$S_rP$ 与 $P$ 的共形协变条件等价。

## 单盒均值

先在全格零场取
$$
      \beta_R^2=E_\infty (H_1^0)^2,\qquad h=1/\beta_R .
$$
有 $\beta_R\asymp R^3 a_R$，沿当前列 $R^3 a_R h\to t_P^*$，由格点二点上盖、分离极限及盒边界零体积即得。令 $\mathcal N_R^{L}$ 为仅在 $Q_{LR}$ 加齐次 $h$ 的有向表，位置在缩放后的格点上。按[点表生成式 (3)](../operator/cloud.md#格点上的精确过程)，
$$
 \begin{aligned}
   \frac{E_\infty(e^{V_j(t)}U_j(t))}{E_\infty e^{V_j^0}}
     &= E_{\mathcal N_R^{L}} F_t
             \left[-\sum\frac{K_e(x)\cdot\nabla f_{t,\sigma}(x)}
                                     {1-f_{t,\sigma}(x)}\right],\\
   \frac{E_\infty(e^{V_j(t)}G_j(t))}{E_\infty e^{V_j^0}}
     &= E_{\mathcal N_R^{L}} F_t
                   \sum_{x\in Q_{LR/2}/R} e\cdot x .
 \end{aligned}                                                      \tag{6}
$$
右边 $F_t$ 与方括号或计数一起取期望。确实指数变权对应每枚点乘 $1-f_{t,\sigma}$，再标记一枚位置或一枚计数。第一项中导数消去了该枚的 $1-f$，第二项保留这个因子。右边为实数。也可对 $t$ 再求一次导数。

把 (6) 中的过程换成全格齐次过程，误差及其一次导数误差均为 $O(e^{-cL})$。用[正背景截断比较](../operator/midpoint.md#在大盒中看一次局部统计量)的格点证明。对于检测小球和内半盒中的任一物理单位胞，容斥上盖只需在这两处加局部正指数，外部遗漏场与新增场的混合压强用补齐全格后的齐次横核控制。由[整行指数尾](../operator/absorb.md#正密度的真实质量)即得指数小量，允许固定的额外局部计数指数权。在第二式中求和至多损 $C L^4$，可改小指数。这个比较不要求 $Q_{LR}$ 以外的场有正下界。

在全格齐次过程中，第二式可先截到任意固定大 $Q_K$ 再取极限。的确外环的计数一阶空间矩均值为零，由反射对称。与小球读数的协方差尾由[整半空间最大相关](../operator/activity.md#整个半空间的最大相关系数)的原格估计控制，按物理胞求和仍为 $O(e^{-cK})$。也可用[取补表的两组分离](../operator/dependence.md#多组与非齐次背景)及局部指数矩。球表及其导数是否取前 $J(R)$ 项不影响尾界，且固定支撑上系数一致收敛。固定 $K$ 时用[点表的局部极限](../operator/cloud.md#局部全变差)，格胞代表点与连续位置的误差由测试一致连续性及边界薄带控制。故 (6) 两式及其一次导数分别趋于 $Z_P^* A_P^*, Z_P^* B_P^*$ 及相应导数。作行列式时 $Z_P^*$ 的导数项相消。

## 空间平均与同样本校准

先仍在全格零场，取固定 $h=1/\beta_R$。对 (3) 中各个求和项及其一次 $t$ 导数记为 $Y_j$，暂不除以经验分母。还允许加入 $Y_j=(H_j^0/\beta_R)^2$。有
$$
         E_\infty |Y_j|^4\le e^{C L^3},\qquad
         \operatorname{Var}_\infty\left(\tfrac1m\sum_j Y_j\right)
                            \le e^{-c L^4}.                         \tag{7}
$$
第一式也适用于把 $h$ 换成 $b h$ 后先取一次 $b$ 导数、再取 $1/2\le b\le2$ 的上确界。具体地，局部线性磁窗的任何固定阶矩由复 Wick 按单位物理盒求和，至多损 $L$ 的固定幂。$V_j$ 的实部是第一分量纵场，系数在 $[0,h]$。对任一固定指数 $q$，
$$
         E_\infty e^{q\Re V_j(t)}
          \le\exp[|q|h |Q_{LR}| M(|q|h)]\le e^{C_q L^3}
$$
用 Ginibre、全局反号及[全尺度单位](../operator/field.md#全尺度单位)。$V_j^0$ 同样。取 $b$ 的上确界时，正负两端指数之和即可上盖。以 Hölder 吸收多项式因子得第一式。

对于不同的 $i,j$，两盒的全部原自旋联合律到边缘乘积律的总变差至多 $C(L/m)^\xi$，$\xi>1/2$。这是[两组扭转比较 (1)](../../ising-ii/annulus/twist.md#有限图定理)及[小接线 (1)](../smoothing/pin.md)在各自距中心 $mR/4$ 的外截断上的应用。先得到相对两份自由盒边缘乘积的逐点上界，再以同样的总变差控制各边缘，即可改为实际边缘的乘积。最大耦合和 Cauchy 将 $Y_i,Y_j$ 的协方差上界给为 $e^{C L^3}(L/m)^{\xi/2}$。对角由第一式，平均得到 (7)。

因此 (1) 中 $\widehat h_R/h-1=O_{\Pr}(e^{-c' L^4})$。在同样本中把各项的场强换成它，用第一式的 $b$ 导数上盖和 Markov 不等式，平均误差仍为 $O_{\Pr}(e^{-c''L^4})$。由 $E_\infty e^{V_j^0}\ge1$，经验分母以趋于一的概率超过 $1/2$。结合 (6) 的有界极限，即得 (4) 的固定 $t$ 版本。这里无须用另一份样本校准。

最后将样本改成任务中的有限零场自由盒。所有读数支在 $Q_{2m^2R}$ 内，按[内区删边 (7)](bit.md#一层实现和有限误差)总变差误差至多 $C m^{-\xi}$。因此同样收敛。对独立的 $T$，把固定 $t$ 的误差概率积分，用有界收敛即得 (4)。再用紧性对任意格距子列取磁聚点，结合 (2) 型[无原子检验](detector.md#试验)，即得 (5)。

本页的 $M_R$ 可任意慢增长，因只须另选更慢的 $L_R$。它没有给出一个预定有限盒在临界点已能辨别任意小缺损的保证，也没有给出 (5) 上侧所需的概率极限。
