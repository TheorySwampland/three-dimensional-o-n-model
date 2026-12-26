# 远距离热预测的温度平方积分与例外集

**条件定理，研究推导待复核。** 用[全段响应](regularity.md)的无磁假设。$b_R(t)=\beta_\chi-t/T_R$，$0\le t\le L$，$T_R=R^3p_R$，$h_b(l)$ 为[实际单键预测](actual.md#当温热标)。取 $1<\alpha<\min(2\gamma_*,3/2)$，$y=3-\alpha$，$\vartheta=\alpha/y>1/2$。以下 $s$ 取 $1,2,4,\ldots$。置
$$
                  H_R(s,t)=h_{b_R(t)}(sR)/p_R .
$$
对任一子区间 $I\subset[0,L]$，充分大的 $R$ 一致有
$$
              \boxed{\qquad
            \int_I\sum_s s^3 H_R(s,t)^2\,dt
                                      \le C_L |I|^\vartheta .
                 \qquad}                                           \tag{1}
$$
进一步，取[当温分离热核](actual.md#在热态识别分离能量)共同收敛的格距列，定义
$$
                 H(s,t)=\limsup_{R\to\infty} H_R(s,t)
$$
沿这一列取上极限。(1) 对 $H$ 仍成立。特别在几乎每个剂量上 $\sum_s s^3H(s,t)^2<\infty$。对任意 $\alpha\le d\le 3/2$，
$$
        \boxed{\qquad
          \mathcal H^{d/(3-d)}
               \left(\left\{t\in[0,L]:
                 \limsup_{s\to\infty}s^d H(s,t)>0\right\}\right)=0 .
             \qquad}                                                \tag{2}
$$
$\mathcal H^\sigma$ 是一维参数轴上的 $\sigma$ 维 Hausdorff 测度。$d<\alpha$ 时该集合已由[当温向外的单标幂](length.md#自由外壁和接线外壁)排空。这里的热预测是规范化前的原格量，结论也适用于整段质量尚未证明为正的情形。

## 远热核按环带分解

记 $C_b(e,f)=\operatorname{Cov}_b(E_e,E_f)$，$E_e=\cos\nabla_e\theta$，取 $e=(0,e_1)$。定义
$$
       D_R(s,t)=\frac1{R^3p_R^2}
                \sum_{2sR\le |w_f-w_e|_\infty<4sR} C_{b_R(t)}(e,f)
                                     \ \ge\ 0 .
$$
$w_f$ 为键中点，所有方向都计。对于 $t>0$，由真实压强微分，
$$
        P_R''(t)=\frac{3}{R^3p_R^2}\sum_f C_b(e,f)-q_R .
$$
其中 $P_R=\mathfrak P_R(\cdot,0)$，$q_R$ 是[临界单胞方差](bulk.md#结论和减除)。在正温差的固定格距先求导，可由[真实有限词的逐阶微分](smooth.md#单胞局部导数)的固定格距部分，或由 $C_b$ 的磁二点平方上盖直接积分得到。无需 $Rm_{\rm ax}(b)$ 的一致正下界。[近距补偿 (3)](regularity.md#体压强的斜率)在半径 $R$ 给
$$
       3\sum_s D_R(s,t)\le P_R''(t)+C_L .
$$
对实段先离开零积分，再用[压强斜率的统一连续模 (1)](regularity.md)至零，得到
$$
                  \int_I\sum_s D_R(s,t)\,dt\le C_L|I|^\vartheta .
                                                                    \tag{3}
$$
若取共同列，$D_R(s,t)\to D(s,t)$，其中 $D$ 为极限非负分离热核在相应物理环带上的积分。这是对每个固定 $s$ 先取极限，环带无对角。由 Fatou，(3) 对 $D$ 同样成立。

## 在足够大的预测半径上读到热核

取 $\max(3/2,d_0)<d_1<2$，其中 $d_0$ 是原热尺度上指数。先对每个 $R,t$ 置
$$
      P(s)=\max\left(s^{-d_1},\ \max_{r\le s}(r/s)^{d_1}H_R(r,t)\right).
$$
极大只取二幂，第一项提供半径 $R$ 以内的参照。称 $s$ 受检，若 $H_R(s,t)\ge P(s)/2$。则
$$
           D_R(s,t)\ge c_L s^3 H_R(s,t)^2
                                \qquad(s\text{ 受检}).              \tag{4}
$$
还可只取两只指定互离小盒的积分版本。令 $S=sR$，$p=p_R H_R(s,t)$。取 $A_1,A_2$ 为边长 $S/8$ 附近、中心在 $0,3S e_2$ 附近的两立方体，各只读第一方向的键。记 $\mathcal E_i=\sum_{e^-\in A_i,\ e\parallel e_1}E_e$，则
$$
                \operatorname{Cov}_b(\mathcal E_1,\mathcal E_2)
                                          \ge c_L(S^3p)^2.         \tag{5}
$$
确实，$h_b(S)=p>0$，且
$$
      h_b(l)\le C_L p'_l,\qquad
       p'_l=p\begin{cases}
                  (S/l)^{d_1},& l\le S,\\
                  (S/l)^\alpha,& l>S .
              \end{cases}                                          \tag{6}
$$
对 $l\le R$ 用[当温热标](actual.md#当温热标)及 $p\ge p_R s^{-d_1}/2$。其余用受检条件和[单标向外幂](length.md#自由外壁和接线外壁)补二幂之间、$S$ 之外的范围。(6) 满足尺度比较且 $p'_1$ 一致离零。按[留缝壁与指定平行键 (2)](pin.md#结论)，在分离 $3S$ 处指定键协方差至少为 $c p^2$。其证明对 (6) 完全相同，基温可以移动，所有标准柱及小接线幂由 $\beta_\chi$ 上盖。由反射分离核的一致连续性，在一个固定小邻域仍有该下界；若邻域不够覆盖所取两盒，只保留较小的同心子盒，余项由 Ginibre 非负。所以得到 (5)。上述常数也对 $s$ 随 $R$ 变化一致。否则取反例列 $S=sR\to\infty$，在尺度 $S$ 以 (6) 取分离核聚点，会违背同一平行键下界。最后把第一只盒逐点平移到原点，每个第二盒都在所取的远环带中，(5) 给 (4)。

对于共同列的 $H(s,t)$，定义 $P(s)$ 时把 $H_R$ 换成 $H$。若 $H(s,t)=P(s)$，取达到此上极限的子列。所有 $r\le s$ 只有有限个，沿该子列最终 $H_R(s,t)\ge P_R^{\rm env}(s)/2$，这里 $P_R^{\rm env}$ 表上段的原格极大值。故
$$
                  D(s,t)\ge c_L s^3 H(s,t)^2
                                 \qquad(H(s,t)=P(s)).
$$
这个推论用到了**同一列的远热核极限**，没有对一般的上极限应用 Fatou。

对原格或极限均可求和。若 $s$ 的极大项来自 $r\le s$，则 $H(r,t)=P(r)$，首项 $s^{-d_1}$ 除外。因此
$$
      s^3 H(s,t)^2
       \le s^{3-2d_1}
          + C_L\sum_{r\le s}(r/s)^{2d_1-3}D(r,t) .
$$
原格同式。$2d_1>3$，按 $s$ 求和后用 (3) 即得 (1)。$H_R$ 随 $t$ 可测，由有限图条件积分及全格均值连续性即可，极限的可测性随之成立。

## 一枚受检半径附近的温宽

设 $H(s,t_0)=P(s)=H>0$。在 $0\le t_0\le L$，有
$$
      D(s,t)\ge c s^3 H^2
           \qquad(t_0\le t\le t_0+c_0/(s^3 H)).                   \tag{7}
$$
必要时将热核共同列延至 $[0,L+1]$，原给定的列只在 $[0,L]$ 上时也可将 $t_0=L$ 单独删去，或在内部紧段应用。$H\ge s^{-d_1}$，$c_0$ 可取至多一。以下给原格证明，再沿上节的子列取极限。

令 $b=b_R(t_0)$，$p=p_R H_R(s,t_0)$，$S=sR$。对两盒热表定义实混合增量
$$
       F_b(\lambda)=
       \log\frac{\mathbb E_b\exp[-\lambda(\mathcal E_1+\mathcal E_2)/(S^3p)]}
                {\mathbb E_b\exp[-\lambda\mathcal E_1/(S^3p)]
                 \,\mathbb E_b\exp[-\lambda\mathcal E_2/(S^3p)]}.
$$
在同一单位下，$b'=b-z/(S^3p)$，$0\le z\le1$。则存在一致的 $\lambda_0,C$ 使
$$
       \left| F_{b'}(\lambda)
              -\lambda^2(S^3p)^{-2}
                     \operatorname{Cov}_{b'}(\mathcal E_1,\mathcal E_2)
           \right|\le C |\lambda|^3
                               \qquad (|\lambda|\le\lambda_0).       \tag{8}
$$
只需在 $b$ 上[实际背景的再次改温](repeat.md#结论)，以 (6) 为热尺度，温差在 $S$ 单位有界。两个盒的线性反项相消，交叉真空配对有限，局部对数在零附近一致有界。与[当温起步](length.md#改用当温作基准)相同，起始单标已由 (6) 给出，所有实温度均有临界柱上盖。

还需要 $F_{b'}(\lambda)$ 在 $z=0$ 附近的一致实轴连续性。对固定 $0<\lambda\le\lambda_0$，先将 $z$ 改动截在半径 $K S$，由[实增量比较](increment.md)误差至多 $C K^{-2\gamma_*}$。固定 $K$ 时，按[紧支热表](block.md#恢复任意剂量与磁窗)及[实分母下界](volume.md#归一化和尾部)，截断后的三项对数合起来在 $z=0$ 附近一致连续。所有确定的真空项只剩两盒的交叉项，与 $z$ 无关。故可先定 $K$，再定 $z$ 的上界使总误差任意小。用 (5) 先取小而固定的 $\lambda>0$，使 (8) 的余项不超过该下界的四分之一。再令 $0\le z\le c_0'$，使 $F_{b'}(\lambda)$ 与 $F_b(\lambda)$ 的差也至多为该下界乘 $\lambda^2/4$。于是 (8) 在 $b'$ 上反推 (5) 的一半。因为 $z=(t-t_0)s^3 H_R(s,t_0)$，送子列即得 (7)。此处没有假定逐键热协方差随温度单调。

## 例外集的覆盖

若 $\limsup_s s^d H(s,t)>0$，存在某个正整数 $j$，使无穷多个二幂 $s$ 同时满足
$$
                  H(s,t)=P(s),\qquad H(s,t)\ge s^{-d}/j.
$$
确实从任一达到后一界的尺度回溯极大项，因 $d_1>d$，回溯的半径仍须无界，且仍达到后一界。固定 $j$。在每个 $s$ 的上述参数集内取极大 $2c_0 j s^{-(3-d)}$ 分离点集。对应的 (7) 右区间互不相交，每个区间支付
$$
               \int D(s,t)\,dt\ge c' H(s,t_0)
                                        \ge c' s^{-d}/j .
$$
故分离点数至多 $C j s^d\int_0^{L+1}D(s,t)\,dt$。以相同分离距离为半径的区间覆盖本尺度参数集，其 $d/(3-d)$ 次幂费用至多 $C_j \int_0^{L+1}D(s,t)\,dt$。由 (3) 各二幂费用可和。取尾部覆盖并令起始尺度趋于无穷，最后对 $j$ 取可数并，得 (2)。

因此，若给定的零质量温段上可在正测集的参数处证明 $s^{3/2}H(s,t)$ 沿无界二幂不消失，该温段就不可能存在。这一步还缺质量为零时的反向热响应估计。本页的平方积分本身在所有温段都成立。
