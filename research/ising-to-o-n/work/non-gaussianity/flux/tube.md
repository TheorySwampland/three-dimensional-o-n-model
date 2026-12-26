# 中间一段割上两侧似然导数的熵预算

**研究推导，待复核。** 三维最近邻零场球面，固定有限 $N\ge3$，$\beta>0$。取零场偶周期立方体局部极限 $\pi$。在全格中取横向边长 $L$ 的方形 $D$，记 $A=L^2$，保留时间 $0,\ldots,3d$，$2\le d\le L$。给出两张端面自旋和全部侧壁
$$
    \sigma=(S_0,S_{3d},\,W_1,\ldots,W_{3d-1}),
$$
$S_k$ 表第 $k$ 层 $D$ 内的自旋，$W_k$ 为该层一步外邻。以下的比较真空取**同一横方的自由侧无限柱**。对割的两侧导数能同时控制，且不按一张硬端面的面积收费。

## 半核

以 $U$ 表一层内部作用，$V_k$ 表第 $k$ 层侧壁送入的实场作用，均只看该层。相对层球面先验，令
$$
       K(x,y)=\exp\{ U(x)/2+\beta x\cdot y+ U(y)/2\}.
$$
其正的单位首向量、首值记为 $\psi,\lambda$。在给定资料后，$L_0,R_{3d}$ 分别是两端点质量，向内递推
$$
        L_k=e^{V_k}K L_{k-1},\qquad
        R_k=e^{V_k}K R_{k+1}\qquad(1\le k\le 3d-1).
$$
因此步骤 $k\to k+1$ 上的联合密度正比于 $L_k(x)K(x,y)R_{k+1}(y)$。

取 $a=\sqrt\beta e^{-t}, b=\sqrt\beta e^t$，$t\in\mathbb R$。记 $d\gamma$ 为 $AN$ 维标准高斯概率，$d\omega$ 为层先验。作观测
$$
       z=aS_k+bS_{k+1}+\xi,\qquad \xi\sim\gamma
$$
且噪声独立。用
$$
    P_a f(z)=\int e^{U(x)/2+a z\cdot x-a^2 A/2} f(x)\,d\omega(x)
$$
表示半积分。给定 $\sigma$ 后记录 $z$ 的密度正比于 $P_a L_k\,P_b R_{k+1}\,d\gamma$。取两份梯度
$$
     h^-=\nabla_z\log\frac{P_a L_k}{P_a\psi},\qquad
     h^+=\nabla_z\log\frac{P_b R_{k+1}}{P_b\psi}.
$$
让 $\mathbb E$ 包括真实外界和独立观测。则
$$
   \boxed{\qquad
     \sum_{k=d}^{2d-1}\int_{\mathbb R}\mathbb E
                     (|h^-|^2+|h^+|^2)\,dt
                \le C\left( A\,\frac{\log^2(2d)}d+L d\right).
          \qquad}                                                   \tag{1}
$$
末项来自保留真实侧壁。如直接从自由侧平稳柱取样，只给两张端面时无此项。

## 每一步的熵差

写 $Q^\psi(y,dx)=K(y,x)\psi(x)d\omega(x)/(\lambda\psi(y))$，即比较柱的正反向条件核。给定 $\sigma$，令 $\mathbb P^\sigma$ 为实际内图律。则
$$
     \int_{-\infty}^{\infty}\mathbb E^\sigma |h^-|^2dt
       =\mathbb E^\sigma D\big(
          \mathbb P^\sigma(S_k\in\cdot\mid S_{k+1})
                                  \,\Vert\,Q^\psi(S_{k+1},\cdot)\big)
                                                                    \tag{2}
$$
及交换两边的同式。$D$ 表相对熵。

