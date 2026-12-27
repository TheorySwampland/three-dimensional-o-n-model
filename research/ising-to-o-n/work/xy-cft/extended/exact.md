# 完整传递表的无散平移只留两端尾

**原格研究推导，待复核。** 接[真实两壳交换](commutator.md)和[精确对偶行](dual.md)。固定三维临界自由 XY 的任意不动磁聚点 $P$，任取有限上端 $L\ge3$，用至 $L+1$ 的真实传递表。以
$$
     m_I(t)=\min(t^\xi,t-l,u-t),\qquad
     \omega_j=e^{-\lambda m_I(t_j)}
$$
记访问段 $I=[l,u]$ 的尾。$\lambda>0$ 可以在 $B$ 之后、$\nu$ 之前固定，取 $B^\lambda<2^{1/8}$，$0<\nu<\lambda/8$。在反例列上可直接先令 $\nu$ 更小。$h_j=\zeta_{R_j}$ 的任何正幂均小于 $\omega_j$ 的任意固定正幂。

## 结论

在 $R_j$ 单位，取单位向量 $e_i$、光滑紧支无散场 $v_s$，它在 $s$ 倍原点立方体上为 $e_i$，在两倍体外为零。取该场为 $v_s=\operatorname{curl}(\chi_s(e_i\times y)/2)$，$\chi_s$ 为相应立方截断。置
$$
  \mathfrak p_{s,j}=R_j^{-3}\sum_x
            \partial_a(v_s)_b(x/R_j)\,\mathcal T^{(j)}_{ab}(x),
  \qquad \mathscr E_{s,j} X=\partial_i^{[R_j]}X-\mathfrak p_{s,j}X .
$$
对 $0\le d\le L$，有
$$
   \boxed{\qquad
         m_{100s R_j}(\mathscr E_{s,j} W_j^d)\le C_s\omega_j .
          \qquad}                                                   \tag{1}
