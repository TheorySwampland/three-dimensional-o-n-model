# 在相同逐点删率下检测沿臂删星的额外损失

**研究推导，待复核。** 三维最近邻零场 XY。假设 $\beta_\chi<\beta_c$，在开温带内的同一满测温度集上工作。$I_x$ 是从 $o$ 出发的普通无限臂是否访问 $x$，$q_x=A(x)=\mathbb E I_x$。令 $\Pi_x$ 为[远离受访点的全部一次计数](profile.md)中的投影。这些量都在未删改的实际单臂及其整份有向流上读出。

## 两个端点与中间比较

以下 $S$ 均为有限点集，不含 $o$。把 $S$ 中各点的所有入射键删除，记
$$
             \lambda(S)=\lim_{|b|\to\infty}\frac{G^{\setminus S}(o,b)}{G(b)}.
$$
这里 $\lambda(\varnothing)=1$，并且 $0\le\lambda\le1$。对有限处改动可按[整星删除](../../../ising-to-o-n/work/xy-threshold/dormant/sprinkle.md#结果)取此极限，也可直接用有限改权的角 Fourier 展开和[一荷分离](../../../ising-to-o-n/work/xy-threshold/separation.md#结论)。对 $x\notin S$，
$$
                 0\le\lambda(S)-\lambda(S\cup\{x\})\le q_x .         \tag{1}
$$
确实在有限图按[删点的普通开迹比较](../interface/prune.md#剪去边缘)，损失至多是改图中的 $c^{\setminus S}(2x-o-b)$。这由 Ginibre 至多为原图的矩，送盒、除以 $G(b)$ 再送远即得。

取 $D=\{x:R<|x|_\infty\le L\}$，$L>R$ 为整数。给定整臂后，在 $D$ 各点独立作删除，实际删率是
$$
          p_x(t,u)=1-(1-u q_x)[1-(1-t)q_x-t I_x],
              \qquad 0\le t,u\le1 .
$$
这可视作以 $q_x$ 的独立抽取逐点切换到真实访问的指示，另加一套独立删率 $u q_x$。切换期间每点边缘删率始终是 $1-(1-u q_x)(1-q_x)$。令 $\Phi(t,u)$ 为 $\lambda$ 的全部平均。

* $t=0$ 时，删点独立且删率至多 $2q_x\lesssim |x|^{-1}$。由[独立整星删除](../../../ising-to-o-n/work/xy-threshold/dormant/sprinkle.md#结果)及单调性，$\Phi(0,u)\to1$ 关于 $L,u$ 一致。
* $t=1$ 时，至少删去了 $D$ 中的整条臂迹。任一固定 $R$，先送 $L\to\infty$ 就有 $\Phi(1,u)\to0$ 关于 $u$ 一致。由[实际臂的整段削弱](../../../ising-to-o-n/work/embedding/association/last-exit.md#结论)，按实际占用时间 $T_x$ 取半径 $\sqrt{1-T_x}$ 后到无穷的响应为零。这些半径几乎处处严格正，恢复固定 $Q_R$ 仍为零，见[有限根改动](../../../ising-to-o-n/work/embedding/association/tail-cost.md#耗尽次序)。删去全部被访点的星只会更小。

## 逐点代价的平方和

对每个 $x\in D$，按上述规则只在 $D\setminus\{x\}$ 选删点集 $S$。定义
$$
    D_x=D_x(t,u)=\mathbb E_{\rm 删点}\big[\lambda(S)-\lambda(S\cup\{x\})
                                                  \mid (I_v)_v\big].
$$
这是原臂上的函数，取值于 $[0,q_x]$。令 $d_x=\mathbb E D_x,\ m_x=\mathbb E[I_xD_x]$，$\iint$ 指对 $[0,1]^2$ 的 Lebesgue 积分。有限个 Bernoulli 变量的逐个微分给
$$
 \begin{aligned}
   -\partial_t\Phi&=\sum_{x\in D}(1-u q_x)(m_x-q_x d_x),\\
   -\partial_u\Phi&=\sum_{x\in D} q_x\big[(1-(1-t)q_x)d_x-tm_x\big].
 \end{aligned}                                                       \tag{2}
$$
令 $\epsilon_R=\sup_{|x|>R}q_x\to0$。以 $B=\iint\sum q_x d_x,\ C=\iint\sum m_x$，因 $\Phi\in[0,1]$ 且 $m_x,d_x\ge0$，有
$$
             (1-\epsilon_R) C\le 1+B,\qquad
             (1-\epsilon_R) B\le 1+\epsilon_R C .
$$
故充分大的 $R$ 上 $B+C\lesssim1$，且
$$
         \boxed{\qquad
          \iint\sum_{x\in D}\|D_x\|_2^2\le B\lesssim1 .
             \qquad}                                               \tag{3}
$$
第一式中的 $\|\cdot\|_2$ 只在原臂的律上取。由 (2) 第一行还可去掉 $1-u q_x$，总误差至多 $\epsilon_R(B+C)=o(1)$。

## 剩余项必须达到一

写
$$
             D_x^\perp=(1-\Pi_x)(D_x-d_x).
$$
则
$$
 \boxed{\quad
   \lim_{R\to\infty}\limsup_{L\to\infty}
    \left|\iint \sum_{x\in D}\mathbb E[(I_x-q_x)D_x^\perp]-1\right|=0 .
    \quad}                                                         \tag{4}
$$
事实上用 $D_x$ 时由两个端点和 (2) 已得此式。用[反向端的整组平方和 (1)](profile.md#结论)及 (3)，投影部分的贡献绝对值至多
$$
     \left(\sum_{|x|>R}\|\Pi_x(I_x-q_x)\|_2^2\right)^{1/2}
            \left(\iint\sum_{x\in D}\|D_x\|_2^2\right)^{1/2}
                                    \lesssim_\beta R^{-1/4}.
$$
从而即使同时读出与受访点相距至少 $|x|^{3/4}$ 的全部边，任意依赖于 $D,x,t,u$ 的一次计数预测也不能在 (3) 的平方代价下解释损失。

这给阈值重合的一项充分条件。只需对上述剩余项证明
$$
       \liminf_{R\to\infty}\liminf_{L\to\infty}
       \iint\sum_{x\in D} q_x^2
             \frac{(\mathbb E[D_x^\perp\mid I_x=1])_+^2}
                        {\|D_x^\perp\|_2^2}=0 ,                      \tag{5}
$$
零分母计零，便与 (3)–(4) 及 Cauchy 矛盾。例如有某个 $s>1/2-\epsilon$ 使
$$
      \big(\mathbb E[D_x^\perp\mid I_x=1]\big)_+
                \lesssim_\beta |x|^{-s}\,\|D_x^\perp\|_2
$$
就足够，其中 $A(x)\lesssim |x|^{-1-\epsilon}$。只需在假设存在的开温带中有正测度的温度满足 (5)。这里仍缺同时处理近处实际删星与远处非线性读数的估计。把受访点的邻域也放进[一次计数](profile.md)的证明时，条件于访问的局部度数已有来自双荷源的改动，不能再用该文分离支撑的上界。

## 把受访点附近的线性项也去掉

下面增加一批在整个切换过程中保持同分布的独立删点。两端的逐点删率依然完全相同。令 $\epsilon\in(0,1/2)$ 取自上文，$w_x=|x|^{-\epsilon}$，只把 $p_x(t,u)$ 中的 $1-uq_x$ 换成 $1-u w_x$。沿用这个新实验自己的 $D_x,d_x,m_x$，投影改用[包括全部边的版本 (7)](profile.md#包括邻域的加权版本)，写
$$
       D_x^*=(1-\Pi)(D_x-d_x).
$$
则 (4) 仍成立，将 $D_x^\perp$ 换成 $D_x^*$。特别地，如果存在固定 $\nu<\epsilon$ 使得
$$
       \boxed{\qquad
           \big(\mathbb E[D_x^*\mid I_x=1]\big)_+
                      \lesssim_\beta |x|^\nu\|D_x^*\|_2 ,
          \qquad}                                                  \tag{6}
$$
在任一假设开温带中正测度的温度上成立，就排除开温带。这里允许固定小幂的增长。要求对全部充分大的 $R$、$L>R$、$x\in D$ 和 $0\le t,u\le1$ 一致。

确实 $q_x\le w_x$ 在充分远处成立，故 $t=0$ 时只须用独立概率至多 $2w_x$ 的删点，原端点论证不变。在 (2) 首行只改 $1-uq_x$，第二行只改和号后的首个 $q_x$，两者都换成相应的 $w_x$。用 $B'=\iint\sum w_x d_x$ 和 $\sup_{|x|>R}w_x$ 代替 $B,\epsilon_R$ 后原来的两条不等式仍成立，所以
$$
             \iint \sum_{x\in D}\frac{w_x}{q_x}\|D_x\|_2^2
                    \le B'\lesssim1 .
$$
用倒数权 $q_x/w_x$ 计投影部分，由所引 (7) 总损失至多 $C_\beta R^{-\epsilon/2}$。这就证明全边投影的 (4)。另一方面，(6) 下剩余项的正贡献经 Cauchy 至多为
$$
               C_\beta \left(\sum_{|x|>R}
                           \frac{q_x^3}{w_x}|x|^{2\nu}\right)^{1/2}
                    \lesssim_\beta R^{-\epsilon+\nu}\longrightarrow0 ,
$$
与 (4) 矛盾。也可把 (6) 换成相应的积分检验，即 (5) 中用 $D_x^*$，把权 $q_x^2$ 换成 $q_x^3/w_x$。尚未控制这个剩余非线性项。仅用访问事件自身的概率作 Cauchy，需要的因子是 $q_x^{-1/2}$，达不到 (6)。
