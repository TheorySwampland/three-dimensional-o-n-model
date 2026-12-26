# 保持远侧资料不动的切向标签检验

**研究推导，待复核。** 在[全格整面试验](parallel.md)中，$\pi$ 是当前完整零层的律，$\mu$ 是相隔正比例的远侧记录 $W$ 的律，$P=\mathcal L(X_0,W)$，$Q=\pi\otimes\mu$。设标准柱曲率一致有界。以 $\tau_s$ 表沿一条切向坐标平移 $s$ 格，只移动 $X_0$，始终保持 $W$ 不动。以下将[单层有限字母的排除](../locality/label.md)扩展到依赖于 $W$ 的标签，允许实际样本上的幂次误差。用到正转移的谱锥和一项切向低密度集命中界。

## 起点用真实密度，路径用确定平移

设 $u=dP/dQ$。固定 $A<\infty$，沿任意整数步长 $1\le s\le L$，
$$
      \boxed{\quad
       \lim_{\delta\downarrow0}\limsup_{L\to\infty}
             Q\left\{\min_{0\le j\le A L/s}
                         u(\tau_{js}X_0,W)\le\delta\right\}=0 .
          \quad}                                                      \tag{1}
$$
这里 $\tau_s$ 与法向转移不同，没有要求它是正自伴。事实上下式还可取步长一，检验全部整数位置。

沿任一 $\delta_L\downarrow0$，记 $D=\{u\le\delta_L\}$，$N=\lceil AL/s\rceil$、$M=\lceil L/s\rceil$，$V$ 为 $Q$ 上的切向 $s$ 步平移算子。由 $Q$ 出发，令 $\sigma$ 为在 $0,\ldots,N$ 中首次到达 $D$ 时的状态未归一分布相对 $Q$ 的密度。轨道是确定可逆的。由平移不变性，任意整数区间 $I$ 有
$$
                 \sum_{j\in I} V^j\sigma\le N+|I| .
$$
确实，给第一次命中的位置再加上 $I$ 内各步数，各位置只计一次，均落入一个长至多 $N+|I|$ 的确定区间。两种平移符号均可使用。于是
$$
        \left\|M^{-1}\sum_{j\in\mathbb Z}e^{-|j|/M}V^j\sigma
                                                   \right\|_\infty\le C_A .
$$
所用卷积在切向原格动量 $p$ 上的乘子为
$$
       \frac{1-e^{-2/M}}{M|1-e^{-1/M+isp}|^2}
                         \ge \frac{c}{1+M^2s^2 |p|^2} .
$$
由[整层联合谱锥](../../ward/flux/cone.md#联合谱的下界)和整面 Markov 性，法向一步 $K$ 和 $V$ 可联合取谱，$K=e^{-H}$、$H\ge c|p|$。因此对任意固定 $a>0$，
$$
                  \|K^{\lfloor aL\rfloor}\sigma\|_2\le C_{a,A}.       \tag{2}
$$
这是在 $L^2(\pi\otimes\mu)$ 中计算，附加资料坐标没有参与两个运动。

写 $u=K^n f$，$n\asymp L$，$f$ 为[中间层密度](parallel.md#同一记录沿法向移动)，一致可积。取 $m=\lfloor n/2\rfloor$。对任意固定 $B>0$，
$$
      \langle K^m\sigma,K^{n-m}(f\wedge B)\rangle\le\delta_L .
$$
由 (2) 和[非负两端的小量传播](barrier.md#非负两端的小量传播)，在右侧内积中将 $n-m$ 换成 $\lfloor bL\rfloor$ 仍趋零，对任意固定 $b>0$ 成立。此时
$$
   \begin{aligned}
      \int\sigma\,dQ
       &\le o(1)+ C_{A,c}\|(1-K^{\lfloor bL\rfloor}(f\wedge B))_+\|_2\\
       &\le o(1)+ C_{A,c}
           \big(\|1-K^{\lfloor bL\rfloor}f\|_1+\|f-f\wedge B\|_1\big)^{1/2}.
   \end{aligned}
$$
第二行用正部至多一。第一项由[远距总变差](parallel.md#同一记录沿法向移动)在 $b$ 大时至多 $C b^{-1/4}$。先送 $L\to\infty$，再送 $b,B\to\infty$ 即得 (1)。

## 依赖远资料的短标签表

令 $R=R(X_0,W)\in[0,1]$ 可沿原格步数改变。设对任意固定小 $\eta>0$，
$$
              E_P|\tau_s R-R|^2\le C_\eta (s/L)^{2-\eta},
                          \qquad 1\le s\le L .                       \tag{3}
$$
固定 $0<\nu\le1$。每份 $W$ 允许至多 $L^{\nu/4}$ 个实值。若 $R$ 到这些值的平方距离在 $P$ 下平均至多 $C L^{-\nu}$，则对 $s=\lceil L^{1-\nu/2}\rceil$，$N=\lceil A L/s\rceil$，有
$$
                        E_Q|\tau_{Ns}R-R|^2\to0                      \tag{4}
$$
对每个固定 $A$ 成立。特别地，允许用其它任意辅助资料选择标签，只需候选值依赖 $W$，因为最近标签只会减小误差。

令 $R_j=\tau_{js}R$，$q_j$ 为最近标签，$e_j=R_j-q_j$。同一个 $W$ 下标签候选不变，故按[擦除重复标签](../locality/label.md#沿空间平移擦除重复的字母)，
$$
        |R_N-R_0|^2\le C L^{\nu/4}
               \left(\sum_{j=0}^N e_j^2+\sum_{j=1}^N|R_j-R_{j-1}|^2\right).
$$
在 (1) 的好事件上逐项以 $1/\delta$ 倍的真实律取期望，用平移前的 $Q$ 不变及 (3) 得到上界
$$
              C_\delta L^{3\nu/4}
                             (L^{-\nu}+L^{-(2-\eta)\nu/2})\to0
$$
只需 $\eta<1/2$。在坏事件上用有界性，再用 (1)，得 (4)。

若另有 $0\le H(X_0,W)\le1$，它在 $X_0$ 中只用直径 $C L$ 的片，且 $E_P|H-R|^2\to0$，则
$$
                  E_W\operatorname{Var}_\pi H(X_0,W)\to0 .          \tag{5}
$$
事实上由[双向一致绝对连续](parallel.md)可在 $Q$ 下将 $R$ 换成 $H$。固定 $W$，取 $A$ 充分大，[任意块最大相关](../../continuity/maximal.md#结论)使两份 $H$ 的相关系数至多一半，平方差均值下控方差。这里用 $P$ 下的误差可以任意慢，只有标签距离和 (3) 需要指数。
