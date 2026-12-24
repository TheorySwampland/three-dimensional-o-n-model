# 任意剂量下的单点预测上界

**研究推导，待复核。** 三维最近邻零场球面铁磁图，任意固定有限 $N\ge3$，用[偶周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 选态。$S_i=\sqrt2\,s_i$，这里 $t$ 是每个**原格点**实轴的精度。给任意有限集合上的报告
$$
                 O_i=\sqrt t\,S_i+\xi_i ,
$$
噪声为独立标准高斯。下文前三节不要求 W、二荷纪录或 $R g_R$ 有下界。

## 结论

任意格点 $i$，允许报告包括 $i$，有
$$
             \boxed{\qquad
              \mathbb E|\mathbb E[S_i\mid O]|^2
                                  \le C\min(1,\sqrt t).
                 \qquad}                                            \tag{1}
$$
在[可由整盒报告模拟](../posterior/prediction.md#一个强观测可以模拟整个试验)的任意线性试验下也成立，只要求精度矩阵至多 $t I$。允许报告集合穷竭到全空间，按鞅收敛即可。

在[一访检验](../saturation/newton/window.md)中，单轴报告用同样的物理精度 $t$。沿用[移动根](root.md)的 $r_i,\iota_i,a_i,m_i$，但这里的窗可以任意非负。置
$$
                  w_i(t)=r_i^2/\iota_i .
$$
有以下截断估计，$B\ge1,\ t_0>0$，
$$
        \boxed{\qquad
           \int_{t_0}^\infty \mathbb E\left[
             \frac{a_i^2}{\iota_i}\mathbf1_{\{w_i(t)\le B\}}\right]
                         \frac{dt}{t^2}\le C B/\sqrt{t_0}.
                \qquad}                                             \tag{2}
$$
的确[同点预测 (4)](tilt.md#一根标记腿下的同点预测)和
$\mathbb E[\widehat{Z_i^2}-\widehat{\operatorname{Var}}Y_i]=\mathbb E m_i^2$
给 $\mathbb E(a_i/r_i)^2\le4\mathbb E m_i^2$，用 (1) 即得。只在分母正处取比，在 $r_i=0$ 处把 $a_i/r_i$ 取零。这里尚未给 $w_i(t)$ 大值的积分估计。

## 删去块均值的报告

在边长 $L$ 的格点立方体 $B$ 上取零和实向量表 $h$。由[周期高斯支配](../../continuity/atom.md#层间振荡与任意一荷乘算子)的相同平移计算，
$$
      \mathbb E e^{h\cdot S}\le
             \exp\left(\tfrac12 h^{\mathsf T}K_B h\right),\qquad
                   K_B=\frac2{\beta_*}(-\Delta_B)^\dagger\otimes I_N .
$$
这里 $-\Delta_B$ 是只计盒内边的图 Laplace，$\dagger$ 表零和空间上的逆，常数处取零。确实在大周期图上得到的是大图逆，去掉盒外边并分别在各分量上求解，按变分公式只会放大二次型。多个不交立方体上分别零和时同理，$K$ 取各盒 $K_B$ 的直和。此步只在给定的偶周期图上平移梯度，随后取全格极限。

设大盒 $D$ 恰由这样的块组成，$P$ 为块平均正交投影，$Q=I-P$。由一维路径 Laplace 特征值 $4\sin^2(\pi j/(2L))$，$0\le j<L$，得
$$
        \|K\|_{\rm op}\le C L^2,\qquad
              \operatorname{tr}K^2\le C |D| L .
$$
确实每块对非零频率 $k$ 求和时只需 $C L^4\sum_{k\ne0}|k|^{-4}$。以 $L_H$ 表高通报告 $QO$ 在其子空间上对标准高斯的密度，令 $S'$ 是一份独立副本。在 $t\|K\|_{\rm op}\le1/2$ 时，
$$
 \begin{aligned}
    \mathbb E_\gamma L_H^2
       &=\mathbb E\exp(t S^{\mathsf T} Q S')\\
       &\le\mathbb E\exp(t^2 S^{\mathsf T} K S/2)
        \le \det(I-t^2 K^2)^{-1/2}
        \le\exp(C t^2 |D| L).
 \end{aligned}                                                       \tag{3}
$$
第二次支配先用标准高斯 $Z$ 把二次指数写成 $t K^{1/2} Z$ 的实源。第一行在两份自旋共同取平均后使用，没有给带任意边界的条件模型假设红外界。

## 加回低频

整盒报告相对标准高斯的熵记为 $F_D(t)$。给定高通报告后，$PO$ 是低频高斯平移的混合。用熵的链式法则、条件凸性及 (3)，
$$
          F_D(t)
             \le \log \mathbb E_\gamma L_H^2
                   +\tfrac12 t\,\mathbb E|P S|^2
             \le C |D| (t^2 L+t/L).
$$
最后用[周期端点的盒平均](../../continuity/endpoint.md#周期盒的穿越)在每一块上给 $C/L$ 的平方均值。对小 $t$，取 $L$ 为 $c/\sqrt t$ 的下整，$c>0$ 充分小使 (3) 到 $2t$ 仍可用。于是 $F_D(2t)\lesssim |D|t^{3/2}$。由[创新公式](../../ising-iii/plateau/information.md#熵与条件协方差)，$F_D'(t)$ 是整盒真实后验均值平方和的期望的一半，且该导数不减。因此
$$
       \sum_{j\in D}\mathbb E|\mathbb E[S_j\mid O_D]|^2
                                 \le C |D|\sqrt t .
$$
将给定的有限报告集合及 $i$ 同平移，使平移像在 $D$ 内。$D$ 可取任意大的整块倍数，故有至少 $|D|/2$ 种不同平移。每种平移下再读整盒，逐点预测二阶矩不减。求和即得 (1)，不够小的 $t$ 直接用 $S_i$ 有界。

## 在 $R g_R$ 有正下界的尺度

固定 $T>0$，$D$ 直径 $O(R)$，取 $t=T/(R^3 g_R)$，假定 $R g_R\ge c_0>0$。整盒报告相对标准高斯的密度 $L_t$ 对某个 $\epsilon=\epsilon(T,c_0,D/R)>0$ 有
$$
                        \mathbb E_\gamma L_t^{1+\epsilon}\le C.
                                                                    \tag{4}
$$
可以放大 $D$ 为边长是 $L$ 的倍数的立方体，$L\asymp R$ 且 $t\|K\|_{\rm op}\le1/2$，最后再条件平均。这里也用了端点 $g_R\lesssim1/R$。

给定高通报告后，在低频子空间对平移的高斯密度作 Jensen 再求积分。以 $a=\epsilon(1+\epsilon)t/2$ 记，有
$$
        \mathbb E_\gamma L_t^{1+\epsilon}
           \le \mathbb E_{\rm true}\left[L_H(QO)^\epsilon
                                                e^{a|P S|^2}\right]
           \le\left(\mathbb E_\gamma L_H^{1+2\epsilon}
                        \ \mathbb E e^{2a|PS|^2}\right)^{1/2}.
$$
取 $\epsilon\le1/2$，首项由 (3) 有界。低频维数有界，每一块的标准化常数方向 $v$ 满足 $\mathbb E(v\cdot S)^2\lesssim L^2$。各高阶偶矩至多是 $(C L^2)^k(2k-1)!!$，由[同平面积和式](../discovery/charge.md#带重数的两端)或实磁矩上界。取 $\epsilon$ 充分小，再对有限多个方向作 Hölder，次项亦有界。

由同一方法，给出[固定剂量的移动根](root.md#结论)估计时，在本节的附加下界下有某个 $\eta>0$ 使
$$
   \mathbb E\big[(|m_i|/\sqrt g)^{2+\eta}
              +(r_i/\sqrt g)^{2+\eta}
              +(\iota_i/g)^{1+\eta/4}
              +(|a_i|/g)^{1+\eta/4}\big]\le C .                     \tag{5}
$$
具体取[大盒行估计](root.md#用行的对数矩控制大值)中的 $G,M,J_i,W_i$。在[多一份报告](noise.md#多取一份独立报告)中，(4) 及 Hölder 使得纯噪声下的伸展指数尾在真实律下仍为同幂的伸展指数尾。对实际后验的一、二阶张量用条件 Jensen，可得 $\mathbb E e^{c(\|G\|_{\rm HS}+\|M\|^2)}\le C$，因为这两项分别只需要二次、一次 Hermite。因 $\|G\|_{\rm HS}$ 是次鞅，时间上确界也有指数尾。于是所引大盒行估计中触发停止的部分可换成 $C e^{-c L'}$，$L'$ 是该处的停止界。仍取 $L'=c'\log x$ 且 $c'$ 充分小，大值积分尾便有固定正幂。作相同的平移即得 (5) 的前两项。后两项用 $\iota_i\le r_i^2$ 和[带号读数 (6)](root.md#带号和不带号的报告密度)，将 $\eta$ 缩小到至多一，或直接用 $|a_i|\le r_i(|m_i|+\sqrt{D_i})$ 及 $\mathbb E D_i=O(g)$ 作 Hölder。

在 W 与相同磁链子列下，(5) 把[一阶逼近 (1)](root.md#结论)的两个 $o(g)$ 提升到某个严格大于一的矩阶。仍以 $g$ 为单位，当 $q=b/g\to0$ 时尚不能由此求出两项按 $b$ 归一的误差。
