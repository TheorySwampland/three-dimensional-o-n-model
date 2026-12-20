# 三维 XY 有序相的变向弱场与确定角度轮廓

取固定 $\beta>0$，设三维最近邻零场 XY 的正向磁化为 $m>0$。用[平移不变态分类](../state.md#平移不变-gibbs-态)，记各方向 $e$ 上的平移遍历态为 $\pi_e$，均值 $me$。取边长 $R\to\infty$ 的偶周期立方格，格点记为 $i$，按小格等距嵌入单位环面 $\mathbb T^3$。取两分量场
$$
            R^{-2}b_{R,i},\qquad
            c\le b_{R,i}^1,b_{R,i}^2\le C,\qquad 0<c<C<\infty .
$$
记零场周期律为 $P_R$，加场律为 $Q_R$。假设 $b_R$ 按小格常值延拓后在 $L^2$ 中弱收敛到 $b$。没有要求这些场同向。

## 结论

设 $M_{R,i}=Q_R s_i$，$A_l$ 是 $i+\{0,\ldots,l-1\}^3$ 的移动平均。沿任一尺度序列可再取子列，得到确定的 $H^1(\mathbb T^3)$ 角度 $\phi$，取值于 $[\arctan(c/C),\arctan(C/c)]$，使
$$
 \begin{aligned}
   M_R&\longrightarrow m e_\phi
                &&\text{强收敛于 }L^2(\mathbb T^3),\\
   Q_R\|A_{l_R}s-m e_\phi\|_{L^2}^2 &\longrightarrow0,
                &&R^{2/3}\ll l_R\ll R .
 \end{aligned}                                                       \tag{1}
$$
这里 $e_\phi=(\cos\phi,\sin\phi)$。对每个固定有界连续局部自旋函数 $F$，写 $F_i$ 为其平移，沿相同子列有
$$
           Q_R\|A_{l_R}(F_i)-\pi_{e_\phi}(F)\|_{L^2}^2
                              \longrightarrow0 .                    \tag{2}
$$
令 $j_{i,k}=\beta\det(s_i,s_{i+e_k})$。平均流 $R\,Q_R j$ 在 $L^2$ 中有界，任一弱极限 $J$ 满足
$$
             -\operatorname{div}J=m\,e_\phi^\perp\cdot b,\qquad
                 e_\phi^\perp=(-\sin\phi,\cos\phi).                 \tag{3}
$$
下文还给出一个与所取场无关的压强子列。这里未确定 $J$ 是否必为刚度乘 $\nabla\phi$，也未证明子列压强唯一。

## 正象限的逐点行和

在任意有限铁磁 XY 图上，设场为 $(\ell_i,r_i)$，两分量皆正。写 $X_i=s_i^1,\ Y_i=s_i^2$。给定[象限角](gap.md) $t$ 后，两套符号独立。象限角分布满足格条件，$\mathbb E[X_i\mid t]$ 逐坐标递减，$\mathbb E[Y_i\mid t]$ 逐坐标递增。有限乘积区间上的正关联可先在各坐标有限网格上用末坐标归纳，再作 Riemann 和极限。结合各套符号的条件正关联，得到
$$
 \operatorname{Cov}(X_i,X_j),\ \operatorname{Cov}(Y_i,Y_j)\ge0,\qquad
                       \operatorname{Cov}(X_i,Y_j)\le0.
$$
对 $X_i,Y_i$ 作整体转角，因边权不变，有
$$
 \begin{aligned}
 \sum_j \big[r_j\operatorname{Cov}(X_i,X_j)
                   -\ell_j\operatorname{Cov}(X_i,Y_j)\big]&=\mathbb E Y_i,\\
 \sum_j \big[\ell_j\operatorname{Cov}(Y_i,Y_j)
                   -r_j\operatorname{Cov}(Y_i,X_j)\big]&=\mathbb E X_i .
 \end{aligned}                                                      \tag{4}
$$
各项均非负。代回本题的场，协方差矩阵的绝对行和至多 $R^2/c$。因此
$$
  \operatorname{Var}_{Q_R}\left(\sum_i v_i\cdot s_i\right)
                \le (R^2/c)\sum_i |v_i|^2,\qquad
  Q_R\|A_l(s-M_R)\|_{L^2}^2\le 2R^2/(c l^3).                      \tag{5}
$$
由符号律还知 $M_{R,i}$ 两坐标为正。将场的第一分量逐点增加到 $C/R^2$、第二分量减少到 $c/R^2$，(4) 前的协方差符号给第一坐标均值不减、第二坐标均值不增。改后各处均值都平行于 $(C,c)$，故原均值的角度至少为 $\arctan(c/C)$。对调两坐标即得另一侧界。

## 体积熵与平均梯度

写 $V=R^3$，$D_R=D(Q_R\Vert P_R)$。权比的对数振幅直接给 $D_R\le 2\sqrt2 CR$。对任意实测试 $Z$，用 Jensen 得
$$
               Q_R Z\le D_R+\log P_R e^Z .
$$
用[周期位移](signal.md#边位移)的向量版本于 $Z=\langle w,\nabla s\rangle$，再对 $w$ 优化，得到
$$
                     \sum_{i,k}|M_{R,i+e_k}-M_{R,i}|^2\le2D_R/\beta.
                                                                    \tag{6}
$$
相同地，实流有 $P_R e^{\sum w j}\le e^{\beta\sum w^2/2}$。事实上每边指数变成带偏角、强度 $\beta\sqrt{1+w^2}$ 的余弦。对各边指数用两种整数幂展开后，去掉相位只增大配分，剩余的强度增量逐边至多 $\beta w^2/2$。于是 $\sum |Q_R j|^2\le2\beta D_R$。

由 (6) 得 $M_R$ 的 $L^2$ 相对紧性及 $H^1$ 极限。例如将各格立方体作多线性插值，梯度平方积分至多 $C R^{-1}\sum|\nabla M_R|^2$，插值从格胞常值改变的 $L^2$ 误差平方至多 $C V^{-1}\sum |\nabla M_R|^2$。取 Fourier 模并截尾即得紧性。同时
$$
 \|M_R-A_l M_R\|_{L^2}^2\le C l^2 V^{-1}\sum|\nabla M_R|^2
                          \le C'(l/R)^2 .                           \tag{7}
$$
取强极限为 $M$。在 $R^{2/3}\ll l\ll R$ 时，(5) 与 (7) 已给 $Q_R\|A_l s-M\|_{L^2}^2\to0$。

## 固定小盒和增长盒之间

对整数 $1\le a\le l\le R/2$，有
$$
             Q_R\|(A_a-A_l)s\|_{L^2}^2
                        \le C_\beta/a+C'_{\beta,C}(l/R)^2.          \tag{8}
$$
说明这一步的熵估计。设 $L$ 为正格点 Laplace 矩阵，逆只在常数模的正交补上取，$B=A_a-A_l$。$P_R$ 下 $Bs$ 对计数内积的次高斯矩阵可取
$K=\beta^{-1} B L^{-1} B^*\otimes I_2$，对任意测试先用周期边函数 $\nabla L^{-1}B^*$ 即得。其算子范数至多 $C_\beta l^2$，因为 $\widehat L(p)\ge c_0 |p|^2$ 且 $|\widehat B(p)|\le C_0\min(l|p|,1)$。还有
$$
                       V^{-1}\operatorname{Tr} K\le C_\beta/a .
$$
确实，对 $0<|p|\le1/a$ 将 $\widehat B$ 以二控制，按半径壳对 $|p|^{-2}$ 求和。其余频率将 $\widehat L(p)^{-1}$ 以 $C_0a^2$ 控制，再用 $V^{-1}\sum_p|\widehat A_j(p)|^2=j^{-3}$，$j=a,l$。

取独立标准实高斯向量 $Z$，令 $\lambda=(4C_\beta l^2)^{-1}$，常数取足够大。用 $Z$ 线性化平方得到
$$
 \log P_R e^{\lambda\sum_i |(Bs)_i|^2}
        \le-\tfrac12\log\det(I-2\lambda K)
        \le 2\lambda\operatorname{Tr}K .
$$
在熵不等式中代入并除 $\lambda V$ 即得 (8)。

从 $Q_R$ 抽样后另取均匀格点作原点。所得周期延拓律的任一局部极限平移不变，因 $R^{-2}b_R$ 一致趋零，满足零场 Gibbs 更新。由开头的分类，先取局部极限，再放大固定立方体边长 $a$，平均磁化的长度在二阶均值下趋于 $m$。结合 (8) 及已得的增长盒极限，得到 $\||M|-m\|_{L^2}=0$。由角度范围及 $m>0$ 得到 $M=m e_\phi$，其中 $\phi\in H^1$。这证明了 (1)。

对固定局部函数 $F$，取在闭单位圆盘上的连续函数 $p$ 满足 $p(me)=\pi_e(F)$。例如先按旋转给出圆周上的连续函数，再沿半径作带原点截断的延拓。对同一随机原点的极限应用各遍历分量的立方体平均收敛，给出
$$
       \lim_{a\to\infty}\limsup_R
             Q_R\|A_a(F_i)-p(A_a s)\|_{L^2}^2=0.
$$
这里可在每个固定 $a$ 先取局部极限，均方误差在不同方向的分量上一致趋零。后者由旋转后局部函数族在一致范数下紧致及平均算子收缩得到。用 (8) 和 $p$ 的一致连续性，$p(A_a s)$ 在相同次序中可改为 $p(M)$。再施加收缩算子 $A_l$。固定 $a$ 时 $A_l A_a(F_i)$ 与 $A_l(F_i)$ 的一致误差为 $O_F(a/l)$，而 $A_l p(M)\to p(M)$ 于 $L^2$，即得 (2)。

最后对格点任意实数 $g_i$ 作转角变分，
$$
  \sum_{i,k}(g_{i+e_k}-g_i)\,Q_R j_{i,k}
     = R^{-2}\sum_i g_i b_{R,i}\cdot M_{R,i}^\perp.
$$
取 $g_i=g(i/R)$ 并除以 $R$。右边使用 $b_R$ 的弱收敛和 $M_R$ 的强收敛，左边使用 $R\,Q_R j$ 的弱收敛，得到 (3)。

## 压强的共同子列

在 $L^2(\mathbb T^3;\mathbb R^2)$ 中取所有分量介于 $c,C$ 的场 $b$。对任一格胞常值的 $b_R$，记
$$
            \mathcal P_R(b_R)=R^{-1}\log P_R
                  \exp\left(R^{-2}\sum_i b_{R,i}\cdot s_i\right).
$$
对格胞常值的增量 $v$，若线段留在所给范围，由 (5) 得
$$
 0\le \mathcal P_R(b_R+v)-\mathcal P_R(b_R)-\langle M_R,v\rangle_{L^2}
                         \le\frac1{2c}\|v\|_{L^2}^2 .               \tag{9}
$$
用格胞平均把压强延到这整个场集。再在可数稠密集作对角选择，由压强的统一 Lipschitz 界和均值映射的 $1/c$ Lipschitz 界，得同一个子列上的极限 $P(b),M(b)$，后者在 $L^2$ 中强收敛。极限仍满足 (9)，且 $|M(b)|=m$ 几乎处处。特别地，在允许的线段上有
$$
 \frac{d}{dt}P(b+t v)=\langle M(b+tv),v\rangle_{L^2}.
$$

实际上该子列也适用于 $b_R\rightharpoonup b$。由凸性，用 $b$ 的格胞平均与 $b_R$ 两端的切线夹住压强差，两个端点梯度均相对强紧，故压强差趋零。若 $M_R(b_R)$ 的某个强聚点为 $M'$，极限切线给 $P(d)\ge P(b)+\langle M',d-b\rangle$。取 $d=b\pm t v$ 并令 $t\downarrow0$，所有有界 $v$ 都能使用。为避免 $b$ 取到区间端点，起初在更大的范围 $[c/2,2C]$ 做共同选择即可。故 $M'=M(b)$。因此 (1)–(3) 中除 $J$ 的弱子列外，都可在这一共同子列上解释。
