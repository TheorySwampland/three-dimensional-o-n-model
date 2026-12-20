# 一颗星上的有限 Fourier 比值判据

三维最近邻零场 XY 铁磁，$\beta>0$，全对齐磁化为零，$\pi$ 是自由参考态，$\eta$ 为任意 Gibbs 态。固定中心 $o$，邻点按任意次序记为 $j=1,\ldots,6$。对 $p\in\mathbb Z^6$ 写
$$
   E_p=\exp\left(\mathrm i\sum_{j=1}^6p_j(\alpha_j-\alpha_o)\right),
 \quad
   \Phi(p)=\pi(E_p)>0,\qquad R(p)=\frac{\eta(E_p)}{\Phi(p)} .
$$
正性由任一包含这颗星的自由盒中的流展开及 Ginibre 单调性得到。$R(0)=1$，$R(-p)=\overline{R(p)}$，$|R(p)|\le1$，最后一项由[任意外角比较](../../continuity/order.md#正边界的极端性与四单位电荷)。

**定理。** 存在只依赖 $\beta$ 的有限 $m$ 与 $c>0$，令 $I=\{0,\ldots,m\}^6$。以下 Hermitian 矩阵在常向量的正交补上有
$$
 \boxed{\quad
 \inf_{\substack{\|a\|_2=1\\\sum_{p\in I} a_p=0}}
   \sum_{p,q\in I}\bar a_p R(q-p)a_q
       \ \le\ -c\sum_{j=1}^6 \big[1-\Re R(e_j)\big].
 \quad}                                                              \tag{1}
$$
$e_j$ 为第 $j$ 个标准基向量。因而只要在**任意一颗星**上这个有限矩阵半正定，就有 $\eta=\pi$。反过来，若 $\eta=\pi$，整个矩阵的元都为一。

这是傅里叶矩逐项除以参考值后的正性要求。[双角 Gram 核](../../ising-ii/prism/replica.md#电荷间的正定核)本身不直接给出此正性。下面的证明给出一组与 $\eta$ 无关的固定有限测试，且不需要预先确定 $\eta$ 在整体反射下不变。

## 单点 Ward 的局部化

对 $k\ge1$ 取归一化的圆周三角多项式
$$
   f_k(t)=\frac{(1+\cos t)^k}
                 {\int (1+\cos u)^k\,du/(2\pi)},\qquad
   H_k(\alpha)=\prod_{j=1}^6 f_k(\alpha_j).
$$
令
$$
 U_k(\alpha)=H_k(\alpha)
      \left[\beta\sin\alpha_o\sum_{j=1}^6\sin(\alpha_o-\alpha_j)
                                       -\cos\alpha_o\right].
$$
对任意 Gibbs 态，$U_k$ 的期望为零。这只须用原点的条件密度乘 $\sin\alpha_o$ 作一次分部积分。

对六个邻点分别将角度增加 $t_j$，原点不动，所得算子记为 $T_t$。置
$$
                 P_k(t)=\pi(U_k\circ T_t).
$$
这是实三角多项式，$P_k(0)=0$，反射对称给 $P_k(-t)=P_k(t)$。在六维三角多项式上定义线性泛函 $\mathcal R(e^{\mathrm i p\cdot t})=R(p)$。有
$$
                         \mathcal R(P_k)=\eta(U_k)=0.                \tag{2}
$$
事实上逐项展开 $U_k$。[任意 Gibbs 态的整体旋转不变性](../../lee/phase/exterior.md#对-gibbs-态的推论)消去总电荷非零的项。每个剩余项都是 $E_p$ 的倍数，邻点平移将它乘以 $e^{\mathrm i p\cdot t}$，故 (2) 成立。

## 对确定相位的严格下界

写 $g$ 为 $\pi$ 的六邻点边缘相对于 Haar 概率的密度，$g$ 光滑且有严格正下界。只须同时更新六邻点，再对外部自旋积分，局部场一致有界。令
$$
               h(t)=\beta\sum_j e^{-\mathrm i t_j},
                    \qquad u=|h(t)|,\qquad A(u)=I_1(u)/I_0(u).
$$
当 $k\to\infty$，在 $C^2$ 中有
$$
        P_k(t)\longrightarrow
        P_\infty(t)=g(-t)\big[6\beta\,\mathbb E_h\sin^2\theta
                              -\mathbb E_h\cos\theta\big],
$$
其中 $\mathbb E_h$ 是单点圆周先验乘
$e^{\Re(\bar h e^{\mathrm i\theta})}$ 后归一的期望。事实上将六邻点的积分变量改为加完 $t$ 的角度，乘积密度 $H_k$ 是集中到六个零角的近似恒等核。其余因子及前两阶 $t$ 导数在紧集上一致连续，可以同时取极限。

在场方向上的二阶矩至少为垂直方向上的二阶矩，差为 $I_2(u)/I_0(u)\ge0$。垂直二阶矩为 $A(u)/u$，由角分部积分，零点取 $1/2$。于是
$$
 P_\infty(t)\ge
       g(-t)\frac{A(u)}u(6\beta-\Re h(t))
        \ge c_\beta\sum_j|e^{\mathrm i t_j}-1|^2 .                   \tag{3}
$$
$P_k(0)=P_\infty(0)=0$，且两者在零点的梯度也都为零。因此 $C^2$ 收敛保证充分大而固定的 $k$ 时，$P_k$ 仍有 (3) 中一半的下界。

## 有限平方分解

记 $z_j=e^{\mathrm i t_j}$，列向量 $v=z-\mathbf1$。对于上面固定的 $P_k$，有一个常数 $a>0$ 和有限多个普通复多项式 $B_l$，满足
$$
                 P_k=a|v|^2+\sum_l |B_l(z)|^2,\qquad B_l(\mathbf1)=0 .
                                                                        \tag{4}
$$

先写 $P_k=v^*M(z)v$，其中 $M$ 为 Hermitian Laurent 多项式矩阵。确实，作为 Laurent 多项式在 $z=\mathbf1$ 的值和所有一阶导数都为零。乘单项式去掉负次数，在 $\mathbf1$ 展开，每项至少有两个 $z_j-1$ 因子。除回单项式并在圆周上将一个因子换成 $-z_j(\bar z_j-1)$，即可按两指标分组。取 Hermitian 部，再与 $\overline{M(\bar z)}$ 平均，保持恒等式且使 $M(\mathbf1)$ 为实对称。此矩阵为 $P_k$ 关于 $t$ 在原点的 Hessian 的一半，故严格正定。

在 $M$ 上加
$$
                         C(|v|^2 I-vv^*)
$$
不改变 $v^*Mv$ 且不破坏原点附近的严格正性。在这邻域外，$|v|$ 一致离零，在 $v$ 的方向已有一致正下界，正交方向可用上述附加项控制。由矩阵范数有界及二次配方，取足够大的固定 $C$ 即得处处严格正定。再减去足够小的 $aI$，仍有一致正下界，记所得矩阵为 $L$。

最后取乘积 Fejér 核
$$
    K_N(t)=N^{-6}\left|\prod_{j=1}^6\sum_{k=0}^{N-1}
                                          e^{\mathrm i k t_j}\right|^2.
$$
在 $L$ 的有限 Fourier 支撑上将系数除以 $\widehat K_N(p)$，得到 $L_N$。当 $N$ 充分大，这些除数都正且趋于一，故 $L_N$ 仍处处正定。由 $L=K_N*L_N$，
$$
              v^*L(z)v=\int K_N(t-u)\,
                        v(z)^*L_N(e^{\mathrm i u})v(z)\, \frac{du}{(2\pi)^6}.
$$
右侧是在至多每变量 $N$ 次的普通单项式向量上取半正定二次型。确实对每个 $u$ 可用 $L_N^{1/2}$ 和 Fejér 核的模平方表示取系数 Gram 矩阵，再对 $u$ 积分。有限维分解即得 (4)，在 $\mathbf1$ 处取值说明每个 $B_l$ 都为零。

## 读出负方向

对 (4) 施加 $\mathcal R$，用 (2)，写 $B_l=\sum_{p\in I} b_{l,p}z^p$，得
$$
    \sum_l\sum_{p,q\in I}\bar b_{l,p} R(q-p)b_{l,q}
             =-2a\sum_{j=1}^6 [1-\Re R(e_j)] .
$$
每个系数向量的分量和为零。可把 $a$ 进一步缩小使余项不恒零。除以 $\sum_l\|b_l\|^2$ 得 (1)。由[最近邻的严格性](../../ising-ii/prism/strict.md#比值的差分)，一条邻边达到参考期望已经迫使 $\eta=\pi$。

特别地，只要在这一颗星上，$\eta$ 的有限多个角差 Fourier 矩可由给 $\pi$ 乘一组与自旋独立的随机相位得到，就有 $\eta=\pi$。因为此时比值矩阵是普通特征函数的 Gram 矩阵。相位之间不必独立。一般 Gibbs 态是否有足够的比值正性，尚未在这里解决。
