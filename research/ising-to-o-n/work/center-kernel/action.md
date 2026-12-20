# 真实层边缘的变分原理与跨两步代价

## 记号

取紧致层状态空间 $E$，参考概率 $\sigma$ 有全支撑。设连续实对称核 $T(x,y)$ 逐点严格正，算子半正定。取连续严格正的端向量 $b$，写 $\lambda=\|T\|$，$\Omega$ 为单位正首向量。仍用
$$
    Z_n=\langle b,T^n b\rangle,\qquad
    q_n=\log\frac{Z_n}{\lambda^n\langle b,\Omega\rangle^2}.
$$
重点是[自由柱](../ising-ii/center.md)的 $n=2L$，各层边长与 $L$ 同阶。所有比较都先固定该横截面。用 $p_r$ 记距离中心 $r$ 步的**单层**边缘，$0\le r\le L$，中心的两侧按反向对称相同。用 $\Gamma_{p,q}$ 表示下文配平后的两层联合律。

给定两个概率 $p,q$，定义
$$
 \begin{aligned}
 \Phi(p,q)&=\inf_{\Gamma\in\mathcal C(p,q)}
       \{D(\Gamma\Vert p\otimes q)-\Gamma(\log T)\},\\
 S(p,q)&=\Phi(p,q)-\tfrac12\Phi(p,p)-\tfrac12\Phi(q,q),\\
 V(p)&=D(p\Vert\sigma)+\Phi(p,p)+\log\lambda .
 \end{aligned}                                                       \tag{1}
$$
$\mathcal C$ 表示给定两边缘的全部耦合，$D$ 是相对熵。$S$ 是扣去两个单侧项的熵正则输运代价，乘进 $T$ 的任何两侧相同的单点权都在 $S$ 中消去。真实球面转移 $T=U C_B U$ 的 $S$ 因而可以只用 $C_B$ 计算。下文 $S,V$ 非负，且有限图的层边缘都有连续严格正的密度。

## 结论

设
$$
                  h_r=V(p_r)-V(p_0),\qquad s_r=S(p_{r-1},p_r)
                                  \quad(1\le r\le L).
$$
对每个 $1\le r<L$ 有
$$
 \boxed{\begin{aligned}
 (2r-1)h_r&\ge 2\sum_{j=1}^{r-1}h_j+2\sum_{j=1}^r s_j,\\
 h_r+s_r+s_{r+1}&\le S(p_{r-1},p_{r+1}),\\
 V(p_r)+V(p_0)+2\sum_{j=1}^{r-1}V(p_j)+2\sum_{j=1}^{r}s_j
        &\le q_{2L-2r}-q_{2L}.
 \end{aligned}}                                                      \tag{2}
$$
特别 $h_r\ge2s_1$。三式只用真实边缘上拼接或切开路径的比较。

取 $R=\lfloor L/2\rfloor$。若从 $r=2$ 至 $R-1$ 可用某些 $C_r>1$ 使
$$
                  S(p_{r-1},p_{r+1})\le C_r(s_r+s_{r+1}),           \tag{3}
$$
令
$$
 \mathcal L_R=\sum_{r=2}^{R-1}
                 \log\left(1+\frac{1}{(r+1/2)(C_r-1)}\right).
$$
允许 $C_r=\infty$ 表示不作要求，该项取零。则对充分大 $L$ 有
$$
 \boxed{\qquad
               s_1\le C\,\frac{q_L}{L}\exp(-\mathcal L_R/2).
 \qquad}                                                            \tag{4}
$$
若 $D(x,y)$ 是任意有界插入，$T_D(x,y)=D(x,y)T(x,y)=T^{1/2} M T^{1/2}$，则
$$
 \boxed{\qquad
 |\Gamma_{p_0,p_1}(D)-\Gamma_{p_1,p_0}(D)|
     \le 2\sqrt{2s_1}\,(\|D\|_\infty+\|M\|).
 \qquad}                                                            \tag{5}
$$
这两个耦合恰为中心向右和左邻向中心的两层真实律。未要求对所有有界 $D$ 一致控制 $\|M\|$。

由此在实际自由柱中，已知 $q_L/L=O(\log^2 L)$ 时，以下任一项都足以推出所有中心聚点沿柱方向平移不变。

* 在真实三层边缘上有 $\mathcal L_R-4\log\log L\to+\infty$。
* (3) 可在 $2\le r<R$ 取统一常数，或只在某个满足 $\sum_r 1/r\ge c\log L$ 的指标子集上取统一常数。
* (3) 在全部这些 $r$ 上成立，且 $C_r-1\le c\log(2+r)$，其中 $0<c<1/4$。

