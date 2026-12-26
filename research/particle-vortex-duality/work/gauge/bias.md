# 两个真空之间可辨认的整份长波偏置

**研究定理，推导待复核。** 用[和差实验](predict.md#只改变要预测的量)，上端 $s$、下端 $t$ 都取齐次单侧真空，$s\ge t$，先不放点荷。设 $\omega$ 是共同记录，$U,V$ 是两端在同一有限组实光滑紧支向量窗 $F_j$ 上的读数，
$$
            U_j=L^{-3/2}J_s(F_j(\cdot/L)),\qquad
            V_j=L^{-3/2}J_t(F_j(\cdot/L)).
$$
按每层送体积、再去格距、最后 $L\to\infty$。记
$$
   C_{ij}=c_e^2(\Pi_T F_i,\Pi_T F_j),\qquad
   Q_s=w_s C,\quad Q_t=w_t C,\quad B=Q_s-Q_t .
$$
$w_s,w_t$ 用各自选定的侧，$c_e=e/(2\pi)$。以下的记录函数在每个有限环面上计算。这一页只对相应概率、距离及分布取极限。

## 有限尺度的似然与极限

令 $P_a$ 表上端用 $e^{a\cdot U}$ 正偏置后的记录概率，$a\in\mathbb R^k$。置 $M=E[U\mid\omega]$，由**原无偏**实验一次确定。则
$$
 \boxed{\qquad
     M\ \Longrightarrow\ \mathcal N(0,B)\quad(P_0),\qquad
     \frac{dP_a}{dP_0}=\exp\{a\cdot M-\tfrac12 a^\mathsf T B a\}
                                +o_{L^p(P_0)}(1).
   \qquad}                                                          \tag{1}
$$
误差对每个有限 $p$、$a$ 在实紧集上一致。于是 $P_a$ 下 $M$ 趋于 $\mathcal N(Ba,B)$。对任何一组固定的偏置，用整份记录或只用 $M$ 所能达到的有界损失之差趋于零。具体地，可在给定 $M$ 时按无偏条件分布再抽记录，此法恢复每个 $P_a$ 在总变差下误差趋零。

事实上由[两份长波律](../current/boost.md#结论)及[高斯余项 (2)–(3)](innovation.md#结论)，$M$ 有所述极限。权的转移为
$$
    \frac{dP_a}{dP_0}
      =\frac{E[e^{a\cdot U}\mid\omega]}{E e^{a\cdot U}}
      =\frac{e^{a\cdot M}\ E[e^{a\cdot(U-M)}\mid\omega]}
               {E e^{a\cdot U}}.
$$
由 Jensen，$M$ 有共同的各阶指数矩。将第二因子换为 $\exp(a^\mathsf T Q_t a/2)$，用 Hölder 即得 (1)。按 $M$ 恢复记录使密度变成原密度对 $M$ 的条件期望，故最后的总变差结论成立。

## 对称号的最小错率

取偏置 $\pm a$，记 $\Phi$ 为标准正态分布函数。若 $\sigma_s^2=a^\mathsf T Q_s a$，$\sigma_t^2=a^\mathsf T Q_t a$，则与[恒磁源实验](error.md#点荷与恒源)相同的两种观察，在固定 $k_0$ 次独立取样后有
$$
 \boxed{\begin{aligned}
     e_{\rm record}&\longrightarrow
                 \Phi\big(-\sqrt{k_0(\sigma_s^2-\sigma_t^2)}\big),\\
     e_{\rm true}&\longrightarrow
                 \Phi\big(-\sqrt{k_0\sigma_s^2}\big).
 \end{aligned}}                                                      \tag{2}
$$
用两密度较小者的积分的一半。在 (1) 的极限中只需看各次 $a\cdot M$ 之和，标准化后得到第一式，退化情形取 $1/2$。第二式同理由真实场的高斯极限得到。若 $a$ 合成的窗横向非零，则损失严格正当且仅当 $w_t>0$。这项检验可令两处都为右侧，也可令下端取左侧。原恒源体积检验只能读右侧二次项。

## 振幅增长而物理强度趋零

此节取两份**右侧**真空。令 $\lambda_L\to\infty$、$\lambda_L=o(L^{3/2})$，偏置取 $\pm\lambda_L a$。以 $e_{\rm record}^{[2]},e_{\rm true}^{[2]}$ 表同一未知号下独立观察两次的错率。则
$$
 \boxed{\begin{aligned}
       \lim\frac{-\log e_{\rm record}^{[2]}}{\lambda_L^2}
                              &=\sigma_s^2-\sigma_t^2,\\
       \lim\frac1{\lambda_L^2}
                    \log\frac{e_{\rm record}^{[2]}}{e_{\rm true}^{[2]}}
                              &=\sigma_t^2 .
 \end{aligned}}                                                      \tag{3}
$$
这里不用把 (1) 外推到变动的复盘。直接用[二次取样 (1)–(2)](error.md#一条概率事实)，对记录，亲和系数的负对数恰为
$$
               \log E e^{\lambda_L a\cdot U}
                         -\log E e^{\lambda_L a\cdot V}.
$$
对真实场则只有第一项。两个独立样本带来的对数误差只有 $O(\log(2+\lambda_L))$，由 Maxwell 支配。各项用[连续真空任意小振幅 (8)](../guard/equality.md#全空间的任意小振幅)，即得 (3)。

若 $w_t=0$，还有对任意 $\eta>0$
$$
            \limsup\lambda_L^{-2}
                   \log\Pr\{|U-M|>\eta\lambda_L\}=-\infty .         \tag{4}
$$
确实对每个坐标用[预测的指数界 (5)](predict.md#用同一估计量看零频二点)，在任意固定 $c>0$ 下 $E\cosh(c\lambda_L(U_j-M_j))$ 的归一对数上极限为零。指数 Markov 后让 $c\to\infty$ 即可。按 Hölder，在任意 $\pm\lambda_L a$ 偏置下 (4) 仍成立，估计量保持无偏定义。特别 $w_t=0$ 时一次观察也能按 $M$ 达到真实磁通的最佳中偏差指数。真实错率是 $E e^{-\lambda_L|a\cdot U|}/(2E e^{\lambda_L a\cdot U})$，分子对数为 $O(\lambda_L)$。在正偏置下按 $M$ 误判只可能有 $a\cdot U\le\eta\lambda_L$ 或估计误差超过此界，前一项用无偏概率乘偏置指数上限，再送 $\eta\downarrow0$。负偏置同理。

由此若存在 $h_*(t)=0$ 且 $w_{t+}=0$ 的质量，则从零场到一切上述中偏差剂量，最优指数没有损失，但[任意非零的固定恒源](error.md#点荷与恒源)都有严格的体积指数损失。若 $w_{t+}>0$ 且 $m_1(t)>0$，(2) 有严格的辨号损失，单位点号却按长度指数可辨。这两种情形尚未排除。
