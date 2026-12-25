# 两份真实前史的局部似然展开

**研究推导，待复核。** 以下有限维公式用来构造[局部响应的余量](table.md#只需一次缩放)。给两份概率分别截断它们自己的条件核，避免在第一份典型边界上估计第二份条件核的长程尾部。

## 一次截断后的有号测度

给有限个连续或离散的读数 $Y_1,\dots,Y_n$ 和两份联合律 $P,Q$，假设相对同一乘积参考有严格正的密度。依次读取，$J_i\subset\{1,\ldots,i-1\}$ 是预选的短前史。记给定这些前史时的密度为 $p_i(y_i\mid Y_{J_i})$ 和 $q_i(y_i\mid Y_{J_i})$。置
$$
 \begin{aligned}
    C_i&=\log(q_i/p_i),\qquad C=\sum_i C_i,\\
    E_P&=\sum_i I_P(Y_i:Y_{<i}\mid Y_{J_i}),\qquad
    E_Q=\sum_i I_Q(Y_i:Y_{<i}\mid Y_{J_i}).
 \end{aligned}
$$
用 $\|\cdot\|_{\rm var}$ 表有号测度的变差质量。则
$$
   \boxed{\qquad
    \|Q-P-C P\|_{\rm var}
        \le C_0\left(\sqrt{E_P}+\sqrt{E_Q}
                    +\mathbb E_P C^2+\mathbb E_Q C^2\right).
           \qquad}                                                   \tag{1}
$$
因而若 $|F|\le1$，有
$$
  \left|\mathbb E_Q F-\mathbb E_P F-
                         \sum_i\operatorname{Cov}_P(C_i,F)\right|
                   \le 2\|Q-P-C P\|_{\rm var}.                       \tag{2}
$$
这些常数不依赖 $n$，右侧可用 $n\sum_i\mathbb E C_i^2$ 代替 $\mathbb E C^2$。

把 $\prod p_i,\prod q_i$ 分别作为新密度定义 $\widetilde P,\widetilde Q$，因为每个因子只读更早的坐标，两者均归一。熵链式公式给 $D(P\|\widetilde P)=E_P$，$D(Q\|\widetilde Q)=E_Q$，且 $d\widetilde Q/d\widetilde P=e^C$。在 $|C|\le1$，先换成两份新律，利用 $|e^C-1-C|\le C_0 C^2$，再把有界的 $C^2\mathbf1_{\{|C|\le1\}}$ 换回 $P$。三步中替换的代价由 Pinsker 控制。在 $|C|>1$ 直接按原律计算，$1+|C|\le2C^2$ 即可，得 (1)。对 $F-\mathbb E_PF$ 使用变差质量即得 (2)。若不截断，余项质量恰是 $D(P\|Q)$，因为 $e^C-1-C\ge0$。这里没有预设 $P,Q$ 的密度比有任何一致正负幂矩。

## 高斯平滑下的短前史比较

设 $X,X'$ 为两份欧氏信号，读数为加独立标准高斯。取任意耦合，写 $\delta=X-X'$，$\lambda_r=(\mathbb E|\delta|^{2r})^{1/(2r)}$，$1\le r<\infty$。两份读数的律仍记 $P,Q$，则
$$
       \left\|\log\frac{dQ}{dP}\right\|_{L^r(P)}
         +\left\|\log\frac{dQ}{dP}\right\|_{L^r(Q)}
                              \le C_r(\lambda_r+\lambda_r^2).        \tag{3}
$$
常数与维数无关。可将 $\lambda_r$ 取为 $W_{2r}$ 距离。事实上先在同一耦合上给出 $X,X'$，条件噪声均值分别为零和 $-\delta$，以 $Y=X+Z$ 记第一份的读数。丢掉两信号后，Jensen 给
$$
      \log\frac{dP}{dQ}(Y)
        \le \mathbb E\left[ Z\cdot\delta+\tfrac12|\delta|^2
                                                \,\middle|\,Y\right].
$$
右端的 $r$ 阶范数由先积独立的 $Z$ 得 (3) 的上界，故已控制左端正部。对负部，改用 $Q$ 积分只会放大，再用交换后的同式。即得 (3)。

只想控制单个 $C_i$ 时，分别用于 $J_i\cup\{i\}$ 的联合律及 $J_i$ 边缘，两份对数密度相减即为 $C_i$，同一个耦合足够。选择 $r=2$ 可用于 (1)，选较大的 $r$ 可在先对独立噪声积分后获得[单窗响应](cosine.md)所需的局部 $L^r$ 界。

## 每个真实熵尾只看预测

对任一份真实律，$Y_i=X_i+Z_i$，$Z_i$ 独立标准高斯，且与其它噪声及所有信号独立。令 $Y_i(s)=\sqrt s X_i+Z_i$，$0\le s\le1$。有
$$
      I_P(Y_i:Y_{<i}\mid Y_{J_i})
           =\tfrac12\int_0^1
                  \mathbb E_P\left|
                     m_{<i}(s)-m_{J_i}(s)\right|^2 ds,              \tag{4}
$$
其中 $m_D(s)=\mathbb E_P[X_i\mid Y_D,Y_i(s)]$。确实 $Y_i(s)$ 给定 $X_i$ 后独立于此前的全部记录，互信息链式公式将左端写成给定短前史与给定全前史时的单通道信息之差。两个信息对 $s$ 求导各给相应最小均方误差的一半，相减再用条件投影勾股公式即为 (4)。也可用[报告对数比值](../pressure/response.md#比值过程)，把起始资料改为短前史，附加端点为其余长前史，积分限改成 $[0,1]$。对有界格点信号直接成立。磁窗信号有全部固定矩时可按混合高斯似然微分及高矩截尾，或在有限时间先将均方创新鞅按能量停下，已知 $\mathbb E|X_i|^2<\infty$ 保证去掉停时。

特别是左右两份分别使用 (4)，无需在 $P$ 的样本上用 $Q$ 的预测去计算 (4)。短前史的 $C_i$ 自身仍涉及两份密度，不过由 (3) 只用局部信号的耦合即可。
