# 从一侧的预测代价到纯态尾熵

这是[两道测量](collar.md)中条件纯态熵的另一条估计。允许真实连续报告、任意跨级换元和带符号的屏蔽近似。用到的是经典概率，不需要控制对角配分积分 $Q$。

给定平面上已读记录 $M=m$，余下两组自旋记为 $L,R$，条件联合密度为 $p_m(l,r)$。目标是

$$
 \mathscr H=\mathbb E_m S\big(\operatorname{Tr}_L
       |\sqrt{p_m}\rangle\langle\sqrt{p_m}|\big).
$$

以下还可在 $m$ 中包含几何、有限体积选择等共同随机量。更一般地，只须各条件概率具有相对于相应两侧乘积参考的密度。总变差取事件概率差上确界。记

$$
 d=\min\{1,2\mathbb E_m\|p_m-p_{m,L}p_{m,R}\|_{\rm TV}\}.
$$

## 连续报告的阈值

给定 $m$ 后，从 $L$ 单侧产生报告 $V$，即 $R,L,V$ 按此顺序为条件 Markov 链。记

$$
 \begin{aligned}
 k_m(l,v)&=\frac{dP_{L V\mid m}}{d(P_{L\mid m}\otimes P_{V\mid m})}(l,v),\\
 e(V)&=\mathbb E\int
  \big(\sqrt{p(r\mid L,M)}-\sqrt{p(r\mid V,M)}\big)^2\,dr,\\
 q(V,t)&=\Pr\{\log k_M(L,V)>t\}.
 \end{aligned}
$$

假设似然存在，$q$ 在真实联合律下取概率。$e$ 可用 $I(L:R\mid V M)$ 或相应的两倍平均预测总变差代替。对任意一组报告 $V_j$，$j=0,1,\ldots$，有绝对常数 $C$ 使

$$
 \boxed{\quad
 \mathscr H\le C d\log(e/d)+
    C\sum_{j\ge0}2^j\min\{d,\ e(V_j)+q(V_j,2^j)\}.
 \quad} \tag{1}
$$

右侧的自然常数 $e$ 与误差函数 $e(\cdot)$ 按自变量区分。$d=0$ 时取零。各级报告无需共同取样。

## 秩尾的证明

固定 $m$，记 $f_l=\sqrt{p(\cdot\mid l,m)}$，看作右侧空间中的单位向量。约化态

$$
 \rho_m=\mathbb E_l |f_l\rangle\langle f_l|
$$

有降序特征值 $\lambda_i(m)$。按[首 Schmidt 态比较](collar.md)，$\mathbb E_m(1-\lambda_1)\le d$。

令 $g_v=\mathbb E[f_L\mid v,m]$。条件正交投影给

$$
 \rho_m=\mathbb E_v|g_v\rangle\langle g_v|
       +\mathbb E_{l,v}|f_l-g_v\rangle\langle f_l-g_v|.
$$

余项为正，平均迹至多 $e(V)$，因为可以用 $\sqrt{p(\cdot\mid v,m)}$ 代替最优预测。分解 $g_v$ 时只保留 $k_m(l,v)\le e^t$ 的部分，记为 $g_v^0$。删去部分的范数至多为删去的条件概率，故其平方在 $m,v$ 上的平均至多是 $q(V,t)$。

以 $g_v^0$ 为列的积分算子是以 $f_l$ 为列的算子乘以截断核，使用的是条件边缘概率。第一个算子 Hilbert–Schmidt 范数为一，第二个的平方范数至多为 $e^t$，因为 $\int k_m(l,v)dP_{L\mid m}=1$。因此乘积的迹范数至多为 $e^{t/2}$。取其最大的 $N$ 个左奇异向量张成的空间，剩余奇异值平方和至多 $e^t/N$。在该空间的正交补上估计 $\rho_m$ 的迹，对 $g_v-g_v^0$ 和 $g_v^0$ 用平方和界，按秩 $N$ 最优性得到

