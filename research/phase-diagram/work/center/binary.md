# 切边的二值辅助自旋在任意外角下都有指数衰减

研究推导，待复核。取三维最近邻 XY，$0<\beta\le\beta_c$，$\pi$ 为全格自由态，$\eta$ 为任意 Gibbs 态。沿用[反号后的穿边配分比](flip.md)
$$
           P_\eta(A)=\eta(e^{-H_A}),\qquad
           H_A=\beta\sum_{i\in A,j\notin A:i\sim j} C_{ij}.
$$
任取有限 $\Lambda$。给 $A\subset\Lambda$ 概率正比于 $P_\eta(A)$，以 $\sigma_i=1-2\mathbf1_{\{i\in A\}}$ 记这套自旋，外部全为正号。其律记为 $\lambda_\eta^\Lambda$。以下估计控制这套辅助自旋，**没有**给出真实自旋的指数衰减。

## 磁化的两端

对任意 $i\in\Lambda$，取 $r=d_1(i,\Lambda^c)$。存在绝对 $c>0,C<\infty$ 使
$$
  \boxed{\qquad
         0\le\lambda_\eta^\Lambda(\sigma_i)
            \le\lambda_\pi^\Lambda(\sigma_i)\le Ce^{-cr}.
       \qquad}                                                       \tag{1}
