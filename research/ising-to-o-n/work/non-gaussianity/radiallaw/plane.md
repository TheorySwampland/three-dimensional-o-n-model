# 在同一张真实镜面上同时读几枚缩窗

**研究推导，待复核。** 沿用[横向余项](transverse.md)的设定。空间按 $s$ 除，镜面记为 $\Pi$，镜射 $\vartheta$。同一开侧取有限多个固定位置 $x_i$，到镜面均有正距离，每个位置可取不同的内尺度 $r_i\ll s$ 和非负紧支概率母窗，满足该页条件。$M_i,D_i,V_i,b_i$ 用该处对应的单位，所有普通预测以 $g_s$ 作外单位，二荷以 $b_s$ 作外单位，故
$$
  \mathbb E[M_i^a M_j^b]=\mathbf1_{a=b}G(x_i-\vartheta x_j),
            \qquad G(x)=|x|^{-1}.
$$
对距镜面不等于一的点，原证明只须把 $d$ 改为 $d_i=G(x_i-\vartheta x_i)$。取联合极限，$\mathcal H$ 为镜面上全部线性磁窗生成的极限高斯信息，可只用一份可数稠密族并加入各个 $M_i$，因为 Poisson 核给出它们的二阶逼近。

## 结论

有一份确定实半正定矩阵 $\Delta=(\delta_{ij})$，使
$$
   \boxed{\qquad
      \mathbb E[V_i\mid\mathcal H]=0,\qquad
      \mathbb E[V_i V_j^{\mathsf T}\mid\mathcal H]=\delta_{ij}I_N .
            \qquad}                                                 \tag{1}
