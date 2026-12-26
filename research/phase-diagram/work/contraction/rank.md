# 秩一层间作用的标量谱与二阶球谐

研究推导，待复核。取任意非空有限截面 $B$，固定有限整数 $N\ge2$。单层按零场铁磁 $O(N)$ 律 $\mu$ 取样，层内允许任意非负键。取非负实表 $a$，至少一处非零，令
$$
       S(s)=\sum_{i\in B}a_i s_i .
$$
层间使用作用 $J S(s)\cdot S(t)$，其中 $J>0$。令 $T$ 为 $L^2(\mu)$ 上核 $e^{J S(s)\cdot S(t)}$ 的算子。层内权放到转移的两边各一半给出相同的谱，若单层配分未归一则公共倍率也相同。记 $\lambda_0$ 为首值，$\psi_0$ 为正首函数，$\lambda_2$ 为整体二阶球谐全部副本上的最大特征值。

## 结论

有
$$
        \boxed{\qquad
       \max\operatorname{spec}
                    \big(T|_{L^2(\mu)^{O(N)}\cap\psi_0^\perp}\big)
                       <\lambda_2 .\qquad}                           \tag{1}
$$
零空间的左侧取零。本页没有对分量数设上界。要求层间键强矩阵为 $J a_i a_j$，一般不同于[逐点相连的截面](../resample/transfer.md)。若只有一个 $a_i$ 为正，全部径向信息固定，左侧为零。以下可假设至少两个 $a_i$ 为正。

证明把两份层间展开的总次数先固定，再看其中有几次分给第一份。高斯情形的分配是普通 Pólya 罐。真实层的径向矩会另乘一个偏向平衡的因子。用二阶球谐正首向量构造标量外积空间中的严格上解。

## 单层矩与两个矩阵

写
$$
      \alpha=N/2,\qquad X=|S|^2,\qquad
      M_k=\mu X^k,\qquad d_k=M_k/(\alpha)_k .
$$
$\mu$ 下 $X>0$ 几乎处处且非常数，因为层内相对于球面乘积测度有严格正密度。$M_k$ 严格对数凸，$d_k$ 严格对数凹。具体地，由[球面 Lee–Yang 定理](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)，
$$
           \mu e^{h S_1}=\sum_{k\ge0}\frac{d_k}{k!}(h^2/4)^k
                            =\prod_j(1+\rho_j h^2/4),\qquad\rho_j>0 .
$$
左端为偶的指数型整函数，故对称配根的乘积没有额外指数因子，$\sum_j\rho_j<\infty$。又因每阶偶矩为正，根有无穷多个。Newton 不等式给 $k! e_k(\rho)$ 对数凹，严格性也可直接看
$e_k^2-\frac{k+1}{k}e_{k-1}e_{k+1}$。对每种单项式，设恰有 $l$ 个变量取二次，其系数是
$\binom{2k-2l}{k-l}-\frac{k+1}{k}\binom{2k-2l}{k-l-1}$，在 $l=0$ 时为零，$l\ge1$ 时严格正。因此
$$
      R_j=M_{j+1}/M_j\ \text{递增},\qquad
      R_j/(\alpha+j)\ \text{严格递减}.                              \tag{2}
$$

所有非零谱都在只读 $S$ 的子空间。令
$$
              \kappa=J^2/4,\qquad c_n=\frac{\kappa^n}{n!(\alpha)_n},
                      \qquad r_n=\frac n{\alpha+n}.
$$
在标量空间和一枚固定二阶角谐波上，对 $X,Y$ 的径向核分别为
$\sum_{n\ge0}c_n(XY)^n$ 及 $\sum_{n\ge1}r_n c_n(XY)^n$。第一式是单位球面的指数矩。第二式可取谐波 $\omega_1^2-1/N$，在首轴方向对球面指数矩求两次导数，再减去原式的 $1/N$ 倍，并除以 $1-1/N$。因而非零谱分别是以下两个矩阵的非零谱，
$$
    A_{uv}=\sqrt{c_uc_v}M_{u+v}\quad (u,v\ge0),\qquad
    B_{uv}=\sqrt{r_ur_v}\,A_{uv}\quad (u,v\ge1).
$$
这只是将径向核的幂级数分解交换两因子的顺序。两矩阵迹有限、非负定，且每个矩阵元严格正。标量外积 $\bigwedge^2 A$ 取指标 $u>w\ge0$，其核元为
$A_{uv} A_{wz}-A_{uz} A_{wv}$，$v>z$。由 (2) 它们也严格正。于是 (1) 等价于
$$
               \left\|\bigwedge\nolimits^2 A\right\|
                                 <\lambda_0\lambda_2 .