$$
对任意固定正紧段的 $s$，离端点预留固定多步，取常数一致。这里即使普通二阶矩任意大也不出现一次速度的损失。关键在于平移壳采用**无散**速度。若直接用 $\chi_s e_i$，只能按[一次速度误差](band.md#结论)估计。

## 避开两个孔的无散交换

以下距离均是固定几何。改变 $s$ 时，两个矢势之差就在两壳扫过的区域，远离原点。分成足够小的有限片，逐片在自己的小壁用[整壁旋度 (1)](curl.md#结论)，再切出原点及这些小壁的四倍盒，得
$$
     (\mathfrak p_{s,j}-\mathfrak p_{r,j})X
                         = O(h_j^\epsilon)\,m_{c R_j}(X)            \tag{2}
$$
于更远壁的 $m$，$c$ 取足够小使四倍盒在两壳内，或在最内壳半径至多 $1/8$ 处选取。本文 $O(h_j^\epsilon)$ 中的正指数可以缩小。各壳的网距也可同时改动固定倍率，仍按[网距比较 (3)](../copy/stress.md#逐尺度的自由壁界)估计。

取 $\rho\ll s\ll S_0$，$D_s$ 为伸缩壳。对 $W=W_j^d$，
$$
            D_s\mathscr E_{\rho,j} W
                 =\mathscr E_{S_0,j}(D_s W)+O(h_j^\epsilon)
                                                                    \tag{3}
$$
在充分大的固定壁成立。为证，在 $D_s$ 的任一格点 $x$ 上另取半径 $c' s$ 的无散平移壳，记 $\mathfrak p_x$。由[真格平移 (2)](translation.md#结论)在这枚应力 $T(x)$ 上有
$$
              \mathfrak p_x T(x)=\partial_i^{[R_j]}T(x)
                                       +O(h_j^\epsilon)
$$
于其附近固定余量的壁。式中 $v$ 的具体形状可先按该页取，再用 (2) 换成此处的选择，二者只需在共同小邻域用同一线性矢势。此处在 $T$ 上有固定阶格差的自由粗矩。又
$$
    (\mathfrak p_{S_0,j}-\mathfrak p_{\rho,j}-\mathfrak p_x)T(x) W
                                  =O(h_j^\epsilon)
$$
在外壁成立。差的矢势在原点附近为零，在 $x$ 附近为常向量 $e_i\times(x/R_j)/2$。可在 $x$ 的小球中减去一份截断线性函数的梯度，使矢势在两处同时为零且不改旋度。再用 (2) 的有限片证明。这一步是把两处刚性移动合成一次移动的全部误差。

令 $K(x/R_j)$ 为 $D_s$ 的张量系数，求和得
$$
    D_s\mathfrak p_{\rho,j} W
       = \mathfrak p_{S_0,j}D_s W-
                   R_j^{-3}\sum_x K(x/R_j):\partial_i^{[R_j]}T(x)\, W
                       +O(h_j^\epsilon).
$$
最后一份求和正是 $(\partial_i^{[R_j]}D_s) W$。而
$\partial_i^{[R_j]}(D_s W)=D_s\partial_i^{[R_j]}W+
(\partial_i^{[R_j]} D_s)W+O(1/R_j)$，由一格移位、壳系数光滑及[双方在正距的格差上盖](band.md#结论)。相减得 (3)。此处没有将真实散度单独按速度上盖处理。

## 平移误差的下一层对偶

固定 $S_0=16$，取 $B$ 远大于 $100 S_0$，$d+1$ 若无谱可先略过。对支在 $Q_{R_j/8}$ 的原格读数，写
$$
                 F_j^d(X)
                    =B^{d+1}\ell_{j+1}^{d+1}
                                      (\mathscr E_{S_0,j} X) .
$$
泛函先取其所在壁上的预测。其范数由 $C_B(m_{R_j}(X)+m_{R_j}(\partial_i^{[R_j]}X))$ 上盖。由 (2) 及[准确行 (2)](dual.md#左右两张表精确相容)有
$$
         F_{j+1}^d(B^d X)=T_{j+1}^{d+1} F_j^d(X)
                                   +O(h_j^\epsilon)m_{R_j}(X).
                                                                    \tag{4}
$$
确实位置差分恰多一次 $B$，后一份平移壳移到前一单位也多一次 $B$。两份壳的半径为 $S_0 B,S_0$，都可在 $R_{j+2}$ 壁读。将误差换成一致上盖时，只在原单位切出 $X$ 的四倍盒。

取所有 $0\le h\le L$ 和所有内部步数，令
$$
    b_{h,j}= m_{R_{j+1}}(\mathscr E_{S_0,j} W_j^h) .
$$
可少用固定的两端步数，且以下所有能级保留同一段。假设存在趋于 $P$ 的反例段，取 $b_{d,j}/\omega_j$ 的最大值趋于无穷，记 $c_j=b_{d,j}$。有
$$
                 b_{h,j+k}\le B^{\lambda |k|}c_j,
                  \qquad c_j/\omega_j\to\infty.                   \tag{5}
$$
时刻离两端趋于无穷，因为 $b_{h,j}$ 一致有界。

若一份支在 $Q_{R_j/8}$ 的 $Z_j$ 满足
$$
          m_{R_j}(Z_j)\to0,\qquad
            \sup m_{R_j}(\partial_i^{[R_j]} Z_j)<\infty ,
$$
则在这个最大点有
$$
                       F_j^d(Z_j)=o(c_j).                          \tag{6}
$$
这比由小的 $m$ 推出热向量导数小更强，因为 $c_j$ 可以比 $m_{R_j}(Z_j)$ 小很多。

先从 $Z_j$ 减去[至 $d$ 的整张表](dual.md#先去掉不超过指定能量的全部列)，系数 $o(1)$，由 (5) 其在 $F_j^d$ 上的贡献为 $o(c_j)$。剩余 $H_j$ 同样满足两项上盖。在[高带的原读数传递 (4)](dual.md#先去掉不超过指定能量的全部列)中走到右端，取步数 $N$ 到离右端固定步之前。由 (4) 的逆向递推和 (5)，
$$
 \begin{aligned}
   |F_j^d(H_j)|\le{}&
        C_B(B^\nu 2^{-4})^N\\
        &+ C_B m_{R_j}(H_j)
         \sum_{k=0}^{N-1}(B^\nu 2^{-6})^k
                   \big(B^{\lambda(k+1)}c_j+h_{j+k}^\epsilon\big).
 \end{aligned}
$$
第一项是最终原读数及其一次差分的界。每步减掉的低列系数至多 $C_B 2^{-6k}m_{R_j}(H_j)$，在本步下一层的行中只付 $C_B b_{h,j+k+1}$。末项的 $h_{j+k}^\epsilon\le h_j^\epsilon$。由 $N b\ge\min(t_j-l,u-t_j)-O(b)$ 及 $\lambda$ 的选取，第一项至多 $C_B\omega_j$。这证明 (6)。

## 一次伸缩给出矛盾

仍在 (5) 所选点，记 $d$ 为固定的反例能量，取一列及一列分量同时作超滤。按[完整带的平移误差](band.md#平移误差)中的全部尺度证明，对 $Z_j'=\mathscr E_{S_0,j} W_j^d$ 用 (2) 得相邻式
$$
   Z_{j+1}' T_j^d=B^{d+1} Z_j'+O(h_j^\epsilon)
                  \qquad\text{在 }m_{R_{j+2}}\text{ 中}.
$$
除以 $c_j$ 后，固定步数的误差趋零。由 (5) 及[完整径向展开](../pairball/radial.md#结论)逐层伸缩，只留 $[d+1-\lambda,d+1+\lambda]$，可预取 $\lambda$ 更小使其中至多有 $d+1$。由[大幂传递的非零性](commutator.md#带一次余项的两种缩放)得到一份非零的能量 $d+1$ 的点行 $w$，在半径 $B$ 壁给其全壁读法。若该层无谱已矛盾。按[精确行的极限](dual.md#左右两张表精确相容)，
$$
                          F_j^d(W_j^d)/c_j\longrightarrow w .
$$
在任意预设的更小固定壁上，亦可用 $\rho$ 足够小的 $\mathscr E_{\rho,j}W_j^d/c_j$ 读出同一份点行。确实先后退固定多步，使当时的 $S_0$ 壳在目标壁的充分小固定比例以内，然后用 (2) 及相邻式。所有换网误差先固定倍数再除以 $c_j$。

取固定 $s<10^{-3}$，$\rho$ 再小充分多。$Z_j=(D_s^{(j)}-d) W_j^d$ 满足 (6) 的条件。支撑在 $Q_{R_j/8}$，未微分的费用由[伸缩通量 (2)](band.md#结论)及 $M_j^d\to0$ 趋零，微分一阶落到壳的系数或 $W_j^d$ 上均在正距的 $m$ 中有界。因而 (3) 给
$$
        \frac{B^{d+1}}{c_j}\ell_{j+1}^{d+1}
            \big(D_s^{(j)}\mathscr E_{\rho,j} W_j^d\big)
                       =d\, F_j^d(W_j^d)/c_j+o(1).
$$
左侧把内行换成 $w$，壳取物理极限，按[所有有限带的伸缩作用](commutator.md#四次误差还得是三次)给 $(d+1)w$，右侧给 $d w$。这与非零性矛盾。由 (2) 改变壳半径，先后退固定步数即得任意 (1) 的固定正距壁。反例列证明同时给出固定小邻域及足够晚门槛。有限层中各自的基若再按一致有界矩阵作换基，(1) 直接按线性保留。