$$
这里 $\delta_{ij}$ 指待定的余项核。写 $M_{i,+}=(M_i^1+\mathrm i M_i^2)/\sqrt2$，$D_{i,+}$ 为[同一复二荷分量](transverse.md#纵向虚源的最高项)。有
$$
 \begin{aligned}
 \mathbb E[D_{i,+}\overline D_{j,+}\mid\mathcal H]
        &= b_i b_j M_{i,+}^2\overline M_{j,+}^{\,2}
                              +4\delta_{ij} M_{i,+}\overline M_{j,+},\\
 \mathbb E[D_{i,+}D_{j,+}\mid\mathcal H]
        &= b_i b_j M_{i,+}^2 M_{j,+}^2 .
 \end{aligned}                                                       \tag{2}
$$
取均值，第一式给
$$
  \boxed{\quad
     \frac{\langle z_{p_i}^{\,2}\bar z_{\vartheta p_j}^{\,2}\rangle}
                      {(b_s/b_{r_i})(b_s/b_{r_j})}
     \longrightarrow
     2 b_i b_j G(x_i-\vartheta x_j)^2
                    +4\delta_{ij} G(x_i-\vartheta x_j) .
      \quad}                                                        \tag{3}
$$
$p_i$ 是中心放到 $s x_i$ 的内磁窗。系数 $b_i$ 始终指[收缩三点 (1)](contract.md#结论)的常数的一半，不是二荷轴值 $b_{r_i}$。

## 多个磁窗的次数

先取有限个空间窗，按各色共用的磁内积正交化，写为独立标准高斯向量表 $U$，允许加入位置 $x_i$ 的普通预测。每组 $U$ 可先用紧支光滑窗再用二阶极限。由[小窗物理插入式 (3)](hit.md#原图物理插入式)及其[镜面应用](align.md#条件矩阵的方向)，
$$
           \mathbb E[D_i\mid U]=b_i\operatorname{tf}(M_iM_i^{\mathsf T})
                       \qquad(M_i\text{ 在 }U\text{ 的张成中}).
$$
所用平面窗可用三维薄窗逼近，线性共同极限由普通二点及高斯矩收敛给出。原插入式中的测试若在镜面上很宽，也只需一座与 $x_i$ 留有间隙且含这些支撑的直角盒。

又由[两侧胶合](transverse.md#两侧胶合的有限磁阶)，$\mathbb E[D_i\otimes D_j\mid U]$ 为次数至多四的多项式。两枚标签改成镜面一边的 $p_i$ 和另一边的 $\vartheta p_j$ 即可。对多枚非负平面窗分别给以实纵轴大于虚横轴模的源向量，先沿任一这种方向用原来的单变量论证，在开锥上极化即得。带号窗写成非负窗之差。传到 $U$ 时用[预测高矩](patch.md#结论)及高斯指数控制源误差。

令
$$
      Y_i=D_i-b_i\operatorname{tf}(M_i M_i^{\mathsf T})
                     =L_{M_i}V_i,\qquad
      L_x v=\operatorname{tf}(xv^{\mathsf T}+vx^{\mathsf T}).
$$
于是 $\mathbb E[V_i\mid U]=0$，$\mathbb E[Y_i\otimes Y_j\mid U]$ 是同样次数的多项式。这里 $i=j$ 也要用两侧各自独立的胶合，正是同一个 $D_i$ 的预测平方。

## 单个位置上的全部窗

固定 $i$，把 $U$ 写成 $x=M_i$ 与一列独立标准高斯向量 $w_1,\ldots,w_l$。记
$$
         P(x,w)=\mathbb E[Y_i\otimes Y_i\mid U].
$$
它是偶的半正定多项式。对任一固定轴向量 $e$ 及任意实标量 $t_0,t_1,\ldots,t_l$，以下齐次四次项为零，
$$
                  P^{[4]}(t_0 e,t_1e,\ldots,t_l e)=0 .             \tag{4}
$$
先取 $|e|=1$，$t_0\ne0$。用纵轴 $e$ 和任意垂直单位轴 $e'$，在[纵向 Rayleigh 式 (6)](transverse.md#纵向虚源的最高项)上取使 $U$ 的高斯平移为 $(t_0e,t_1e,\ldots,t_l e)$ 的纵向源，可以带号；每个带号系数只需在虚轴上作独立的边界特化。$11,12,21$ 项全部由磁场的条件均值确定，最高次仍为高斯的 $t_0^2/2$ 和 $b_i t_0^3/(2\sqrt2)$。$22$ 最高次中，扣除 $b_i^2 t_0^4/4$ 后只剩 $P^{[4]}$ 在 $Y_i(u)=u^{\mathsf T}Y_i u$ 的模平方上所给的值，$u=(e+\mathrm i e')/\sqrt2$。该值因六次项的符号至多零，也因半正定性至少零。随 $e'$ 变化，这些线性式张成无迹对称矩阵的对偶，故 (4) 成立。其余取值用连续性。

对固定 $(x,w)$，沿 $x$ 的任意方向趋向零，像空间的交为零，故 $P(0,w)=0$。固定读数的二次型非负，因而在 $x=0$ 的一阶导数也为零。于是 $P$ 的每一项含至少两次 $x$。结合 (4)，下列更精确的结论成立，
$$
              P(x,w)=P_0(x)+P_{2,2}(x,w),
$$
其中第二项分别在 $x,w$ 齐次二次；它半正定，并在所有 $w_j$ 都与 $x$ 平行时取零。确实纯 $x$ 的四次项由 (4) 消去，四次部分本身为半正定，故在 $w=0$ 处的一阶导数为零，三次 $x$ 一次 $w$ 的项消失。偶性消去奇数总次数。

为去掉 $P_{2,2}$，用一个初等多项式事实。若 $A(x)$ 是对 $x$ 齐次二次的实对称矩阵多项式，值域包含于 $\operatorname{im} L_x$，则
$$
               A(x)=L_x C L_x^{\mathsf T}
$$
其中 $C$ 与 $x$ 无关。确实复化后对每个 $x\ne0$，$L_x$ 仍单射。若 $xv^{\mathsf T}+vx^{\mathsf T}$ 是单位阵的倍数，它的秩至多二而 $N\ge3$，所以只能为零，逐坐标检验得 $v=0$。在任一满秩小行列式不为零之处，取相应左逆 $H_x$。$H_x A H_x^{\mathsf T}$ 给出 $C$ 作为有理函数。各小行列式所得表示在有交处一致，因为实点上的矩阵恒等式在去掉分母后是多项式恒等式。任一分量的既约分母必须整除每个满秩小行列式的平方。如果非常数，则在某个非零复点为零，使所有满秩小行列式在那里为零，矛盾。因此所得函数是零次齐次多项式，即常数。

固定 $w$，$P_{2,2}(x,w)$ 满足这一事实，因为对 $x\ne0$，投影到 $\operatorname{im} L_x$ 的限制也可对 $w$ 取齐次部分。故
$$
           P_{2,2}(x,w)=L_x C(w)L_x^{\mathsf T}.
$$
$C(w)$ 半正定且是 $w$ 的二次型。当仅一个 $w_j$ 非零时，取 $x=w_j$，由 (4) 得 $C(w)=0$。每个标量的半正定二次型在全部单分量子空间上为零，只能恒为零。因此 $P$ 不依赖 $w$。按[横向余项 (1)](transverse.md#结论)可知 $\mathbb E[V_iV_i^{\mathsf T}\mid U]=\delta_{ii} I_N$。

## 两个位置

现在固定 $i,j$，$U$ 同时读出 $M_i,M_j$。条件 Cauchy 给
$$
        C_{ij}(U)=\mathbb E[V_iV_j^{\mathsf T}\mid U],
        \qquad \|C_{ij}(U)\|_{\rm op}\le\sqrt{\delta_{ii}\delta_{jj}} .
$$
故多项式 $\mathbb E[Y_i\otimes Y_j\mid U]$ 的范数至多常数乘 $|M_i||M_j|$，由全支撑知上界处处成立。当 $x_i\ne x_j$ 时，两个 Poisson 预测线性无关，可取 $M_i,M_j$ 为两份独立的坐标变量，虽其高斯律一般相关。确实相应平面 Fourier 乘子形如 $e^{-a|p|+\mathrm i p\cdot b}$，不同点的乘子不成比例。所以上界使该多项式对 $M_i,M_j$ 各为一次齐次，且不依赖其余坐标变量。它等于
$$
                 L_{M_i} C_{ij}(U) L_{M_j}^{\mathsf T}.
$$
固定 $M_j\ne0$，对 $M_i$ 取局部左逆，应用上节每个满秩小行列式上都正则的有理函数论证，只需针对一边即可，故 $C_{ij}$ 不依赖 $M_i$。对 $M_j$ 同理。若两位置相同则 $M_i=M_j$，用同一个变量在两边取左逆，同样得到常数；该步并不需要非对角矩阵块本身对称。正交群不变性使常数为 $\delta_{ij}I_N$，全部块拼成协方差矩阵，$\Delta$ 半正定。

用包含各普通预测的有限高斯窗表递增到 $\mathcal H$，条件期望收敛得 (1)。最后对两端的复二荷分量展开 (1)，给出 (2)。普通磁预测的跨面协方差和镜面胶合即给 (3)。