$$
 \mathbb E_m\sum_{i>N}\lambda_i(m)
      \le e(V)+2 q(V,t)+2e^t/N . \tag{2}
$$

分出首特征值，在 $i\ge2$ 上用正比于 $i^{-2}$ 的概率作相对熵参考。令 $d'=\mathbb E_m(1-\lambda_1)$，二元熵的凹性给

$$
 \mathscr H\le d'\log(e/d')+
        2\int_0^\infty\mathbb E_m\sum_{i>e^u}\lambda_i(m)\,du .
$$

这是用 $\sum_{i\ge2}i^{-2}<1$，以及 $\log i$ 的层集积分。令 $u=2t$，$N=\lfloor e^{2t}\rfloor$。对 $0\le t<1$ 用 $d$，以后在 $2^j\le t<2^{j+1}$ 用 $V_j$ 及 (2)，并且随时可改用 $d$。舍入的最后一项只需积分 $\min(d,4e^{-t})$，至多为 $C d\log(e/d)$。这证明 (1)。

尤其若 $e(V_j)+q(V_j,2^j)\le C_0 2^{-(1+\alpha)j}$，$\alpha>0$，则

$$
 \mathscr H\le C_{\alpha,C_0}d^{\alpha/(1+\alpha)} . \tag{3}
$$

这里 $C_0$ 可以依赖固定的端点余量，不能随格距、缝宽或格点数增加。例子是有限字母表 $|V_j|\le\exp(2^{j-1})$，此时 $k_m(l,v)\le1/P_{V\mid m}(v)$，$q$ 至多 $\exp(-2^{j-1})$。对带噪报告则只看阈值以外的一次尾概率。也可用任一参考律替代分母中的 $P_{V\mid m}$ 估计 $q$。若分母替换后的对数超过 $t/2$ 的概率为 $p$，原来的 $q(V,t)\le p+e^{-t/2}$，因为在真实 $V$ 边缘下参考密度比超过 $e^{t/2}$ 的概率至多为 $e^{-t/2}$。

## 只用两侧乘积混合的近似

这里不要求报告条件下的预测误差。设对每个 $j$，在已读 $m$ 后有 $n_j$ 个右侧概率 $\nu_{m,i}$ 和随 $l$ 变化的非负权重 $a_{m,i}(l)$，总和一。假设

$$
 \mathbb E_{m,l}\left\| P_{R\mid m,l}-
       \sum_{i=1}^{n_j}a_{m,i}(l)\nu_{m,i}\right\|_{\rm TV}
       \le \epsilon_j .
$$

若 $n_j\le C_1 2^j/(1+j)$ 且 $\epsilon_j\le C_2 2^{-(1+\alpha)j}$，仍有 (3)，常数可再依赖 $C_1,C_2$。证明时把权重向量按 $\ell^1$ 精度 $2^{-(1+\alpha)j}$ 离散化。单纯形的网可取至多 $(1+2^{1+(1+\alpha)j})^{n_j}$ 个点，这是在相应范数球中用不交半径一半的小球比较体积。按最近网点生成有限报告，给定 $m$ 所需对数字母数至多 $C_3 2^j$。原条件律到报告所指混合律的平均距离至多 $\epsilon_j+2^{-(1+\alpha)j}$；改用报告后的真实条件律再乘二即可。把级数指标平移固定数步，使用有限字母的 (3) 得证。最前若干级只用 $d$。

例如两侧真实联合律到 $n_j$ 个乘积概率凸组合的平均总变差至多 $\epsilon_j$ 即够。先保留混合律中给定左侧的右侧核，再将左边缘换回真实边缘，至多再付一次 $\epsilon_j$。故这里允许[已积分的屏蔽](../pressure/kernel.md)型的有号抵消。它要求近似的速度和字母代价配套，而且须对[两份指定的平面分割](collar.md)验证。已有固定精度三维报告的紧性尚不提供这些输入。
