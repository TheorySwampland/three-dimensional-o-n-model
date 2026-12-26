# 真镜面上的旋转与一次游程

**研究推导，待复核。** 在[带整数荷的真面](../onset/translate.md)上，把可见磁预测转成平面磁读数。导数以外的部分只移动一枚**同总荷**的整数。移动两端由一条半图内游程连接，长程费用来自实际的角配对。

## 半图与端核

有限铁磁点积图，单位球面，整数 $N\ge3$。用 $P$ 表镜面，$D$ 表开半部，以下只需一个半图。面内边强已按半图取半。写 $s=(\operatorname{Re}z,\operatorname{Im}z,V)$，面上给定
$$
              V_i=v_i,\qquad X_i=s_i^3,\qquad
              z_i=r_i e^{\mathrm i\varphi_i},\qquad
                      r_i=\sqrt{1-|v_i|^2}.
$$
对半图积分保留全部面自旋，所得函数记作 $\Psi$，可统一除以全图配分平方根。取开半部的非负磁窗 $f$，插入 $X_f,z_f$ 的版本分别记为 $\Psi_X,\Psi_z$。将面角作 Fourier 展开，系数记为 $\psi_k,\psi_{X,k},\psi_{z,k}$，其中 $k\in\mathbb Z^P$，基取 $e^{\mathrm i k\cdot\varphi}$。在 $\psi_k>0$ 时记 $m_k=\psi_{X,k}/\psi_k$。前两种系数的总荷为零，最后一种为一。为省去零权的说明，先假定半图连通、$r_i>0$。则每份总荷零的 $\psi_k$ 严格正，见[面上角指标](../onset/translate.md#角指标和可见磁场)。在原镜面律中 $r_i=0$ 是零测集。

将面外所有 $s_u$ 按固定的面自旋作积分。用 $\Psi K^\circ_{uw}$ 表在 $u,w\in D$ 间抽一条开半部内部普通桥，按 $z_u,\bar z_w$ 的单位，不接到边界场腿。所有余半径同时作用于边、端和场，见[实际时间](../traceaxis/active.md#普通链的绝对时间)。定义
$$
 \begin{aligned}
    W_{ij}&=J_{ij}\Psi+
          \tfrac12\sum_{u,w\in D} J_{iu}J_{jw}\,\Psi K^\circ_{uw},
            &&i,j\in P,\\
     U_i&=\tfrac12\sum_{u,w\in D} f_u J_{iw}\,\Psi K^\circ_{uw},
            &&i\in P .
 \end{aligned}                                                       \tag{1}
$$
$J_{ii}=0$。允许 $W_{ii}$ 的游程从同一点出发又回到该点。两处面端都不扣停留，除了直边以外只在开半部走。$W_{ij}=W_{ji}$。用 $W_{ij;k},U_{i;k}$ 表相应 Fourier 系数。均非负，且有
$$
  \boxed{\qquad
       0\le W_{ij;k}\le
            \left(J_{ij}+\tfrac12\sum_{u\in D} J_{iu}
                                    \sum_{w\in D}J_{jw}\right)\psi_k.
        \qquad}                                                      \tag{2}
$$

### 给定可见自旋的证明

先固定**全部**可见坐标。平面角按非负有向计数展开，在开半部配平，在面上留下 $k$。用 $Z_b$ 表固定整图净荷表 $b$ 的角系数。则
$$
         Z_{b+\delta_u-\delta_w} Z_{b-\delta_u+\delta_w}\le Z_b^2 .
$$
确实生成 Laurent 级数是
$\prod_{pq}\exp(c_{pq} t_p/t_q)$，乘积取所有有向边，$c_{pq}=J_{pq}r_p r_q/2\ge0$。将每因子改成 $(1+c_{pq}t_p/(l t_q))^l$，去掉共同单项式分母后是实稳定齐次多项式，因为各线性因子非负。对 $u,w$ 以外的所有变量取指定系数，在上半平面保无零点或给零多项式，系数提取只需微分及在零点取极限。剩下二元齐次式沿相邻次数的系数对数凹，这是设一个变量为一后对非正实根多项式的 Newton 不等式。让 $l$ 趋于无穷即得上式。$u=w$ 时不用此步。

在上述角权中，用 $b|_P=k,\ b|_D=0$。再插入 $z_u\bar z_w$，只留两枚新腿彼此直接接合且未先触面的部分，反读该路得到反向插入的同一份质量。它至多是两个完整插入质量的较小者，故至多 $r_u r_w Z_b\le Z_b$。积分回全部内部可见坐标得到
$$
                0\le(\Psi K^\circ_{uw})_k\le\psi_k .
$$
这里先在角图上取普通路，再按剩余半径还原球面，正是[坐标块的分色](../traceaxis/color.md#一份公共的底层测度)。可直接在角配对中停在两枚新腿，端点及内部访问均按实际时间积分。面上没有扣量，固定的 Fourier 指标不受改变。于是 (2) 成立。

## 旋转公式

$\partial_i$ 对实际面自旋的 $X_i$ 微分，固定角及其余可见坐标，故 $\partial_i r_i=-X_i/r_i$。对每份总荷一的 $k$，置 $k_i^-=k-\delta_i$。有
$$
 \boxed{\begin{aligned}
  \psi_{z,k}={}&\sum_i r_i\psi_{k_i^-}\,\partial_i m_{k_i^-}\\
           &+\sum_{i,j} r_i X_j W_{ij;k_i^-}
                               (m_{k_i^-}-m_{k_j^-}).
 \end{aligned}}                                                      \tag{3}
$$
另一方面首次读到面给
$$
          \psi_{z,k}=\sum_i r_i U_{i;k_i^-},\qquad
          \psi_{X,q}=\sum_i X_i U_{i;q}\quad(\text{总荷 }q=0).
                                                                    \tag{4}
$$
这些公式中的 $1/2$ 对应 $K^\circ$ 用两倍单实色矩，边强乘在点积上。

证明时用复旋转导数
$$
     \mathcal D_i=e^{\mathrm i\varphi_i}
                  \left(r_i\partial_i+\mathrm i X_i r_i^{-1}
                                                      \partial_{\varphi_i}\right).
$$
它将 $X_i,z_i,\bar z_i$ 分别送到 $z_i,0,-2X_i$。由共同旋转不变，
$\sum_i\mathcal D_i\Psi=0,\ \sum_i\mathcal D_i\Psi_X=\Psi_z$。逐点还有
$$
            \mathcal D_i\Psi=\sum_j(z_i X_j-X_i z_j) W_{ij}.
                                                                    \tag{5}
$$
确实对面内边直接微分，对跨入开半部的边用
$\Psi(X_u)=\frac12\sum_{w,j}J_{jw} X_j\Psi K^\circ_{uw}$，
$z_u$ 同理。这是从 $u$ 的磁腿走到第一枚边界场腿的展开，一并给出 (4)。在 $\mathcal D_i\Psi_X$ 的第 $k$ 个系数上对 $\psi_{k_i^-}m_{k_i^-}$ 求导，角微分的乘数只作用于 $\psi_{k_i^-}$ 的基。把 (5) 用于该项，交换第二部分的 $i,j$ 即得 (3)。

### 真实的游程次数

给定 $v,q$ 且 $q$ 总荷为零，在相应的 $\psi_q$ 角展开概率中，只在开半部把各处入腿与出腿均匀配对，面腿全部不配。$n_{ij}$ 为两端标号分别在 $i$ 取正、$j$ 取负的游程条数，含面内有向边。写
$$
    c_{ij}(q)=\mathbb E_q n_{ij}
        =\frac{r_i r_j}{2\psi_q} W_{ij;q-\delta_i+\delta_j}.
                                                                    \tag{6}
$$
等号由指定一条游程得到。面内直边付 $J_{ij}/2$。其余游程分别为两条进出边各付一半边强，内部留一条 $K^\circ$，正好给 (1) 中 $W_{ij}$ 的一半。相同时刻标出正负两枚腿允许 $i=j$，此时也不再除二。也可先对各向边副本编号，选取的两份边副本消去指数展开相应阶乘。

特别 $\sum_i c_{ij}(q)$ 只是 $j$ 处的负腿总次数的期望。把 (3) 第二行按末点收集得
$$
 \boxed{\quad
 \psi_{z,k}=\sum_j \psi_q
       \left[r_j\partial_j m_q+
          \frac{2X_j}{r_j}\sum_i c_{ij}(q)
                                  (m_{q-\delta_i+\delta_j}-m_q)\right],
                    \qquad q=k-\delta_j\ \text{逐项取值}.
          \quad}                                                     \tag{7}
$$
虽然 (3) 与 (7) 的每一项都只移动同总荷的表，权依赖两端真实的半图接法。用固定面窗的两个独立点替代这两个位置没有依据。

### 消去半径的导数

再定义 $\partial_j^0$，将半图配分的边界 $X_j$ 当作独立变量求导，暂时不改变 $r_j$。在给定 $v,q$ 后用一枚真实负腿及其游程作抽样，即按 $n_{ij}$ 偏置并保留配对资料。令 $m_{ij;q}^*$ 为这份偏置下的 $X_f$ 均值，零质量时填零。则
$$
 \begin{aligned}
      r_j\partial_j m_q
            &= r_j\partial_j^0 m_q-
                  \frac{2X_j}{r_j}
                         \sum_i c_{ij}(q)(m_{ij;q}^*-m_q),\\
        \partial_j^0m_q
            &=\sum_{u\in D}J_{ju}\operatorname{Cov}_q(X_u,X_f).
 \end{aligned}                                                       \tag{8}
$$
因为在面上 $j$ 处用到的 $r_j$ 的次数是正负腿数之和，而两者之差为固定的 $q_j$。故 $r_j$ 的对数微分对均值仅给负腿次数的两倍协方差。独立的 $X_j$ 微分对面内作用所给常数在归一时约去，给第二行。代入 (7) 以后，游程项的差替为
$$
                           m_{q-\delta_i+\delta_j}-m_{ij;q}^* .
$$
后一个均值也可在扣除此条游程的半图上读取，荷表正是 $q-\delta_i+\delta_j$。因此这一版只比较**同一份整数表**上扣掉一条真实游程以前和以后的可见均值。

## 局部次数与面半径

按镜像拼回全图。固定总荷零的指标空间用计数测度，$v$ 用面上球面先验的投影，两者乘积记为 $d\lambda$。以 $dP=\psi_q^2 d\lambda$ 为概率。若每颗星的边强和有统一上界，则对 $1\le p<4$ 有
$$
          \boxed{\qquad
          \mathbb E_P\left(r_j^{-1}\sum_i c_{ij}(q)\right)^p
                                                   \le C_{p,N,J}.
                 \qquad}                                           \tag{9}
$$
事实上 $P$ 是两侧角计数在面上拼接后的边缘。给定 $v,q$，左侧的次数条件期望就是 (6)。再给定全图所有可见坐标时，全图角计数为各处平衡的圆周展开，面内边保留为两条半强度的平行边。令 $n$ 为 $j$ 处全星的面内颜色腿数，含进入开侧的边，故 $\sum_i n_{ij}\le n$。全图角平衡使 $n>0$ 时至少为二。只展开接到 $j$ 的所有边，其余图各指定角指标的 Fourier 系数不超过无源积分，这由对角积分取绝对值得到。分母至少为上述无源积分，取全星空边即可。于是给定全部可见坐标，
$$
                  \mathbb E[n^p\mid V]
               \le \sum_{l\ge2}\frac{l^p (C r_j)^l}{l!}
               \le C_p r_j^2 .
$$
最后 $r_j^2$ 的边缘密度至多为先验的固定倍数，单星条件密度比有界，且先验是 $\operatorname{Beta}(1,(N-2)/2)$。故 $\mathbb E r_j^{2-p}$ 对 $p<4$ 有界。条件 Jensen 给 (9)。

这只处理单处的游程次数及旋转分母。要将 (7) 用于格距极限，仍需控制可见预测的导数与移位差和真实游程之间的相关。