$$

## 固定两份次数之和

记 $b_j=\sqrt{c_j}(\alpha)_j$。在 $B\otimes A$ 中将非负向量写成
$$
           g_{u,w}= b_u b_w\sqrt{u(\alpha+u)}\,G_n(u),
                     \qquad n=u+w,\quad u\ge1,\quad w\ge0 .
$$
在 $\bigwedge^2 A$ 中将向量写成
$$
           f_{u,w}= b_u b_w(2u-n) H_n(u),\qquad u>w\ge0 ,
$$
并将 $H_n$ 延拓为 $H_n(n-u)=H_n(u)$，中点值随意。设输出的次数之和 $m=v+z$。定义
$$
 \begin{aligned}
     P_{v}(u)&=\binom{n}{u}
       \frac{(\alpha+v)_u(\alpha+m-v)_{n-u}}{(2\alpha+m)_n},\\
     D_v(u)&=d_{u+v}d_{n+m-u-v},\qquad
     L_{mn}=\kappa^n(2\alpha+m)_n/n! .
 \end{aligned}
$$
$P_v$ 是概率表，均值 $n(\alpha+v)/(2\alpha+m)$。将两个矩阵分别作用一次，直接代入得到
$$
 \begin{aligned}
   G'_m(v)
       &=\sum_{n\ge1}L_{mn}\sum_{u=1}^n
                P_v(u)D_v(u)\,\frac{u}{\alpha+v}\,G_n(u),\\
   H'_m(v)
       &=\sum_{n\ge1}L_{mn}\sum_{u=0}^n
                P_v(u)D_v(u)\,\frac{2u-n}{2v-m}\,H_n(u)
                           \qquad(v>m/2).                            \tag{3}
 \end{aligned}
$$
第二行用标量的反对称延拓。特别当 $u>n/2,\ v>m/2$ 时
$P_v(u)D_v(u)\ge P_v(n-u)D_v(n-u)$，因为二者同除去几何系数后比较的是 $M_{u+v}M_{w+z}$ 与 $M_{w+v}M_{u+z}$。该行按 $u,n-u$ 合并后各项非负。

## 二阶角消息的次序

