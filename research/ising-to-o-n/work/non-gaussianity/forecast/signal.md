# 有号报告的一步 Hermite 恒等式

**研究推导，待复核。** 这是一个有限维等式及其定量推论。输入可以是复测度，预测协方差可以不定。一步的参考报告须有真正的正定高斯律。下面将输入和输出分别按各自参考回归的均值与协方差作 Wick 排序。这样，给定次数的张量误差只从同次和更高次输入取得，传递时不付协方差的 Hilbert–Schmidt 范数。

## 设定

$\pi$ 是复变量 $U\in\mathbb C^p$ 上的有限复测度，$\pi(1)=1$。只在固定维数时要求 $U$ 有界，允许维数、界及总变差随列任意增长。还可附带任一有界读数 $F$，同样只须在固定维数有界。给定实列 $m$ 和实对称阵 $C$，**不要求**它们为 $\pi$ 的实际一、二阶数据。记
$$
     E_{m,C}(w)=\exp\{w^\top(U-m)-w^\top Cw/2\},\qquad
     T_{F,k}=\left.\partial_w^{\otimes k}\pi[F E_{m,C}(w)]\right|_{w=0}.
$$
指数中全取双线性。若使用复张量，范数仍取 Hermitian 范数。

给定实矩阵 $B$、步长 $s>0$，令
$$
  \begin{gathered}
    \Gamma=I+s B C B^\top,\qquad
    D=\sqrt{s}\,\Gamma^{-1/2}B,\qquad
    S=C D^\top,\qquad H=I-CD^\top D .
  \end{gathered}
$$
假设 $\Gamma\succ I/2$。记 $\gamma$ 为标准高斯律，$\gamma_*$ 为均值 $\sqrt{s}\,Bm$、协方差 $\Gamma$ 的高斯律。取 $z\sim\gamma$，$y=\sqrt{s}\,Bm+\Gamma^{1/2}z$。定义
$$
  \begin{aligned}
      W_y(U)&=\exp\{\sqrt{s}\, y^\top B U-s(BU)^\top B U/2\},\\
      L(z;w,F)&=\frac{\pi[F W_y(U)\, E_{m',C'}(w)]}
                             {(d\gamma_*/d\gamma)(y)},\\
      m'&=m+S z,\qquad C'=C-SS^\top,\qquad
      L_{F,k}(z)=\left.\partial_w^{\otimes k} L(z;w,F)\right|_{w=0}.
  \end{aligned}
$$
特别 $L_{1,0}$ 是本步有号配分除以高斯参考密度。对实际报告点不作正性假设。

## 恒等式

以 $\mathsf H_l(z)$ 表标准高斯的 $l$ 阶 Hermite 张量，即 $e^{u^\top z-u^\top u/2}$ 在 $u=0$ 的 $l$ 阶导数。则
$$
  \boxed{\qquad
       \mathbb E_\gamma[L_{F,k}(z)\otimes\mathsf H_l(z)]
                    =(H^{\otimes k}\otimes D^{\otimes l})T_{F,k+l}.
        \qquad}                                                     \tag{1}
$$
证法是先算两个生成式。在下文积分中，把 $d\gamma(z)$ 换成 $d\gamma_*(y)$，便可消掉密度分母。对固定 $U$ 积分，
$$
      \int W_y(U)e^{u^\top z-u^\top u/2}\,d\gamma(y)
                                = E_{m,C}(D^\top u),
         \qquad z=\Gamma^{-1/2}(y-\sqrt{s}\,Bm).
$$
这是实高斯指数公式的复延拓。又有
$$
    E_{m',C'}(w)
       = E_{m,C}(w)\,
          \exp\{-w^\top S z+w^\top SS^\top w/2\}.
$$
令 $r=u-S^\top w$。两式相乘时，首先用第一式于 $r$，还多出
$\exp\{-w^\top S r\}$。它恰好消去 $E_{m,C}(w)$ 和
$E_{m,C}(D^\top r)$ 合并时的交叉项。于是
$$
     \mathbb E_\gamma \big[L(z;w,F)e^{u^\top z-u^\top u/2}\big]
          =\pi[F E_{m,C}(H^\top w+D^\top u)] .
$$
固定维数时各步积分在复参数紧集上绝对可积，求导即得 (1)。

由 $\Gamma\succ I/2$，$L_{F,k}\in L^2(\gamma)$。事实上以 $y$ 写其平方积分，除去线性指数和多项式，二次指数为
$-y^\top(I-\Gamma^{-1}/2)y$。这只验证逐格距的 Parseval 合法性，不用此估计作一致控制。

## 参考多项式及一步取限

给定另一份参考张量 $T^\sharp_{F,j}$，在 $j>m_F$ 时为零。令 $L^\sharp_{F,k}$ 是用这些张量放入 (1) 右端所得的有限 Hermite 多项式。若 $T^\sharp$ 来自高斯磁场与有限枚外点读数，$L^\sharp_{F,k}$ 就是参考回归后新的张量，**不再有配分因子**。这里允许形式的实不定协方差。为明确含义，给外点和 $U$ 合成一个列，令报告矩阵在外点补零列。按上一节的公式同时更新全部均值和协方差。再对外点取多项式，在 $U$ 上仍按新的 $m',C'$ 作 Wick 排序。所得张量以 $z$ 为变量，与 (1) 的高斯参考式相同。

