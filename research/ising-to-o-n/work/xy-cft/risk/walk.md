# 真角揭露只需第一谐波

三维最近邻零场 XY，取 $\beta=\beta_\chi$ 的自由态。给定壳内的一份确定稀疏真角表后，再读一个分隔格层，在读取过程中偶尔走到相邻未知点。**每一步实际读真角，但只检验读取之前该点的条件磁化差。** 不须检验后验的高次谐波或另外添加外场。下述等价归约尚未给出能量趋零本身。以下为研究推导，待复核。

## 稀疏表与游走

采用[有号屏蔽](../pressure/kernel.md)的二点幂界、收敛列与连续场标度律。固定 $0<r<u<v<R$，$a=1/L$，$A$ 为 $Q_r$ 内全部自旋，$B$ 为 $Q_R$ 外全部自旋，$H$ 为 $Q_v\setminus\overline Q_u$ 内全部自旋，半径按物理单位。已有资料 $U$ 可任选下列一种。

* [确定稀疏真角表](../exit/endpoint.md) $S_{a,t}$，在壳内按格宽 $l^3\sim 2b(a)^2 L^3/t$ 每格一枚中心真角。
* 壳上[原始高斯报告](../pressure/response.md) $Y_t$。

在 $H$ 正中取一道分隔格层 $J$，如格半径 $\lfloor(u+v)L/2\rfloor$ 的立方壳。离 $H$ 两沿至少 $cL$ 个格步。已知真角的点视为已读。按以下规则，给定 $U$ 后继续读若干点的**真角**。

1. 在 $J$ 中任取一个尚未读的点作为起点。若已无此点则结束。
2. 读当前点 $i$。以 $1/2$ 概率在六个邻居中均匀选一枚；若选中 $H$ 内一个尚未读的点，走到那里，重复本步。
3. 未作选择或候选不合要求时回到第一步。即使刚读完 $J$ 的最后一点，也先执行第二步的随机选择。

各次随机选择使用独立新随机数，起点可依赖过去读数。将每次走到的点，包括起点，依次记为 $i_k$，总步数记为 $K$。$\mathcal F_k$ 是读 $i_k$ 前的所有资料，含 $U$ 和当前位置。置
$$
       v_k=\left|\mathbb E[s_{i_k}\mid A,\mathcal F_k]
                       -\mathbb E[s_{i_k}\mid\mathcal F_k]\right|^2,
                 \qquad V=\sum_{k=1}^K v_k.
$$
则 (S) 等价于对每组半径有
$$
             \boxed{\qquad
             \lim_{t\to\infty}\limsup_{a\downarrow0}
                                 \mathbb E[1\wedge V]=0 .
                    \qquad}                                          \tag{1}
$$
平均读数次数至多 $2|J|=O(L^2)$。可以将每次游走长度硬截在 $\lceil 5\log_2 L\rceil$，还可把总读数次数硬截在 $4|J|$，均不影响 (1)。第一种停止规则的超长概率至多 $|J|2^{-\lceil 5\log_2 L\rceil}$，第二种由 $|J|$ 个成功概率 $1/2$ 的独立几何变量之和的指数尾即得。截早时在同一份样本上比较两个已截断至一的检验即可。

## 关键的邻点估计

记 $\mathcal G_k=\sigma(A,\mathcal F_k)$。当前点 $i=i_k$ 的两种预测角密度为
$$
     p_A(\theta)=p(\theta_i=\theta\mid A,\mathcal F_k),
     \qquad p_0(\theta)=p(\theta_i=\theta\mid\mathcal F_k),
     \qquad e_k=D(p_A\Vert p_0),
$$
均相对于归一 Haar 概率。置 $b_k=1$ 当 $i$ 有邻居在 $H$ 外，否则为零。结束以后所有能量和 $b_k$ 均补零。存在仅依赖于 $\beta$ 的常数使
$$
       \boxed{\qquad
          \tfrac12 v_k\le e_k\le C\,\mathbb E[v_{k+1}\mid\mathcal G_k]
                                           + C b_k .
                \qquad}                                              \tag{2}
$$
左式由 Pinsker 和单位长度。右式是一步向前的估计，不能把 $v_{k+1}$ 直接换成 $v_k$，因为两份不同的圆密度可有相同的第一谐波。

为证右式，令 $h$ 为给定的单点场，稀疏真角方案中取零。其余自旋固定后本点的作用为
$$
         s(\theta)\cdot\left(h+\beta\sum_{j\sim i}s_j\right).