对每个 $n$，考虑性质
$$
      G_n(u)\ge G_n(u')\quad
           \text{当 }1\le u<u'\le n,\quad u+u'\ge n .               \tag{4}
$$
若一份非负向量满足 (4)，则 (3) 的第一行保留此性质。下文逐个固定 $m,n$ 证明。

把 $u P_v(u)/(\alpha+v)$ 归一化，它的总质量 $n/(2\alpha+m)$ 不依赖 $v$。作平移
$$
       a=(m+1)/2,\quad b=(n-1)/2,\quad
       t=v-(m-1)/2,\quad s=u-(n+1)/2,\qquad L=a+b .
$$
归一后的表为
$$
     p_t(s)=\binom{2b}{b+s}
          \frac{(\alpha+a+t)_{b+s}(\alpha+a-t)_{b-s}}
                         {(2\alpha+2a)_{2b}},
                  \qquad -b\le s\le b .
$$
这里 $s$ 按一步递变，$t$ 先按同样的步长延拓到整个 $[-a,a]$。设
$$
        K_t(s)=p_t(s)d_{L+t+s}d_{L-t-s},\qquad
        G(s)=G_n(s+(n+1)/2).
$$
要证 $Q(t)=\sum_s K_t(s)G(s)$ 在非负 $t$ 上不增，并且 $Q(-t)\ge Q(t)$。这两条合起来蕴含 (4) 对输出成立，因为 $v+v'\ge m$ 即两枚 $t$ 的和至少为一。输入满足 $G(-s)\ge G(s)$ 在 $s\ge0$，且 $G$ 在右半段不增，均由 (4)。另一方面有
$$
      K_t(s)=\frac{\binom{2b}{b+s}}{(2\alpha+2a)_{2b}}\,
              \frac{M_{L+s+t}M_{L-s-t}}
                   {(\alpha)_{a+t}(\alpha)_{a-t}} .                  \tag{5}
$$
故 $K_t(s)\ge K_t(-s)$ 在 $s,t\ge0$，反射给出 $Q(-t)\ge Q(t)$。

为证单调，先用 $G(|s|)$ 代替 $G(s)$。

* 总质量 $\sum_s K_t(s)$ 在 $t\ge0$ 不增。确实 $p_t$ 可由 Pólya 罐产生，初始红蓝质量为 $\alpha+a+t,\alpha+a-t$，每步抽一枚并同色补一枚，取 $2b$ 步。末态两色质量之差的一半为 $t+s$。各时刻折叠后的绝对半差仍为 Markov 链，非负半差 $x$ 的两种下步取值是 $|x\pm1/2|$。在同一时刻从两个相邻值 $x,x+1$ 出发，前者的最大下步不超过后者的最小下步。因此 $|t+s|$ 随起始 $t\ge0$ 随机不减。因 $d$ 对数凹，所乘的两因子随 $|t+s|$ 不增，得到总质量结论。
* 将 $K_t$ 归一后，$|s|$ 在 $t\ge0$ 随机不减。取单层 $X$ 的独立副本 $Y$，令 $\xi=|\log(X/Y)|$。把正负两项折到一起，(5) 中的分子矩之和就是
  $$
       2\mathbb E\big[(XY)^L\cosh(s\xi)\cosh(t\xi)\big].
  $$
  $s=0$ 时只计一半。此核关于非负 $s,t$ 的各二阶顺序子式均非负。因为 $\cosh(s\xi)$ 的对数有非负混合偏导，核的二阶子式可写成同一测度下两个这样的子式相乘再积分。正的行列倍率不改符号，故折叠后有单调似然比序。

两条给出用 $G(|s|)$ 时的单调。余下只有 $s>0$ 的 $K_t(-s)(G(-s)-G(s))$，各项也不增。事实上
$$
      \frac{K_{t+1}(-s)}{K_t(-s)}
         =\frac{R_{L+t-s}}{R_{L-t+s-1}}
                           \frac{\alpha+a-t-1}{\alpha+a+t}.
$$
若第一处分子的指标较小，用 $R$ 不减即可。否则在第一处用 (2) 的第二条，所得比仍至多为一，因为分子指标相对于 $a+t$ 只加 $b-s$，分母指标相对于 $a-t-1$ 则加 $b+s$。这证毕 (4) 的保持性。

取 $B\otimes A$ 的正首向量。它可由只在 $(u,w)=(1,0)$ 非零的正向量反复作用并归一化得到，因为两个因子均为紧、非负定、核元严格正。初值满足 (4)，故首向量也有此性质。

## 外积的严格上解

用刚得到的首向量定义
$$
                    H_n(u)=G_n(\max(u,n-u)).
$$
相应的 $f$ 逐项正且属于 $\ell^2$，因为在 $u>w$ 处
$(u-w)/\sqrt{u(\alpha+u)}\le1$。对任意 $v>m/2$，在 (3) 的同一个 $n$ 上有
$$
    \sum_{u=0}^n P_v(u) D_v(u)\,\frac{2u-n}{2v-m} H_n(u)
      < \sum_{u=1}^n P_v(u) D_v(u)\,\frac{u}{\alpha+v} G_n(u).       \tag{6}
$$
右边先以 $H_n(u)$ 代替 $G_n(u)$，由 (4) 只会减小。于是 (6) 等价于在 $P_v$ 另乘 $D_v H_n$ 后的 $u$ 均值严格小于原均值。

写 $x=u-n/2,\ y=v-m/2>0$。在 $x$ 与 $-x$ 这一对中，$x>0$ 处的 $D_v$ 严格小于 $-x$ 处，因为 $|x+y|>|x-y|$ 及 $d$ 严格对数凹。将 $-x$ 处的因子也减至 $x$ 处的值，会严格抬高均值。确实原加权均值至少为 $n/2$，由 $H_n$ 对称和 (3) 后的成对比较即得。现在剩下的权 $D_v(n/2+|x|)H_n(n/2+|x|)$ 随 $|x|$ 不增。在原 $P_v$ 下，给定 $|x|$ 时 $x$ 的均值随 $|x|$ 不减，因为 $P_v(n/2+x)/P_v(n/2-x)$ 在 $x\ge0$ 从至少一开始递增。故剩下的权只能将均值降到不超过原均值。这证明 (6)。

对 $n$ 求和得到
$$
            (\bigwedge\nolimits^2 A)f
                       <\lambda_0\lambda_2 f
$$
逐分量成立。与 $\bigwedge^2 A$ 的正首向量取内积即得 (1)。

本证法实际只用聚合自旋 $S$ 的分布各向同性、半径有界、平方模严格正且非常数，以及 (2)。所以也允许每层先作其它内部积分，只要保留这些矩条件。任意给定的原层和 $J$ 还允许对称层间作用作充分小的算子范数扰动，只需保持整体旋转对称及正首值，严格差距由紧自伴谱的连续性保留。尚未将这一邻域扩至任意宽度的逐点连接。
