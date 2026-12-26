# 一次齐次正场的横向质量增量已给零场可见质量等号

**研究推导，待复核。** 三维最近邻自由 XY，$0<b_R<\beta_\chi$。设
$$
   G(x)=E_{b_R}[s_0\cdot s_x],\quad
   g(n)=G(ne_1),\quad m=m_{\rm ax}(b_R),\quad 0<c_0\le Rm\le C_0 ,
   \qquad v_R^2=X_R/R^3,\quad X_R=\sum_{Q_R}G_{\beta_\chi}.
$$
齐次纵场 $h$ 按 $h\sum X_x$ 进入 Gibbs 指数，$X=\cos\theta$，$Y=\sin\theta$。$m_T(b_R,h)$ 取横向核 $K_h(x)=E_{b_R,h}Y_0Y_x$ 的原格轴向质量。**无需柱曲率、磁尺度律、热单位或柱内谱条件。**

若某个固定 $H>0$ 有
$$
   \boxed{\quad
       h=H/(R^3v_R),\qquad
       \liminf_R R\,[m_T(b_R,h)-m]>0 ,
   \quad}                                                           \tag{1}
$$
则存在 $c,C>0$，对全部充分大的 $R$ 和每个 $n\ge R$，
$$
              \boxed{\quad
                  g(n)\ge c\,v_R^2 (1+n/R)^{-C}\,e^{-mn}.
                     \quad}                                         \tag{2}