确实对正定的联合协方差，按通常高斯回归，密度恰被分母消去，(1) 的生成式计算只需高斯积分即可。对不定情形也可以只按形式 Wick 缩并验证。任一联合高斯线性指数更新后等于
$$
     \exp\!\left\{t^\top\big(m_{\rm all}+S_{\rm all}z\big)
             +t^\top(C_{\rm all}-S_{\rm all}S_{\rm all}^\top)t/2\right\},
      \qquad S_{\rm all}=C_{\rm all}D_{\rm all}^\top ,
$$
其中 $D_{\rm all}$ 为 $D$ 补零列。用 $t$ 在外点取系数，在 $U$ 上乘以消去新均值和新二次项的因子，再与标准 Hermite 生成式作 $z$ 积分，就得到 (1) 右端对应的生成式。额外的形式独立读数可以逐系数带过。只需报告协方差正定。

现考虑随维数变化的一列，假设每个固定 $j$ 满足
$$
       \|T_{F,j}-T^\sharp_{F,j}\|_{\rm HS}\longrightarrow0,\qquad
             \|T_{F,j}-T^\sharp_{F,j}\|_{\rm HS}^2
                                     \le M\,j! A^j
                         \quad(j\ge0) .                              \tag{2}
$$
$M,A$ 为固定常数。若 $\|H\|_{\rm op}$ 一致有界，$\sup A\|D\|_{\rm op}^2<1$，则每个固定 $k$ 都有
$$
       \boxed{\qquad
            \mathbb E_\gamma
                   \|L_{F,k}-L^\sharp_{F,k}\|_{\rm HS}^2\to0 .
                     \qquad}                                       \tag{3}
$$
这是因为左边按 Parseval 展开为
$$
       \sum_{l\ge0}\frac1{l!}
         \left\|(H^{\otimes k}\otimes D^{\otimes l})
                  (T_{F,k+l}-T^\sharp_{F,k+l})\right\|_{\rm HS}^2 ,
$$
上界由 $\sum_l (k+l)! (A\|D\|_{\rm op}^2)^l/l!$ 控制。对 $F=1$，高斯参考的 $L^\sharp_{1,0}=1$，$L^\sharp_{1,k}=0$ 于 $k>0$。故在 (3) 成立时，分母 $L_{1,0}$ 在标准高斯律下趋于一。它可能变号或取零的事件概率趋零。对任一固定 $k$，若 $\|L^\sharp_{F,k}\|_{\rm HS}$ 紧，则
$$
      \left\|L_{F,k}/L_{1,0}-L^\sharp_{F,k}\right\|_{\rm HS}
                       \longrightarrow0 \quad\text{依概率}.        \tag{4}
$$
零分母处任定。这里没有断言给定任何一个报告值都能如此相除。

## 允许有限枚插入

下面给出 (2) 中统一的指数常数 $A$。仍允许一列变维数的泛函。以[稳定矩的全阶界](weight.md#结论)中的 $U$ 为坐标，设它的实稳定条件成立，参考 $C$ 满足该处最后所述二点条件，逐元主项和 Hilbert–Schmidt 误差的常数固定。给有限表 $F_1,\ldots,F_d$，记 $F_I=\prod_{i\in I}F_i$，$F_\varnothing=1$。假设

1. 对 $0\le t_i\le1$，额外乘 $\prod_i(1+t_i F_i)$ 后只要配分非零，归一泛函仍满足相同坐标下的实稳定条件。
2. 对所有 $I$，$\|T_{F_I,j}\|_{\rm HS}\le M_0$ 于 $j=0,1,2$，并且
   $\|T_{1,1}\|_{\rm HS}+\|T_{1,2}\|_{\rm HS}\le1/8$。

则
$$
       \|T_{F_I,k}\|_{\rm HS}^2\le M_1\, k! A^k \qquad(k\ge0) ,       \tag{5}
$$
其中 $M_1$ 可依赖 $M_0,d$，而 $A$ 只依赖二点条件的固定常数、几何、坐标数和所用稳定坐标变换，**不依赖 $M_0,d$**。

选 $\tau\in(0,1]$ 充分小，使 $M_0((1+\tau)^d-1)\le1/8$。对每个子集 $J$，先以
$P_J=\prod_{i\in J}(1+\tau F_i)$ 作插入，$|\pi P_J-1|\le1/8$。记 $\pi_J$ 为新的归一泛函。则
$$
        a=\pi_J U-m,\qquad B_0=\operatorname{Cov}_{\pi_J}(U)-C
$$
各自的 Hilbert–Schmidt 范数至多一。确实一阶为 $T_{P_J,1}/\pi P_J$，二阶为 $T_{P_J,2}/\pi P_J-aa^\top$，由第二个假设及 $\tau$ 的选择即得。故以 $\pi_J$ 自己的均值、协方差计算，适用[全阶界 (1)](weight.md#结论)，常数只须把参考二点的误差上界增大一。

把生成式乘回 $e^{w^\top a+w^\top B_0w/2}$，所得 $k$ 阶张量范数至多
$$
        \sum_{j+l+2p=k}\frac{k!}{j!\, l!\, 2^p p!}\sqrt{j!}\,C^{j/2}
                                     \le\sqrt{k!}\,(C')^k .
$$
这里外积的对称化是收缩，末步由多项式系数 $k!/(j!\,l!\,(2p)!)\le3^k$ 及 $(2p)!\le4^p(p!)^2$ 得到。再乘 $\pi P_J$，按
$$
        \tau^{|I|} F_I=\sum_{J\subseteq I}(-1)^{|I|-|J|}P_J
$$
还原，得到 (5)。若参考张量在固定次数以后为零，其余有限项一致有界，把它减掉也只改变 (2) 的前因子 $M$。这说明一步的长度不依赖控制插入表时用的截断常数。