$$
两种预测密度相对仅有 $h$ 的 von Mises 律均在 $[e^{-12\beta},e^{12\beta}]$ 中。这是先考虑给定其余全部自旋的条件密度，再取混合。特别地 $g=\log(p_A/p_0)$ 一致有界，$e_k\le C$。还可得
$$
                      e_k\le C\operatorname{Var}_{p_A}(g)
                             \le C'\int |g'(\theta)|^2p_A(\theta)\,d\theta .
                                                                       \tag{3}
$$
第一步用 $\mathbb E_{p_A}e^{-g}=1$，故 $e_k=\log\mathbb E_{p_A}e^{-(g-\mathbb E_{p_A}g)}$，在有界区间作二阶展开。第二步为单角 Poincaré 界。将 $h$ 转至零角，von Mises 密度沿两条从零至对向的半弧各自不增。对 $g(\theta)-g(0)$ 用 Cauchy，再交换积分，方差由 $\pi^2$ 倍的导数平方均值控制。转到 $p_A$ 时只损失有界密度比。

固定当前真角为 $\theta$，写
$$
         \delta_j(\theta)
         =\mathbb E[s_j\mid A,\mathcal F_k,\theta_i=\theta]
           -\mathbb E[s_j\mid\mathcal F_k,\theta_i=\theta].
$$
移除当前点再按原边权加回，对局部指数微分，单点场项相消，得到
$$
             g'(\theta)=\beta s'(\theta)\cdot
                                       \sum_{j\sim i}\delta_j(\theta).
                                                                       \tag{4}
$$
也可先固定 $\theta_i=0$，将其余自旋的条件律按 $\exp\{\beta(s(\theta)-s(0))\cdot\sum_{j\sim i}s_j\}$ 重加权，故不涉及无限体积配分函数的微分。已经读过真角的邻居贡献为零。若 $b_k=0$，每个尚未知的邻点在读取当前角后都有至少 $1/12$ 的概率成为下一点。因此
$$
   \int p_A(\theta)\sum_{j\sim i}|\delta_j(\theta)|^2\,d\theta
                        \le 12\,\mathbb E[v_{k+1}\mid\mathcal G_k].
$$
由 (3)、(4) 及邻居至多六个得到右式。$b_k=1$ 时只用一致有界性。

## 截断后的比较

先以 $P$ 记 $A,U$ 与整个揭露过程的真律。另取 $Q$，保持 $U$ 及整个过程的边缘不变，只用 $U$ 重抽 $A$。写
$$
      d=\|P-Q\|_{\rm TV}
        =\mathbb E\|\mathcal L(A\mid U,\text{全部揭露})
                              -\mathcal L(A\mid U)\|_{\rm TV}.
$$
每步的似然比增量为 $p_A(\theta_i)/p_0(\theta_i)$，在固定紧正区间，随机选择点本身的增量为一。故[有界跳跃的两次停时](letter.md#跳跃的截断)直接给
$$
       c\,\mathbb E_P[1\wedge\textstyle\sum e_k]\le d
               \le C\sqrt{\mathbb E_P[1\wedge\textstyle\sum e_k]} .
$$
由 (2) 一方面 $1\wedge V\le2(1\wedge\sum e_k)$，另一方面令 $S_k=\sum_{j\le k}v_j$，则
$$
 \begin{aligned}
    \mathbb E_P[1\wedge\textstyle\sum e_k]
    &\le P(\exists k:b_k=1)+P(V\ge1)
          +C\sum_k\mathbb E_P[\mathbf1_{S_k<1}v_{k+1}]\\
    &\le C L^2 2^{-cL}+C'\mathbb E_P[1\wedge V].
 \end{aligned}
$$
第一行在未触边且 $V<1$ 时先用 (2) 的条件期望上界，再由 $\{S_k<1\}\in\mathcal G_k$ 取期望。第二行用到走至边沿需要同一轮连续至少 $cL$ 次选择，且超过能量一的那一步贡献至多四。

最后，揭露的原格真角包含整个 $J$，给定全部资料后两端条件独立。自适应顺序只依赖已知资料和独立随机数，对已读角值的条件律不添外部约束。因而
$$
  \mathbb E\|\mathcal L(A,B\mid U)
       -\mathcal L(A\mid U)\otimes\mathcal L(B\mid U)\|_{\rm TV}
      \le d\le
       \mathbb E\|\mathcal L(A\mid H)-\mathcal L(A\mid U)\|_{\rm TV}.
$$
对高斯起点用[单端等价](../pressure/sparse.md)，对确定真角起点用[整表移植与单端估计](../exit/collision.md#对确定稀疏真角的检验)，含指数端点 $\Delta=3/4$。这给出 (1)。尚须排除沿这些短游走揭露时积累的第一谐波响应。