$$
事实上 $\lambda_\eta^\Lambda$ 下任意符号乘积的期望都非负。由[反号酉表示](flip.md#整组酉算子)，有 $P_\eta(A)=\langle1,U_A1\rangle$，任一字符 $\chi$ 的加权和都是
$$
        \sum_{A\subset\Lambda}\chi(A)P_\eta(A)
         = 2^{-|\Lambda|}
             \left\|\sum_{A\subset\Lambda} \chi(A) U_A1\right\|^2\ge0 .
$$
另一方面，$\lambda_\eta^\Lambda$ 对 $\lambda_\pi^\Lambda$ 的密度正比于 $L_\eta(A)$，随 $A$ 不减。后者参考概率有 FKG 格条件，由[两侧自由配分](flip.md#求和及保留参考核)。因此有 (1) 前两步比较。

## 点态的收缩

引入联合律
$$
     d\mathbb Q_\eta^\Lambda(\theta,A)
                    \ \propto\ e^{-H_A(\theta)}\,d\eta(\theta)
$$
其中 $A$ 取计数。给定 $\theta$，二值自旋在内点的 Ising 键强为
$$
                 K_{ij}=\frac\beta2 C_{ij}
$$
允许正负，外部符号全正。给定 $\sigma$ 及 $\theta_{\Lambda^c}$ 后，内部是只保留同号端点相接的 XY 图，真实外角可任意指定。

给定全部 $\theta$，由[有符号 Ising 的自避路上界](../../../ising-to-o-n/work/ising-ii/prism/replica.md#自避路必要条件)，
$$
     |\mathbb Q_\eta^\Lambda(\sigma_i\mid\theta)|
        \le C\sum_{\gamma:i\to\Lambda^c}
                           \prod_{xy\in\gamma}\frac\beta2 |C_{xy}|,
$$
沿不重顶点、首次出界的路求和。现对一条 $l$ 步路，只在它的内部 $l-1$ 个点中选出较多的二分色。给定 $\sigma$ 及这些点以外的全部角，被选点在角律下独立，每处合场模 $H$ 不超过 $6\beta$。若前后两个邻点的角为 $b,d$，则
$$
   \mathbb E|\cos(\theta-b)\cos(\theta-d)|
                       \le \tfrac12(1+I_2(H)/I_0(H)) .
$$
这是 Cauchy 及二次余弦矩。每个所选点支付两条不重合的路边，其余边用一。于是
$$
      \mathbb E_{\mathbb Q_\eta^\Lambda}\prod_{xy\in\gamma}|C_{xy}|
                             \le a^{(l-1)/2},
   \qquad
       a=\sup_{0\le H\le6\beta}\tfrac12(1+I_2(H)/I_0(H)).
$$
仍有 $5\beta\sqrt a/2<1$，这里用[两星的温度上界](../erosion/twin.md)中 $\beta_c<0.470$。给出有理数核算，令 $v=(H/2)^2\le(141/100)^2$。由
$$
   I_0(H)=\sum_{k\ge0}\frac{v^k}{(k!)^2},\qquad
   I_2(H)=\sum_{k\ge1}\frac{v^k}{(k!)^2}\frac{k}{k+1},
$$
二者之比随 $v$ 不减，因逐项比不减。在最大 $v$ 处前七项直接相加，再用 $v<2$ 及后续项的相邻比不超过 $1/32$，有 $I_2/I_0<11/25$。因此 $a<18/25$，且 $(5\cdot0.470/2)^2(18/25)<1$。长度 $l$ 的路至多 $6\cdot5^{l-1}$ 条，逐项求和给出
$$
              \mathbb E_{\mathbb Q_\eta^\Lambda}
                      |\mathbb Q_\eta^\Lambda(\sigma_i\mid\theta)|
                                \le C e^{-cr} .
$$
这个证明本身不要求 $\eta$ 的外角有共同方向。上式还容许乘上只读全部真实角且模至多一的测试。在 $i$ 与外界之间只让 $\sigma$ 的**其余**内点取任意给定值时不能沿用这一步。

## 整张辅助表及余下的配分增量

因有随机序，可将 $\lambda_\eta^\Lambda,\lambda_\pi^\Lambda$ 耦合为第一份的集合包含第二份。在 $D\subset\Lambda$ 上总变差因而至多
$$
              C\sum_{i\in D} e^{-c d_1(i,\Lambda^c)} .
$$
还可在相同耦合中保留[删点比的增量](flip.md#求和及保留参考核)。取 $U=\Lambda$ 及 $w\equiv1$，令 $A$ 先按参考分布，$L=L_\eta$，则
$$
 \boxed{\qquad
   \frac{\mathbb E_{\lambda_\pi^\Lambda}[L(A\cup\{i\})-L(A)]}
        {\mathbb E_{\lambda_\pi^\Lambda} L(A)}
                            \le C_\beta e^{-cr}.
       \qquad}                                                       \tag{2}
$$
具体地，减去两份选中概率，得到 $\operatorname{Cov}_{\lambda_\pi^\Lambda}(L,\mathbf1_{\{i\in A\}})/\mathbb E L$。在 $i$ 以外的集合上取条件协方差，所余两条件均值的协方差非负，因格条件使两者不减。单点条件选中率 $b$ 在一处加入该点只改至多六条边，因而 $b,1-b$ 都有一致正下界。故条件协方差 $b(1-b)[L(A\cup\{i\})-L(A\setminus\{i\})]$ 的平均至少给分子乘固定常数，结合 (1) 得 (2)。

这里使用了形状不定的整个 $A$。若它稠密，加入 $i$ 的实际删点增量可比在原图上小很多，目前不能将 (2) 直接用于 $A=\varnothing$。

## 两种随机诱导图上的全正磁化

同一联合律还给出两张诱导图的几何估计。现在甚至允许在 $\Lambda$ 外任意固定二值自旋，并固定任意外角。在 $\Lambda$ 内以同号边保留完整 $\beta C_{ij}$、异号边删掉作用、两类单点先验均匀的联合 Gibbs 核取样。

指定任意单点的其它二值自旋，给出其余全部真实角但不读本点角。积分本点后，两个符号的权为 $I_0(H_+),I_0(H_-)$，其中 $H_\pm\le6\beta$ 是两组相应邻角合场的模。因此逐点条件下任一指定号的概率都至多
$$
             q=\frac{I_0(6\beta)}{1+I_0(6\beta)}<0.82 .
$$
最后一步仍用 $6\beta<2.82$，$I_0(2.82)<4.5$ 由上面的级数即得。这个上界可以只给定其它符号后使用，也允许部分给定。

在读完整张符号表后，取与 $i$ 同号的诱导图，在与该图相接的全部外角槽处使用正实轴方向，记此角图的中心磁化为 $m_i^+(\sigma)$。有
$$
 \boxed{\qquad
                       \mathbb E m_i^+(\sigma)\le C e^{-cr}.
       \qquad}                                                       \tag{3}
$$
确实在角图中将外端并为一处。从 $i$ 到外端的一荷有向 Taylor 流，必包含一条有向的顶点自避路。指定这条路，每步取去一枚箭头，余下无源，权至多支付每步 $\beta/2$。对所有路求和，再除以无源配分，得到路径上界。固定一条 $l$ 步出界路，内点须全同号，概率至多 $2q^l$。故仍按 $6\cdot5^{l-1}$ 求和即可，因为 $5\beta q/2<1$。若另在每点加有界的符号场，只要 $q$ 改用 $e^{2h}I_0(6\beta)/(1+e^{2h}I_0(6\beta))$ 以后仍有 $5\beta q/2<1$，(3) 对所有模不超过 $h$ 的场保持成立。

对任意一列这样的表取局部弱极限，(3) 也表明极限表的两种诱导图上的正边界磁化在每处均为零。事实上对局部子盒的全正测试可先在原联合模型中使用同一条件上界，再将固定子盒的读数传给极限。随后用角图的全正单调性扩大子盒。故给定整表后每一色的任意角 Gibbs 条件律都有该色的整体转动对称。这一步只用非零总荷的消失。

## 切开以后真实角的联合律

现在回到全正外号，给定 $A$ 以后，在 $\eta,\pi$ 中分别乘 $e^{-H_A}$ 再归一，记新角律为 $\eta_A,\pi_A$。取固定有限集 $B\subset\Lambda$，$b=d_1(B,\Lambda^c)$，写 $\mathbb Q_{\eta,B}^\Lambda$ 为联合律在 $B$ 上对真实角和符号的共同限制。则有
$$
 \boxed{\begin{aligned}
    \sup_{q\in\mathbb Z^B}\;\mathbb E_{\lambda_\eta^\Lambda}
           \big|\eta_A(e^{\mathrm i q\cdot\theta})
                 -\pi_A(e^{\mathrm i q\cdot\theta})\big|
                     &\le C_B e^{-c b},\\
    \|\mathbb Q_{\eta,B}^\Lambda-\mathbb Q_{\pi,B}^\Lambda\|_{\rm TV}
                     &\le C_B e^{-c_B b}.
 \end{aligned}}                                                     \tag{4}
$$
第一行可在固定 $q$ 的支撑上使用，常数不随荷大小增加。两行都只比较已经切开的图。

先对 $D\subset B$ 上的任意角测试 $F$，$|F|\le1$，有
$$
      \left|\mathbb Q_\eta^\Lambda(\mathbf1_{\{\sigma_D=+\}} F)
               -\mathbb Q_\eta^\Lambda(\mathbf1_{\{\sigma_D=-\}} F)\right|
                           \le C |D| e^{-c b}.                     \tag{5}
$$
给定所有角后，将外符号从全正换成全负，Ising 核恰为整体反号。按任意次序读取 $D$ 的各个号。两份前缀相同时，只删去相同的前缀，前缀的符号作为两份图的相同附加实场。在这一任意场下，外部改变对当前点的总变差仍至多为[有符号 Ising 估计](../../../ising-to-o-n/work/ising-ii/prism/replica.md#自避路必要条件)中从此点到外界的绝对双曲正切路和，删点使路数不增。按首次失配作并集，再按原来的联合律对角平均，得到 (5)。这里不需要在给出全部角后再平均真实的外角。$\pi$ 也有相同的结论。

取 $q$ 支在 $D$，$F=\cos(q\cdot\theta)$。写
$$
       G_V(q)=\langle \cos(q\cdot\theta)\rangle_V^{\rm free}
$$
为给定点集诱导图的自由读数，只在 $D\subset V$ 时使用，无穷图按自由极限。取
$$
      f_-(A)=\mathbf1_{\{D\subset A\}}G_A(q),
          \qquad
      f_+(A)=\mathbf1_{\{D\cap A=\varnothing\}}G_{A^c}(q).
$$
前者不减，后者不增，均由圆周 Ginibre。实际上在全负事件上，$F$ 的条件均值对于 $\eta$ 和 $\pi$ 都是 $G_A(q)$。在全正事件上该均值对 $\pi$ 是 $G_{A^c}(q)$，对 $\eta$ 至多为此值，且复角矩的模也至多为此值。后两句用[任意外角的逐矩比较](../../../ising-to-o-n/work/lee/phase/exterior.md#对-gibbs-态的推论)，因为只将有限多条穿边删去，原图正边界与自由极限既然相同，作相同有限重权以后仍相同。故
$$
 \begin{aligned}
       \lambda_\pi^\Lambda f_- &\le \lambda_\eta^\Lambda f_-
          \le \mathbb Q_\eta^\Lambda(\mathbf1_{\{\sigma_D=+\}} F)
                                                        +C|D|e^{-cb}\\
          &\le \lambda_\eta^\Lambda f_++C|D|e^{-cb}
          \le \lambda_\pi^\Lambda f_++C|D|e^{-cb}.
 \end{aligned}
$$
首尾本身至多相差 $2C|D|e^{-cb}$，由 (5) 用于 $\pi$。所以中间各差也至多为相同量级。特别是
$$
       \mathbb E_{\lambda_\eta^\Lambda}\mathbf1_{\{\sigma_D=+\}}
                    (G_{A^c}(q)-\eta_A F)\le C'|D|e^{-cb}.          \tag{6}
$$
给定全正事件时，$|a|\le d\le1$ 蕴含 $|a-d|^2\le2(d-\Re a)$，故可换成复角矩并用绝对差，至多将 $c$ 减半。

对 $B$ 的每种符号图案分别处理，$D$ 为其中的正点集。将任意荷拆成正点和负点上的两份，在给定 $A$ 的角图中两份的复角矩相乘，负点部分在两图相同且在 $[0,1]$ 内。正点部分用 (6)，图案事件只需放大成 $D$ 上全正。求和得 (4) 第一行。再把两份符号表有序耦合，在 $\pi_A$ 的读数中更换 $A$ 时，指示图案改变的概率至多 $C|B|e^{-cb}$。图案相同时，两个因子的变动分别受 $f_+$ 和 $f_-$ 的绝对差控制，各自按对应支撑使用上面的比较。由于各自单调，绝对差的平均等于平均之差，故所有图案下的角 Fourier 系数之差均至多为 $C_B e^{-c b}$。

最后对任意固定图案，未归一的角密度的第 $q$ 项系数另有 $C_{B,\beta}\exp(-\sum_{i\in B}|q_i|)$ 的上界。只须给出全部号及窗外真实角，窗内的剩余角按至多 $6|B|$ 条作用更新，逐个积分线向相应方向平移一个虚单位。用此界和刚得到的差界取几何平均，再按 $q$ 求和即得 (4) 第二行。

本方法允许把整个固定窗先强制为同一正号，再比较两份真实角律；这一事件的概率有只依赖窗大小的正下界。但在增大的空带内，仍需要按整张辅助表削弱原图，尚不能从这里去掉削弱。
