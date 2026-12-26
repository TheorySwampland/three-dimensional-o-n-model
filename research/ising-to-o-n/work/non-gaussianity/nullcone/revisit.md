# 从选定真点到该点的末次离开，全部时刻的方差都恢复

**研究推导，待复核。** [按根点时间读取的结果](return.md)只在回到原点时读磁窗。本页允许观察返回之间的任何时刻，游程长度不限。即使所考察的时长按格点尺度发散，所付代价仍只在选定的初始时刻计算。

## 有限图

采用[根闭迹](return.md#根闭迹的时间)的有限零场铁磁球面图，整数 $N\ge3$，平方半径至多一，每点入边强度和有界。单色单位 $\sqrt2 s^1$。给当前点 $i$、非负窗 $f$，
$$
   P_0=V_q(f,f)\le K,\qquad b=V_q(i,f)/\sqrt{q_i}>0.
$$
读归一 $i\to f$ 普通桥，$S$ 为末次在 $i$ 的停留结束时刻，若就在 $i$ 终止则为寿命。以 $q_t$ 表扣去整个真实前缀的表，$P_t=V_{q_t}(f,f)$。对 $0<\theta<1,\ 0<\eta\le1$ 有
$$
  \boxed{\qquad
      \Pr_{if}\!\left\{\sup_{0\le t\le S}|P_t-P_0|\ge\eta\right\}
                          \lesssim_{K,\theta} \frac{b^{\theta/2}}{\eta}.
        \qquad}                                                    \tag{1}
$$
常数也可依赖 $N$ 及入边和上界。对归一 $i\to i$ 根闭迹，可把右侧改成 $C_{K,\theta}b^\theta/\eta^2$，取整个闭迹。

## 在闭迹上停下

先在[根闭迹的归一律](return.md#从根闭迹到真返程的统一二阶界) $\mathbb Q$ 上取首次 $|P_t-P_0|=\eta$ 的时刻 $\tau$，只计读完前成功，质量为 $m$。因为二点连续，停下时 $P_\tau\le K+1$。令 $j=I_\tau$，记当前二点为 $V$，读
$$
              A=V(j,i),\qquad h_i=V(i,f),\qquad h_j=V(j,f).
$$
在成功测度上 $A>0$。写 $P_*$ 为整条根闭迹读完以后的同窗二点。当前图两条指定桥的公式给
$$
         P_\tau-\mathbb E_{\mathbb Q}[P_*\mid\mathcal H_\tau]
                             =\frac{H(i,j;f,f)}{A},
$$
其中 $H(i,j;f,f)=V(i,j)V(f,f)-R(i,j;f,f)$，$R$ 是共同扣量下指定两条桥的质量。由[空轴二次型 (1)–(2)](../schur/gram.md#何处确实半正定)，
$$
 \begin{split}
          H(i,j;f,f)&=2D_{if}(j,f)-D_{ff}(i,j),\\
       |D_{if}(j,f)|&\le \sqrt{D_{if}(j,j)D_{if}(f,f)}
                                    \le\sqrt{A h_j h_i P_\tau},\\
             |D_{ff}(i,j)|&\le\sqrt{D_{ff}(i,i)D_{ff}(j,j)}
                                     \le h_i h_j.
 \end{split}
$$
故置 $B=h_i h_j/A$，误差绝对值至多 $B+2\sqrt{(K+1)B}$。

这里不要求 $A$ 有下界。令 $d\nu$ 为停下时[真实的裸前缀](../traceaxis/active.md#普通链的绝对时间)，不含初始归一。把余段终点改为 $f$，有
$$
    \int_{\rm 成功}B\,d\mathbb Q
       =\frac{\int h_i h_j\,d\nu}{V_q(i,i)}
       \le \frac{\sqrt{V_q(i,i)(K+1)}\,V_q(i,f)}{V_q(i,i)}
       \lesssim_K b .                                               \tag{2}
$$
第一根 $h_i$ 用余量不超过原来的 $q_i$ 和二点 Cauchy，另一根 $h_j$ 连同同一停法积分。这里改掉的正是终点，所求超限事件在首次触及门槛时已能判定。

由[根闭迹的末态二阶界 (7)](return.md#任意弱响应时根闭迹上的磁方差)，
$\mathbb E_{\mathbb Q}(P_*-P_0)^2\lesssim_{K,\theta} b^\theta$。于是在 $b\le1$ 时
$$
       \eta m\lesssim_{K,\theta}
               b+\sqrt{m b}+\sqrt{m b^\theta}.
$$
即 $m\lesssim_{K,\theta}b^\theta/\eta^2$。若在读完时才触及门槛，直接用同一个末态二阶界即可。$b>1$ 时只用概率至多一。最后在 $i\to f$ 桥上，从开始到 $S$ 的整段律相对 $\mathbb Q$ 的密度就是[末离分解 (5)](return.md#回到活动桥)中的 $c(q(S))/c(q)$，其二阶矩按该文 (6) 一致有界。Cauchy 给出 (1)。

## 可见跳跃中的整段

在[三维的实际长度](duration.md#结论)条件下，取任意不预读终端的真实停时 $\sigma$，成功时尚未读完。改以 $S$ 表活动点 $I_\sigma$ 的末次离开，仍包括最后一次相同位置的停留。给定 $\sigma$ 前缀，可立即对当前图用 (1)。于是对每个 $\epsilon>0$，
$$
  \boxed{\quad
       \sup_{\sigma\le t\le S}|P_t-P_\sigma|
                                  =O_{\Pr}(R^{-5/396+\epsilon}).
        \quad}                                                       \tag{3}
$$
确实[长度界 (2)](duration.md#结论)给全程 $b\le c=O_{\Pr}(R^{-5/198})$，而各个 $P_\sigma$ 一致紧。先将这两个在 $\sigma$ 已知的量限在所需范围，再取 $\theta$ 充分靠近一。对任一固定 $0<\lambda<5/396$，还可同时观察 $O(R^\lambda)$ 个预定停法，以右侧幂加 $\lambda$ 为代价，在全程好事件上使用各停时的局部条件及并集界即可。

特别若在 $\sigma$ 有 $d_\sigma=(P_\sigma-P_0)_+\ge\delta>0$，则直到 $S$ 为止都保持 $d_t\ge\delta/2$，除去趋零概率的例外。故
$$
             S-\sigma=o_{\Pr}(m_R)
$$
于成功测度下成立，直接用[可见时间切口](../largefield/visible.md#结论)，先限制定标紧盒再放开。所有这些游程在极限中都只能在[同一枚可见跳](../largefield/jump.md#任意停法)的时刻发生。此处没有要求归一化响应的积分有界。

反之，若过了所选时刻以后方差曾有固定大小的变化，那么即使后来又回到原来的方差值，真实路径也几乎不会再经过所选的格点。结论只对照上述数目的停法成立，未在全路的每个格点同时取上确界。
