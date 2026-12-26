# 一张单位荷端表在全部活度上的极限

**研究定理，推导待复核。** 取[原 GG 连续单侧律](../current/unique.md#结论)，固定物理质量、共同配平及单位磁通，$h=h_*(t)$ 为[恒源平台半宽](../current/width.md#结论)。时间间隔 $L$ 与横坐标都用物理单位。取空间格 $(d\mathbb Z)^2$ 的互异位置 $x_j$，$j\ge1$，满足 $\max_{j\le k}|x_j|\le C\sqrt k$，例如按到原点的距离枚举。对有限集 $I\subset\mathbb N_{\ge1}$，记
$$
      S_I(L)=\left\langle
          \prod_{j\in I}\mathsf m_1(0,x_j)
                              \mathsf m_{-1}(L,x_j)\right\rangle .
$$
沿[单点乘子](../current/puncture.md#同一份原格族)，$S_\varnothing=1$。可额外给每对点乘同一个固定正数，吸收到下文活度 $z$ 内。记 $k=|I|$。

## 一张紧凑的端表

给定任意 $\eta>0$，对所有满足 $\operatorname{diam}\{x_j:j\in I\}\le C'\sqrt k$ 的表、$k\ge k_0(\eta,C')$，有
$$
    \boxed{\quad e^{-(h+\eta)kL-C_\eta k^{3/2}}
                  \le S_I(L)
                  \le C_0^k e^{-h kL}\qquad(L\ge 2d) .\quad}       \tag{1}
$$
上界对**所有**有限表成立，不要求直径界和 $k$ 大。因而在紧凑情形 $k\to\infty$，$L/\sqrt k\to\infty$ 时，
$$
      -\frac{\log S_I(L)}{kL}\to h,\qquad
                 -\frac{\partial_L\log S_I(L)}k\to h .
$$
这项同时取限只用两端互为镜像。与[单点大荷的任意速度稀释](../dilution/motion.md#任意距离序列)相比，所有点始终只用单位荷且分离，未使用大荷的逐点常数。

**证明。** 先在 $L_0=2d$ 作反射范数。把两个阵列放在同一铺分的 $d$ 盒中心，[原格棋盘 (3)](../bound/chess.md#带实面源的棋盘)与[单胞界 (3)](../bound/sandwich.md#一个格板的反复拼接)给 $S_I(L_0)\le C^k$，每个固定表先去格距，质量为负时按质量序上推。再有
$$
               S_I(L)=\int e^{-(L-L_0) E}\,d\nu_I(E),
                    \qquad E\ge m_k\ge kh ,
$$
由[纯点词正谱](../current/visible.md#点词与谱底)。用 $kh$ 作下界即得 (1) 右端。

固定 $T>4$，令 $L_T$ 为 $T\sqrt k$ 取最近的 $d$ 倍数。给定任意一列紧凑端表，平移及再抽取使 $k^{-1}\sum_{j\in I}\delta_{x_j/\sqrt k}\Rightarrow\mu$。$\mu$ 是支在固定方形中的概率，面积增长常数仅依赖格距。由[给定宏观散度的费用 (1)](../current/transport.md#结论)，
$$
       -k^{-3/2}\log S_I(L_T)
                     \longrightarrow D_t(\delta_0\otimes\mu-
                                                  \delta_T\otimes\mu).
$$
右侧至多 $(h+\eta/4)T+C_\eta'$，常数与 $\mu,T$ 无关。确实选固定大方形 $B$，$|B| A(t,e_0/|B|)\le h+\eta/4$。在中段 $[1,T-1]$ 以 $e_0/|B|$ 直连 $B$ 的均匀概率，首尾各加一份[有界散度解](../insertion/frost.md#两种散度解)，把均匀概率接回相应的 $\mu$。两份修正的支持和上界只依赖固定几何，故总费用除直连项外有统一上界。$T$ 可取足够大使修正互不重叠。这里只用 $A$ 在有界集上有界，不要求 $h>0$。

选定这样的 $T$，再增大使 $C_\eta'/T<\eta/8$。由反证再抽，上述估计给全部充分大的 $k$ 及所述端表共同下界
$$
                 S_I(L_T)\ge e^{-(h+\eta/2)T k^{3/2}} .
$$
$E>(h+\eta)k$ 的谱对这个值的贡献至多 $C^k e^{-(L_T-L_0)(h+\eta)k}$。故 $\nu_I([0,(h+\eta)k])\ge e^{-C_\eta k^{3/2}}$，给 (1) 左端。任意速度的斜率用 $-\log S_I(L)$ 的凹性在 $L/2,L,2L$ 取割线即可。

## 一份固定的整函数

给 $\lambda>0$，取固定几何衰减权，定义
$$
      Z_L(z)=\sum_{I\ {\rm 有限}} S_I(L)
                    \prod_{j\in I}(z e^{-\lambda j})
                   =\sum_{k\ge0}a_k(L)z^k .
$$
这份活度在两端同时选相同子集，每一对只计一次。不要求一份真空概率上已经定义了单极点场乘积。它是零阶整函数，全部系数严格正。对所有实 $u$，
$$
  \boxed{\qquad
       \lim_{L\to\infty}L^{-2}\log Z_L(e^{u L})
                      =\frac{(u-h)_+^2}{2\lambda}.
       \qquad}                                                      \tag{2}
$$
并且每个固定 $k\ge1$ 有
$$
                      \lim_{L\to\infty} -L^{-1}\log a_k(L)=m_k .
                                                                    \tag{3}
$$
因此同一份单位荷数据的线性系数按 $m_1$ 衰减，而活动总量的宏观起点是 $h$。将两端的每个外荷都提高为某个固定正整数 $b$ 时，(1)–(3) 仍成立，把 $h,m_k$ 换作 $bh,m_{kb}$ 即可。只须在上述散度解和直连中相应乘 $b$。

**证明。** 有
$$
  \begin{aligned}
      a_k(L)&\le C_0^k e^{-hkL}
             e^{-\lambda k(k+1)/2}
                  \prod_{j=1}^k(1-e^{-\lambda j})^{-1},\\
      a_k(L)&\ge e^{-(h+\eta)k L-C_\eta k^{3/2}}
                                e^{-\lambda k(k+1)/2}\quad(k\ge k_0).
  \end{aligned}
$$
第一行把各位置的有序编号减去 $1,\ldots,k$，以相邻的非负间距求几何级数；乘积有共同有限上界。第二行只取前 $k$ 处。第一行保证整性及
$$
                  \log Z_L(r)\le C_\lambda(1+\log_+^2(r e^{-hL}))
                                            \qquad(r>0).           \tag{4}
$$
在 (2) 中配方并求离散高斯和得精确上界，反向在 $u>h+\eta$ 取 $k$ 最接近 $(u-h-\eta)L/\lambda$，最后送 $\eta$ 趋零。其余 $u$ 用空表。对于固定的 $k$，第一行的指数改为 $-m_k(L-L_0)$ 并使用 $C^k$ 即可，反向只用前 $k$ 处及[全部纯点词看见谱底](../current/visible.md#点词与谱底)，给 (3)。

在正活度 $e^{uL}$ 下以这些项归一得到的 $k/L$，有速度 $L^2$ 的好大偏差，率为
$$
       \frac{(u-h)_+^2}{2\lambda}
                      -(u-h)x+\frac\lambda2 x^2\quad(x\ge0),
$$
其余为无穷。由相同上下界对任意 $k/L\to x>0$ 取对数即得，$x=0$ 下界取空表，高斯尾保证指数紧。特别 $k/L$ 趋于 $(u-h)_+/\lambda$，含全部固定阶矩。式 (2) 的右端不是三维原恒源压强，二次形状来自另加的几何权。

## 沿热方向读增量

允许将 $t$ 改为同一齐次轴上的任一单侧值。实 $z>0$ 时 $Z_L(z)$ 关于质量不减，因每份选定子集的真空分母下点配分都按质量不减。故对任意有界实质量区间，采用一致侧别的单调版本，有
$$
       L^{-2} d_t\log Z_L(e^{uL})
                \longrightarrow
                 d_t\frac{(u-h_*(t))_+^2}{2\lambda}
$$
于开区间的分布和正测度意义。逐点收敛及两端的上界保证局部一范数收敛，再取分布导数即可。相同的 $L^{-1} d_t\log a_k(L)$ 给 $-d_t m_k$。这里 $k$ 固定，导数指单调函数的 Stieltjes 测度，不在热折点擅自取两端中的某个普通导数。