确实 $B=P_a L_k$ 和 $C=P_a\psi$ 均按[正向 Mehler 方程](../nullcone/kinetic.md#整步的梯度恒等式)演化，$P_b R_{k+1}$ 按反向方程演化。故
$$
       \frac d{dt}\mathbb E^\sigma\log(B/C)
                         =-\mathbb E^\sigma|h^-|^2 .
$$
把 $B\log(B/C)$ 的生成元移到反向因子正得此式，归一常数与 $t$ 无关。内段的 $L_k/\psi$ 连续且有正的下界和有限上界，允许常数依赖窗口。$t\to-\infty$ 时 $z/a\to S_k$，半核比趋于 $L_k(S_k)/\psi(S_k)$，由大正场集中。$t\to\infty$ 时 $az\to\beta S_{k+1}$，比值趋于 $K L_k(S_{k+1})/(\lambda\psi(S_{k+1}))$。两端均可有界收敛。两份对数之差即为 (2) 内条件密度比的对数。

给定外界后各层仍为非齐次 Markov 链。于是对 $k$ 求和再平均外界，(2) 的总和为
$$
   I_\pi(S_{[d,2d)};\sigma\mid S_{2d})
   +\mathbb E_\pi D\big(\pi(S_{[d,2d)}\in\cdot\mid S_{2d})
                          \,\Vert\, Q^\psi_{\rm rev}(S_{2d},\cdot)\big),
                                                                    \tag{3}
$$
$Q^\psi_{\rm rev}$ 指由 $S_{2d}$ 反向走 $d$ 步的整段律。第一项是真实条件互信息。正向同理。

## 端面和侧壁

(3) 第一项不超过 $I_\pi(S_{[d,2d]};\sigma)$。对两张端面有
$$
   I_\pi(S_{[d,2d]};(S_0,S_{3d}))
                     \le C A\log^2(2d)/d .                          \tag{4}
$$
用[全分量联合律的乘积上界](../../ising-ii/prism/joint.md#第一步投影)。为说明长宽比，取 $w=\lfloor d/256\rfloor$。把该文内区取为 $D\times[d,2d]$，各外层按最大范数距离 $j w$ 增厚，$j$ 逐次取 $1,2,4,8,16,32,64$。每层隔离面至多 $C A$ 个点，间距为 $w$ 的两个面间作线性插值，能量至多 $C A/w$。先读 $N-3$ 个投影，再读三分量的纬圈，最后只读剩余角，和[两层热迹证明](../../continuity/heat-cost.md#一不需要控制绕数的热迹上界)一样两次强度积分额外付 $\log^2(2d)$。这是对有限环面上整个内区一次使用乘积支配，故没有把不同小块的互信息直接相加。固定 $L,d$ 后取局部极限即可。比较柱上用同一取层法，仅在时间方向增厚，亦得 (4)。$w<2$ 时按切边数估计即可。

侧壁总点数 $O(Ld)$，每枚自旋任意条件边缘相对单点先验的密度有一致上下界，故其附加条件互信息至多 $C Ld$。

对 (3) 的第二项用比熵率。取
$$
 a_j=\mathbb E_\pi D\big(\pi(S_0\in\cdot\mid S_1,\ldots,S_j)
                                    \,\Vert\,Q^\psi(S_1,\cdot)\big)
                      \qquad(j\ge1).
$$
$a_j$ 随 $j$ 不减，差为条件互信息。记比较柱的平稳律为 $\pi^D$。对任意 $n$，
$$
   \sum_{j=1}^n a_j
       \le D(\pi_{[0,n]}\Vert\pi^D_{[0,n]})\le C (A+L n).
$$
左式是链式公式和时间平移性。两份有限段律均可给定各自的外界，与段内同一个自由 Gibbs 律比较。端面势付 $O(A)$，侧壁势付 $O(L n)$，于是有右式。令 $n\to\infty$ 得每个 $a_j\le C L$，代入 (3) 总共只需 $C Ld$。比较柱自身取样时 $a_j=0$。至此证明 (1)。

这个论证没有调用完整自旋两层关于实际边缘乘积的双向逐点估计。若只对一个长度 $d$ 的段切边，末步还会多付 $O(A)$，不能给 (1) 的间距增益。