$$
沿任何 $Rm\to\mu>0$ 的磁收敛列，单磁场分离二点非零，且**可见磁质量 $M=\mu$**。若另有临界标准柱曲率上盖，极限在 $\mu$ 有[正原子](../mass/fixed.md)，式 (2) 本身未给单颗原格原子的同阶下界。本页把[正场增量检验 (5)](../mass/screen.md#固定磁质量调温)从分离非零推进到谱底等号。

反之，若某收敛列有 $M>\mu$，或分离磁场为零，则同列上
$$
                    Rm_T(b_R,H/(R^3v_R))\longrightarrow\mu
                      \qquad(0\le H<\infty)
$$
且在 $H$ 的紧段上一致。这里既未证明真实 XY 必有 (1)，也未假定有隙的横向质量能直接从热磁场读出。

## 两座去场盒

以下固定 $b_R,R,h$。在齐次正场中放置两座去场盒 $Q_n(x),Q_n(y)$，中心分离为 $y-x=(2n+d)e_1$，$d\ge2$。即盒内场全部撤去，盒外场仍为 $h$，原键不动。记这张图上两中心的横向核为 $K^\circ(d)$，另记
$$
      U_x=\exp\left(-h\sum_{i\in Q_n(x)}X_i\right),\qquad
      D(d)=\frac{E_h[U_xU_y]}{E_h U_x\, E_h U_y}.
$$
下标 $h$ 指**齐次**正场。由[纵向协方差及横向比较](../../../ising-to-o-n/work/lee/response.md#正场与分离源)，在任意非负场表下
$$
              0\le \operatorname{Cov}(X_i,X_j)
                       \le E Y_iY_j\le G(i-j)/2 .
$$
在两盒内分别从 $h$ 积分到零，得到
$$
     0\le\log D(d)
        \le \tfrac12 h^2\sum_{i\in Q_n(x),\,j\in Q_n(y)}G(i-j)
        \le C H^2(n/R)^3 e^{-md}.                                  \tag{3}
$$
最后用[真实层尾和磁化率 (1)](../mass/limit.md#同一格距和磁单位)，$\sum_{|z|_\infty\ge d}G(z)\le 6e^{-md}\chi$ 且 $\chi\le C X_R$。两项积分可在有限自由图做完再送耗尽，盒大小此时固定。

对齐次正场中读数 $Y_x U_x/E_h U_x$ 用[奇局部量的精确谱界 (2)](../../../ising-to-o-n/work/xy-cft/pole/field.md#奇局部量的精确谱界)，在自己的镜像上再加 $\ell$ 步间隙。平移原点使左盒靠近镜面的边界在第一坐标 $-1$，其镜像间隙初值为二，随后可加任意步数。于是
$$
       D(d+\ell) K^\circ(d+\ell)
               \le e^{-\ell m_T(b_R,h)}D(d) K^\circ(d) .
                                                                    \tag{4}
$$
特别这里的反射读数可以依赖 $n$，没有估计它在正场下的普通平方范数。只在已有正隙 $d$ 处比较两次读数。

在去场图用[横向核的双边上盖和 Ward 行和 (1)](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)，以 $M_x,M_y$ 表该图的两处纵向磁化，有
$$
       g(2n+d)-M_x M_y\le 2 K^\circ(d)\le g(2n+d).
$$
由场支撑、横向核被 $G/2$ 支配、[坐标压缩](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)及轴谱上端 $e^{-m}$，
$$
         M_x\le \tfrac h2\sum_{|z|_\infty>n}G(z)
              \le C h\sum_{k>n} k^2 g(k)
              \le C h R n^2 g(n),
$$
因为 $n\ge R$、$Rm\ge c_0$。$M_y$ 同理。合并 (3)–(4)，记 $t=n/R$，对所有整数 $\ell\ge1$ 得到
$$
 \boxed{\quad
   \frac{g(2n+d+\ell)}{g(2n)}
     \le \exp\!\left(C H^2 t^3 e^{-md}-\ell m_T\right)
            +C H^2 t^4\,\frac{g(n)^2}{v_R^2 g(2n)} .
       \quad}                                                       \tag{5}
$$
两座盒在每次比较中始终不动形状。用去场后的磁化乘积支付误差，恰好留下[双流中点概率](../mass/midpoint.md#一个判据和定量的余项)。

## 只在轴向斜率已经足够小时用 (5)

取 $\eta>0$，使充分大 $R$ 有 $R m_T\ge Rm+2\eta$。对 $n=2^jR$ 写
$$
  b_j=\log(v_R^2/g(n)),\qquad
  q_j=2^{-j}(b_{j+1}-b_j),\qquad
  w_j=2 b_j-b_{j+1}.
$$
轴谱对数凸给 $q_j\downarrow Rm$。若 $q_j\le Rm+\eta$，则
$$
         \frac{g(2n+d+\ell)}{g(2n)}
                        \ge e^{-q_j(d+\ell)/R}.
$$
取 $d=\lceil C_1 R\log(2t)\rceil$，再取 $\ell=\lceil C_2 R\log(2t)\rceil$。先选 $C_1$ 使 (5) 第一项指数中的正项至多一，再选 $C_2$ 使
$$
                \eta\ell/R\ge 1+\log 2+(C_0+\eta)d/R .
$$
于是 (5) 第一项至多左侧下界的一半，第二项必须补足。故有统一的
$$
                 q_j\le Rm+\eta\quad\Longrightarrow\quad
                           w_j\le C(1+j).                            \tag{6}
$$
这是逐格距、任意晚的 $j$ 上的估计。此时尚不知道斜率何时变小。

## 回溯到固定倍数

由[正场增量检验 (5)–(6)](../mass/screen.md#固定磁质量调温)，(1) 已给出每份磁聚点分离非零。故 $g(R),g(2R)\asymp v_R^2$，若否则取反例子列用[分离二点判据](../mass/limit.md#一个二阶矩与一个层谱检验)即矛盾。于是 $q_0$ 有统一上界，$w_0$ 有统一下界。

令 $J$ 为 $q_j\le Rm+\eta$ 的最小指标，每个格距上有限。恒等式
$$
            w_j-w_{j-1}=2^j(q_{j-1}-q_j)\qquad (j\ge1)
$$
给 $w_j$ 非减。若 $J\ge1$，由 (6)
$$
  \eta<q_{J-1}-Rm
       =\sum_{j\ge J}2^{-j}(w_j-w_{j-1})
       \le\sum_{j\ge J}2^{-j}\big[C(1+j)-w_0\big]
       \le C'(1+J)2^{-J}.
$$
所以 $J$ 一致有界。对每个 $j\ge J$ 同样求和，得到 $q_j-Rm\le C(1+j)2^{-j}$，继而
$$
             b_j-2^j Rm=w_j+2^j(q_j-Rm)\le C(1+j).
$$
较小的 $j$ 由 $b_0,q_0$ 有界补齐。两个二进端点之间，$-\log g(n)-mn$ 在整步上不减，按后一个端点的上界即有 (2)。

因此由[质量偏差的精确式 (1)](../mass/midpoint.md#一个判据和定量的余项)，任一收敛列上 $M-\mu=0$。反过来若 (1) 的左侧增量有正上极限，在相应子列就有相同的结论；由正场横向质量的单调性得开头的反向陈述。