后两条直接推出第一条，第一条由 (4)、(5) 和[一步测试的稠密性](../ising-ii/prism/layer.md#一步插入)、[只比较中央两层](../ising-ii/prism/bridge.md#中心缺额)即得。这里只提出实际边缘的比较条件，未证明一般球面模型满足 (3)。

## 一　配平和单层代价

对每个 $p$ 取正连续函数 $a_p$ 满足
$$
          a_p(x)\int T(x,y)a_p(y)\,dp(y)=1.
$$
存在性可按[固定边缘的配平](../periodic-threshold/balance.md#一配平)，其收缩证明只需核有正的最小值和有限最大值。记 $\alpha_p=a_p p$。自耦合
$$
          d\Gamma_{p,p}(x,y)=T(x,y)\,d\alpha_p(x)d\alpha_p(y)
$$
两边缘都是 $p$。按相对熵分解它实现 (1) 的极小值，$\Phi(p,p)=2p(\log a_p)$。交叉耦合的极小值也达到且唯一，由概率空间弱紧、熵下半连续和严格凸性得到。转置保持最优，故 $\Gamma_{q,p}=\Gamma_{p,q}^{\mathsf T}$。

置 $d\Lambda_{p,q}=T(x,y)d\alpha_p(x)d\alpha_q(y)$，质量为 $z$。正核 Cauchy 及两侧自耦合总质量为一给 $0<z\le1$，并有
$$
         S(p,q)=D(\Gamma_{p,q}\Vert\Lambda_{p,q}/z)-\log z\ge0 .       \tag{6}
$$
再看转移概率 $P_*(x,dy)=T(x,y)\Omega(y)d\sigma(y)/(\lambda\Omega(x))$。展开对数，因两侧边缘相同，
$$
              V(p)=D(\Gamma_{p,p}\Vert p(dx)P_*(x,dy))\ge0.
$$
当 $p$ 没有有限熵时按扩展值理解，以下路径比较只涉及有限熵边缘。

## 二　固定边缘后的精确极小

给定一串边缘 $m_0,\ldots,m_n$，在全部具有这些边缘的路径律中，最小的归一自由能为
$$
 \begin{aligned}
  \mathcal A(m_0,\ldots,m_n)
    &=\tfrac12 D(m_0\Vert\sigma)+\tfrac12 D(m_n\Vert\sigma)
                   -(m_0+m_n)(\log b)\\
    &\quad+\sum_{i=0}^{n-1}
       \left[\tfrac12V(m_i)+S(m_i,m_{i+1})+\tfrac12V(m_{i+1})\right] .
 \end{aligned}                                                       \tag{7}
$$
这里被极小化的是路径律对 $\sigma^{\otimes(n+1)}$ 的熵，减去两个端权和全部转移核对数的期望，再加 $n\log\lambda$。事实上路径熵由链式法则至少为各边缘熵之和加相邻层互信息之和，任意一串相邻耦合均可用条件概率拼成达到等号的 Markov 路径。对每一步取 (1) 的极小即得 (7)。再允许边缘变化，最小值为 $-\log Z_n+n\log\lambda$，唯一极小律为真实柱。故真实相邻层的耦合正是前一节的 $\Gamma$。

现在用 $n=2L$ 的最优层边缘，令两端各距中心 $r$ 步的两个相同边缘 $p_r$ 之间的 $2r$ 步全部停在 $p_r$。这是改变边缘表后按 (7) 重新配平，并不要求实际相邻构形相等。新段代价 $2r V(p_r)$ 至少是原段代价。后者恰为 (2) 第三行的左边，移项给第一行。

另将这一段直接删去，两个相同边缘合并为一个，得长度 $2L-2r$ 的试验边缘表。新试验值至少是该长度的极小值，所以被删掉的段代价至多是两个长度极小值之差，即 (2) 第三行。最后，只在一侧删去一个 $p_r$，将相邻两步改成直接从 $p_{r-1}$ 接 $p_{r+1}$，同时在中心重复一个 $p_0$。长度未变，重复的代价为 $V(p_0)$，删除节约的代价是 $V(p_r)+s_r+s_{r+1}-S(p_{r-1},p_{r+1})$。由最优性得到 (2) 第二行，$r=1$ 亦然。

## 三　跨两步比较的累积

令
$$
                A_r=\frac{2\sum_{j<r} h_j+2\sum_{j\le r}s_j}{2r-1}
$$
两和都从一开始。由 (2)，$A_1=2s_1$，$h_r\ge A_r$ 且
$$
                    A_{r+1}\ge A_r+\frac{2s_{r+1}}{2r+1}.
$$
由 (2)、(3) 又有 $s_r+s_{r+1}\ge h_r/(C_r-1)$。所以
$$
       A_{r+1}\ge A_{r-1}
                \left(1+\frac1{(r+1/2)(C_r-1)}\right)
                         \qquad(2\le r<R).
$$
若 $s_1=0$ 无须估计。否则对数求和得 $2\log(A_R/A_1)\ge\mathcal L_R$。另一方面，由 $V(p_0)\ge0$、(2) 第三行和 $q$ 不增，
$$
                    (2R-1)A_R\le q_{2L-2R}\le q_L .
$$
即得 (4)。

特别是若真实中心交换差在某个固定局部测试上有正下界，沿该列必有 $s_1\ge c>0$。以 $C_r=S(p_{r-1},p_{r+1})/(s_r+s_{r+1})$ 取最小比值，分母为零时用无穷。由 (2) 比值总是严格大于一。因此
$$
               \mathcal L_R\le4\log\log L+O(1).
$$
例如对 $0<\theta<1$，满足 $C_r\le1+\log^\theta L$ 的指标，其 $1/r$ 之和至多为 $C\log^\theta L\log\log L=o(\log L)$。要求跨两步代价远大于两段代价之和的现象必须贯穿许多尺度。

## 四　读出中心插入

只需对有密度的真实边缘 $p,q$ 证明 (5)。用 $\sigma$ 内积，记
$$
                   v_p=T^{1/2}(d\alpha_p/d\sigma).
$$
因密度连续，这些向量均有定义，$\|v_p\|=\|v_q\|=1$，$\langle v_p,v_q\rangle=z$。由 (6)，
$$
       \|v_p-v_q\|^2\le2S(p,q),\qquad
       \|\Gamma_{p,q}-\Lambda_{p,q}\|_1\le\sqrt{2S(p,q)} .
$$
第二步可将 $\Lambda_{p,q}$ 在一个新点补足质量，$\Gamma$ 在此点取零，所得概率的相对熵正是 (6) 左端，再用 Pinsker。由于 $\Lambda_{p,q}(D)=\langle v_p,Mv_q\rangle$，与转置的差至多 $2\|M\|\|v_p-v_q\|$。对两侧分别加回 $\Gamma$ 即得 (5)。这一步同时使用了插入的逐点界和相对算子范数界。
