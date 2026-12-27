# 两份有向流之并可以预删任意多点

**研究推导，待复核。** 三维最近邻 XY，$0<\beta\le\beta_c$。接[双流的一点例外](../interface/dual.md#一点例外的有限分量)。在原始自由参考图上取两份独立有向 Taylor 流，按某向有箭头就将对应格边双向打开，记为 $\mathbb P_{\pi,\pi}$。从这张开图上**事先指定**删去有限点集 $T$ 及所碰的边，非空有限 $S\subset T^c$ 可达的点集记为 $U_T(S)$。对任意 Gibbs 态 $\eta$，有
$$
  \boxed{\quad
        \sum_{\substack{R\supseteq S,\ R\cap T=\varnothing\\
                         |R|<\infty}}
           \mathbb P_{\pi,\pi}\{U_T(S)=R\}\ L_\eta(R)
                            \le \exp(24\beta |T|).
        \quad}                                                     \tag{1}
$$
$L_\eta$ 仍删去接触 $R$ 的**所有**边，包含 $R$ 至 $T$ 的边。费用不读 $R$ 的大小、过界次数、$T$ 的位置。单点有原文的常数一，本页对多点给统一指数代价。证明改了配对中的第一张背景，避免在两个外角都未钉时误把过界多项式当作模平方。

## 先把第一份钉在零角

记 $\pi^T$ 为 $\pi$ 在 $T$ 的角全部钉零后的条件律。取连续版本。存在无向重数 $n=(n_e)$ 的概率律 $\mathbb P_{\pi^T,\eta}$，对有限组变化的非负乘数 $t_e$ 满足
$$
        E_{\pi^T,\eta}\prod_e t_e^{n_e}= Z_{\pi^T}(t)Z_\eta(t),
 \qquad
        Z_\lambda(t)=\lambda\exp\sum_e\beta(t_e-1) C_e .
                                                               \tag{2}
$$
沿用[双角展开 (4)](../interface/dual.md#去掉插入)，先在大有限盒给第一份全正边界，第二份给定任意外角，另仅在第一份的 $T$ 上加非负 $X$ 场。用两份角 $\alpha-\gamma,\alpha+\gamma$ 后，先按无向 $n$ 展开，各边给系数乘 $\cos^{n_e}(\nabla_e\alpha)\cos^{n_e}(\nabla_e\gamma)$，两角外界相同。新场因子
$$
            e^{h\cos(\alpha_i-\gamma_i)}
                 =\sum_{k\in\mathbb Z} I_{|k|}(h)
                                 e^{ik\alpha_i}e^{-ik\gamma_i}
$$
是正核。因此每份重数表的积分为非负权的模平方之和。对第二份的实际外角平均，让第一份先取全格极限，再让 $h\to\infty$ 即得 (2)。也可对任一固定重数柱直接按右边生成函数取系数。对紧集上的复 $t$，有限多边的指数因子有统一上界。第一份全正边界在零磁化时收敛到 $\pi$，固定 $T$ 的硬钉极限由给定周围自旋后的连续正密度及有界性得到。

## 只留与删点接触的开口

固定 $R,n$，只给全部触 $R$ 边的重数，跨到 $T$ 以外的割边一律零。置
$$
           D_\lambda(R)=\lambda\exp\left(-\beta
                                    \sum_{e\cap R\ne\varnothing}C_e\right).
$$
按此因子重权后删去孤立的 $R$，余下的外图律记为 $\lambda'$。在 (2) 对触边取系数即得该张重数表的概率。先提出 $D_{\pi^T}(R)D_\eta(R)\prod_{e\cap R\ne\varnothing}(2\beta)^{n_e}/n_e!$，余项写作
$$
     \eta'\big[g_n(\tau_T/2)^2\big],\qquad
      g_n(u)=\int\prod_{e\cap R\ne\varnothing}
                  \cos^{n_e}(\nabla_e\alpha)\,d\alpha_R,\qquad
                                 \alpha_T=u.                       \tag{3}
$$
这里 $d\alpha_R$ 是归一化 Haar 乘积。两份内角独立均匀，改用同态后仍可用两份独立均匀角 $\alpha,\gamma$ 产生；第一份外角为零、第二份为 $\tau_T$，所以两角在 $T$ 上均取 $\tau_T/2$。$g_n(u+\pi{\bf1}_j)$ 与 $g_n(u)$ 只差由该点所接边次数决定的固定符号，故平方良定义。事实上 $\eta'$ 对 $T$ 角的边缘密度至少 $e^{-12\beta |T|}$ 倍 Haar，故 (3) 至少为此因子乘 $\int g_n(\tau/2)^2\,d\tau_T$。为比较原始 $\mathbb P_{\pi,\pi}$ 的相应系数，另写
$$
                     g_n(u)=\sum_k c_k e^{ik\cdot u}.
$$
全部 $c_k\ge0$，$c_k=c_{-k}$，且各 $k_j$ 奇偶固定。原两份外角独立按 $\pi'$ 时，(3) 的替代项是
$$
      \sum_{k,l} c_k c_l
          \,\pi'\!\left(e^{i(k-l)\cdot s_T/2}\right)
          \,\pi'\!\left(e^{i(k+l)\cdot s_T/2}\right) .
                                                               \tag{4}
$$
此处 $s_T$ 表角。由于 $\pi'$ 是删点自由图，各矩非负且至多为一。令第一份矩换成一即得 $\pi'[g_n(s_T/2)^2]$，比 (4) 不小。因此要与 (4) 比较，需正确计算从 $\pi'$ 到 $\eta'$ 并计第一份钉角的总代价。

## 两次钉角费用合并

令 $p_T,p'_T$ 分别为 $\pi,\pi'$ 在 $T$ 上对 Haar 的密度。第一份钉角代价恰为
$$
               \frac{D_{\pi^T}(R)}{D_\pi(R)}
                         =\frac{p'_T(0)}{p_T(0)} .
$$
而 (4) 以 $\pi'[g_n(s_T/2)^2]$ 上盖后至多为 $p'_T(0)\int g_n(s_T/2)^2\,ds_T$，因删点自由图在全正角密度最大。这最后一件也可直接展开自由图的非负 Fourier 系数，再按有限边缘传极限。因此 $p'_T(0)$ 在两处抵消。只剩下本来 $\eta'$ 的 Haar 下界以及 $p_T(0)\le e^{12\beta |T|}$。连同第二份的 $D_\eta(R)/D_\pi(R)$ 恰为 $L_\eta(R)$，得到
$$
      \mathbb P_{\pi^T,\eta}(n_{\mathrm{touch}\,R})
          \ge e^{-24\beta |T|} L_\eta(R)
                    \mathbb P_{\pi,\pi}(n_{\mathrm{touch}\,R}) .
$$
在 $U_T(S)=R$ 的重数记录上所需的过界零条件满足，固定 $T$ 后各 $R$ 在两份记录空间中都互斥。相加即证 (1)。

## 看完开图才选割

若在 $\beta_\chi$ 有 $\eta\ne\pi$，由[内孔增长 (2)](hole.md#单次预测)，任意固定 $A>1$ 有 $a,c>0$，使得
$$
 \boxed{\quad
   \mathbb P_{\pi,\pi}\{\exists T\subset Q_{r^A}\setminus Q_r,\
      |T|\le a(\log r)^{3/2},\ |U_T(Q_r)|<\infty\}
                       \le \exp[-c(\log r)^{5/2}].
       \quad}                                                     \tag{5}
$$
因为 $L_\eta(R)\ge L_\eta(Q_r)$，每个 $T$ 先用 (1)，再对至多
$\exp[(3A\log r+C)a(\log r)^{3/2}+O(\log\log r)]$ 种选择取并。特别沿二进尺度，几乎必然所有充分大的 $r$ 都不能这样截断。这里 $T$ 允许看完两份流后选择，均匀的有限候选数已计入。若可预先指定 $T$ 则不需要半径上界，允许删至 $o((\log r)^{5/2})$ 个点。仍需证明双流之并有足够细的割，才可据此排除非唯一。
