# 极点场下带任意平移的余空间收缩

**研究推导，待复核。** 取[纵轴高阶矩](longitudinal.md)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、可积二荷纪录及共同子列。取 $m\ge1$ 份独立原层，$m$ 固定，主模 $M$ 的直和维数为 $r=mN$，其余空间合成 $X$，$P$ 是余空间投影。主模式实场为 $h\in\mathbb R^r$，记
$$
       H=\eta |h|,\qquad
       d\nu_h=e^{h\cdot M-|h|^2/2}\,d\mathbb P^{\otimes m},
            \qquad \mu_h=\nu_h/\nu_h(1).
$$
$0<\nu_h(1)\le1$。取余空间的实对称收缩 $S$，各层对角块为零，$l\in\operatorname{Ran}(I-S)$。记
$$
        W_S=X^{\mathsf T} S X/2,\qquad
        d=l^{\mathsf T}(I-S)^\dagger l,\qquad Z=W_S+l^{\mathsf T}X.
$$
不对取到边界的特征值数目另作限制。

## 三个估计

对所有 $h$，由[全纯平移 (3)](schur.md#平移复高斯的收缩)与[余报告包络 (1)](free.md#一致的高斯包络)有
$$
       \int e^{Z-d/2}\,d\nu_h\le C e^{-c H^2}.
                                                                    \tag{1}
$$
另有固定 $a>0$，对所有 $h$，
$$
       \int e^{(1+a\tau)(Z-d/2)}\,d\nu_h\le C\eta^{-r/2}.
                                                                    \tag{2}
$$
在 $H\le L\sqrt{\log(1/\eta)}$ 内，设
$$
             K_0=e^{C_0(1+H)},\qquad T=\tau^{-1}\log^3(1/\eta).
$$
存在固定的 $\lambda>0,\ C_0<\infty$，使得对 $k\ge0$，
$$
 \boxed{\quad
    \mu_h\{Z\ge d/2+k-\lambda d\}
         \le C\exp\{-(1+\lambda)k-\lambda d\}
                \qquad(K_0\le k+d\le T).
     \quad}                                                         \tag{3}
$$
$L<\infty$ 可任意固定，格距门槛可依赖 $L$。估计 (3) 的主项是相对 $d/2$ 多得一个固定比例的节省。

## 稍微放大收缩

把平移式用于 $\sqrt{1+a\tau}\,X$，平移源改成 $\sqrt{1+a\tau}\,l$。每一层的平方范数按该层的 $h$ 分量 $h_i$ 给出
$$
   \mathbb E\exp\{(1+a\tau)B+h_i\cdot(M_i+M'_i)-|h_i|^2\}
     =\mathbb E\exp\{W+a\tau B-|\overline M_i-h_i|^2+
                                               |\Delta_i|^2/4\}.
$$
等式中只有一层与其独立复制，$B=\langle X_i,X'_i\rangle$，$W=B+M_i\cdot M'_i$，$\overline M_i=(M_i+M'_i)/2$，$\Delta_i=M_i-M'_i$。去掉负平方，按 $e^W$ 归一以后，$e^{a\tau |B|}$ 取任意固定阶矩只需将 $a$ 取得充分小，$e^{|\Delta_i|^2/4}$ 还有 Hölder 余量，见[全耦合处的余尾](../onset/tail.md#用全耦合处理余尾)。故上述平方范数至多 $C\mathbb E e^W\lesssim\eta^{-N}$。乘各层范数即得 (2)。

## 有限个观测量与低空间模式

先记下 $\mu_h$ 下不加层间作用时的矩估计，仍限 $H\le L\sqrt{\log(1/\eta)}$。对任意单位实列 $w$，任意实对称 $J$ 满足 $\|J\|\le1$ 且各层对角块为零，有
$$
      \|\langle w,X\rangle\|_p+\|\langle w',M-h\rangle\|_p
                 \lesssim\sqrt p,\qquad
                 \|W_J\|_p\lesssim p \qquad(p\ge1).                 \tag{4}
$$
这里 $w'$ 是主空间任一单位列。第一式用[中心化单窗 (3)](../largefield/center.md#同一图或两份独立图上的重叠)及[纵轴均值、核的上界 (3)](longitudinal.md#同号与异号的区别)和其后的 $\|G_t\|_{\rm F}\lesssim1$。第二式用[全部阶的张量收缩 (2)](longitudinal.md#结论)于各层各轴，阶数可向上取整到偶数。常数不依赖 $w,w',J$。

令 $p$ 为不小于 $k+d$ 的最小偶数，$p\le T+2\le\eta^{-21/10}$。逐层把 $F$ 的像中各色去主模后的列同本层的 $l_i$ 一起张成子空间，$F$ 为[纵轴矩](longitudinal.md#结论)在该 $p$ 上的胞投影。记总的正交投影为 $G$。有 $\operatorname{rank}G\le C p^{3\theta}$，$G X$ 保留 $l^{\mathsf T}X$，且 $\operatorname{Ran}(P-G)$ 包含于高模式 $I-F$。由[高模张量收缩 (2)](longitudinal.md#结论)逐层、逐轴应用，
$$
             \big\|W_S-\tfrac12 (G X)^{\mathsf T} S (G X)\big\|_p
                                   \le C e^{C H}p^{1-c}.
$$
这里 $G$ 可混合本层各轴。先把压缩外的项写成含一个 $P-G$ 的两项，再将该投影同 $I-F$ 相乘，把其余算子合为一个收缩即可。

取任意小的固定 $b>0$。增大 $C_0$，由 Markov 上式的绝对值超过 $b(k+d)$ 的概率至多 $e^{-3(k+d)}$。对 $x=GX$，任意 $0<q<1$，
$$
 \begin{aligned}
      W_S(x)+l^{\mathsf T}x
        &\le \tfrac12 x^{\mathsf T} S x+\tfrac q2 d+
                          \tfrac1{2q} x^{\mathsf T}(I-S)x\\
        &\le \tfrac q2 d+\frac{2-q}{2q}\|x\|^2 .
 \end{aligned}
$$
首行是在 $I-S$ 的像上 Cauchy。因此 (3) 的事件在例外之外必有
$$
      \frac{2-q}{2q}\|G X\|^2\ge
                (1-b) k+\big((1-q)/2-\lambda-b\big)d .
                                                                    \tag{5}
$$

在 $G$ 的像中取任意实单位列 $w$，$0\le t\le C\sqrt p$。[任意方向实场谱隙 (2)](residual.md#两个范围)及主窗的根乘积给
$$
        \log\mathbb E_{\mu_h} e^{t\langle w,X\rangle}
              \le (1-\epsilon)t^2/2+C H^4 .
$$
确实 $\eta t\le C \log^{3/2}(1/\eta)$，且 $\log\nu_h(1)\ge-C H^4$ 由 $\log(1+z)-z\ge-z^2/2$ 于 $z\ge0$。用有限球面网，任意 $R\lesssim\sqrt p$ 有
$$
          \mu_h\{\|G X\|\ge R\}\le
          \exp\left\{-\frac{(1-\xi)^2R^2}{2(1-\epsilon)}
                                +C_\xi p^{3\theta}+C H^4\right\} ,
$$
其中网使某方向至少读取范数的 $1-\xi$ 倍。在 (5) 先取 $q$ 充分近一，使 $q/((2-q)(1-\epsilon))>1$。再取 $\xi,b$ 和 $\lambda$ 充分小，使代入的 $k,d$ 两个衰减系数分别严格大于 $1+2\lambda,2\lambda$。最后增加 $C_0$，因 $3\theta<1$，两项误差之和小于 $\lambda(k+d)$，得 (3)。

## 插入有界个数的读数

下文 $Q$ 代表 (4) 中变量的任意固定长度乘积，允许空积，允许另加常数。记 $J=Z-d/2$。仍取 $H\le L\sqrt{\log(1/\eta)}$，$0\le d\le T/4$。存在 $a_1>0$、$c>0$，对 $1\le q\le 1+a_1\tau$ 有
$$
 \boxed{\qquad
     \int |Q| e^{qJ}\,d\nu_h\le C_Q e^{-c H^2+C_Q H}
                    \begin{cases}
                     1,& d<K_0,\\
                     e^{-c d}+e^{-c\tau T},& d\ge K_0 .
                    \end{cases}
          \qquad}                                                   \tag{6}
$$
常数只用到读数个数及固定参数。

在 $J>T/2$ 上用 (2) 及 Hölder。具体地，取 $a_1=a/4$，先把 $q$ 放大到 $1+a\tau/2$，取出 $e^{-a\tau T/8}$。余下用指数 $(1+a\tau)/(1+a\tau/2)$，共轭阶为 $O(1/\tau)$。由 (4)，所有损失都是 $1/\eta$ 的固定幂，可用 $\tau T=\log^3(1/\eta)$ 吸收，尚能保留 $e^{-c H^2}$。

对 $J\le T/2$，若 $d\ge K_0$，先在 $J\le-\lambda d$ 用 (4) 和 $\nu_h(1)\lesssim e^{-cH^2}$，后者见[全实场亏损 (1)](residual.md#两个范围)。其余按 $J+\lambda d$ 的整数部分 $k$ 分档。以 (3) 估计每档，乘 $e^{q(k+1-\lambda d)}$。为带上 $|Q|$，用足够大的固定阶 Hölder 和 (4)，使 (3) 中 $k,d$ 两系数仍分别严格大于 $1+\lambda/2,\lambda/2$。求和得到 $C_Q e^{-cH^2-cd}$。

若 $d<K_0$，$J+\lambda d\ge\lceil K_0\rceil$ 的部分同样求和。余下有 $J\le K_0+1$。取 $p=2+K_0$，按正测度 $e^J d\nu_h$ 作 Hölder，
$$
      \int_{J\le K_0+1}|Q| e^{qJ}\,d\nu_h
       \le e^{(q-1+1/p)(K_0+1)}
          \left(\int e^Jd\nu_h\right)^{1-1/p}\|Q\|_{L^p(\nu_h)} .
$$
第一项一致有界，因为 $\tau K_0\to0$。第二项用 (1)，第三项用 (4)，共得 (6)。

特别 $d,H$ 有界时，对任意固定 $Q$，$|Q| e^{q J}$ 在这些独立层上有一致可积性。把上述求和改从充分高的一档开始，(3) 给一致指数尾至 $T/2$，以上由 (2) 的余量去除。对 $J$ 有上界的部分直接用 (4) 即可。
