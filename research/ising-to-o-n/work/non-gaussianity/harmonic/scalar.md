# 只有一根共同轴时的角度积分

**研究推导，待复核。** 使用[层间旋转](turn.md#旋转和压强)的三维最近邻单位球面设定。固定有限 $N\ge3$，偶周期磁化率端点的周期热力学极限，假设 W 及可积二荷纪录。层权矩阵 $A$ 非负不可约，对角为零，算子范数一。仍取双向保持主列 $v$ 的逐项非负空间矩阵 $L_{ij}$。层边在第一轴耦合，记
$$
       H=\sum_{i<j} A_{ij}\langle Y_i^1,L_{ij}Y_j^1\rangle .
$$
其它 $n=N-1$ 个轴合写为 $Y_i'=(Y_i^2,\ldots,Y_i^N)$。在这些轴上定义
$$
    \begin{gathered}
      B_{ij}=A_{ij}(Y_i')^{\mathsf T}L_{ij}Y'_j,\qquad
      K_*=\sum_{i<j}\|B_{ij}\|_{\rm F},\qquad
      U=\sum_{i<j}\operatorname{tr} B_{ij},\qquad W=H+U,\\
      W_R=H+\sum_{i<j}\operatorname{tr}(R_{ij}^{\mathsf T}B_{ij}).
    \end{gathered}
$$
$Y_i'$ 在上式中按空间行、颜色列排列。本页 $B_{ij}$ 未去空间主模，字母 $U$ 未限于空间主模，$R_{ij}$ 为固定实颜色阵。

若 $\max_{ij}\|R_{ij}\|_{\rm op}<1$，则
$$
        \boxed{\qquad
             \lim\eta\,\mathbb E e^{W_R}
                  =(2\pi)^{-1/2}\int_{\mathbb R}\psi_1(x)\,dx ,
              \qquad}                                               \tag{1}
$$
其中 $\psi_1$ 使用 $O_{ij}=1\oplus R_{ij}$、$d=1$ 和[相同的行列式约定](turn.md#旋转和压强)。特别只留第一轴时，余空间行列式保留这一轴上的所有模式。对只有第一轴的倾斜律 $\mathbb Q_H\propto e^H$，还有
$$
        \sup\mathbb E_{\mathbb Q_H}e^{t U}<\infty\quad(0\le t<1),
             \qquad \sup\mathbb E_{\mathbb Q_H}e^{c K_*}<\infty
                 \quad\text{对某个 }c>0 .                           \tag{2}
$$

## 两种旋转

先在各层中独立地旋转后 $n$ 轴。给定原图后，$H,K_*$ 不变，$U$ 的旋转平均为零，平方平均为 $\sum_{i<j}\|B_{ij}\|_{\rm F}^2/n$。不同层边的交叉项有一层只出现一次，积分为零。又 $|U|\le\sqrt n K_*$，故对只依赖 $m,N$ 的 $c_0>0$，
$$
             \Pr_{\rm rot}\{U\ge c_0 K_*\}\ge c_0 .
                                                                    \tag{3}
$$
用实正交群的 Haar 概率，先用平方平均和上界估绝对一次平均，再利用均值为零即可。把旋转概率乘 $e^{t U}$ 再归一，$t\ge0$，该概率只会增加。

第二种是所有层一起作相同的 $O(N)$ 旋转。把色矩阵
$$
       T_*=\sum_{i<j} A_{ij}Y_i^{\mathsf T}L_{ij}Y_j
$$
取对称部分 $T_\circ$，迹是 $W$。第一轴在原标架中变成均匀球面向量 $v_0$。
若 $H\ge h>0,\ K_*\le k$，则
$$
           v_0^{\mathsf T}T_\circ v_0\ge h,\qquad
           \|\Pi_{v_0^\perp} T_\circ \Pi_{v_0^\perp}\|_{\rm op}\le k .
$$
这两个条件同时成立的球面份额至多
$$
                     C_N \min(1,(k/h)^{n/2}).                      \tag{4}
$$

证明 (4)。只需 $0<k<h/4$。最大特征值 $\lambda\ge h$，按余超平面交错，除最大、最小特征值外的各项绝对值均不超过 $k$。故可写
$$
        T_\circ=\lambda a a^{\mathsf T}-\mu b b^{\mathsf T}+E ,
                \qquad \mu\ge0,\quad a,b\ \text{正交单位},\quad
                \|E\|_{\rm op}\le k .
$$
若最小特征值非负，取 $\mu=0$。将 $a$ 投向 $v_0,b$ 的共同正交补，其投影长度平方乘 $\lambda$ 至多 $2k$，由上述压缩界在投影方向上测试即得。该长度至少是 $v_0$ 到 $\operatorname{span}(a,b)$ 的距离，直接展开投影即可，略去 $v_0$ 平行 $b$ 的零测集。故先付球面份额 $C_N(k/\lambda)^{(N-2)/2}$。给定这个距离，$v_0$ 在平面内的投影角 $\theta$ 均匀。用平面内正交方向 $-a\sin\theta+b\cos\theta$ 测压缩，得
$$
                   |(\lambda+\mu)\sin^2\theta-\mu|\le2k .
$$
角度份额再付 $C\sqrt{k/(\lambda+\mu)}$，证明 (4)。

## 按两种能量分层

固定 $0\le t<1$，令 $h$ 取从一开始的二进数，$k=0,1,\ldots$。按 (3)，在
$$
                  E_{h,k}=\{h\le H<2h,\ k\le K_*<k+1\}
$$
上计算 $e^{H+tU}$ 的期望作上界时，可加上 $U\ge c_0 K_*$，只付 $1/c_0$。因此对 $q>t$，
$$
 \begin{aligned}
       \mathbb E[e^{H+tU}\mathbf1_{E_{h,k}}]
       &\lesssim
          \exp\big((1-q)h+(1-q)_+ h-c_0(q-t)k\big)\,
                   \mathbb E[e^{qW}\mathbf1_{E_{h,k}}]\\
       &\lesssim
          \exp\big((1-q)h+(1-q)_+ h-c_0(q-t)k\big)
                    ((k+1)/h)^{n/2}\,\mathbb E e^{qW}.
 \end{aligned}                                                     \tag{5}
$$
第二行用 (4)，全耦合权 $e^{qW}$ 在共同旋转下不变。

* 若 $1\le h\le 1/\tau$，取 $q=1-(1-t)/(2h)$。则 $\mathbb E e^{qW}\lesssim_t h^{N/2}$。固定次临界用[有号收缩 (1)](fock.md#主模以外的任意收缩)。$1-q\to0$ 且 $\tau/(1-q)\to0$ 时，用[内部区间的有场式 (5)](fixed.md#内部区间的导数)在 $d=N,\ u=0$ 的结论。$1-q=O(\tau)$ 时直接用[全耦合压强](layer.md#压强)及对数凸性。任意变化的参数可按这三种子列处理。
* 若 $h>1/\tau$，取 $q=1+c_1\tau$，$c_1>0$ 充分小。由全耦合压强及[末端的指数矩 (9)](turn.md#一个有小超额的水平)，在 $d=N$、实际全耦合处有 $\mathbb E e^{qW}\lesssim\eta^{-N}$。

故对某个 $c_t>0$，
$$
        \eta\,\mathbb E[e^{H+tU}\mathbf1_{E_{h,k}}]
               \lesssim_t \sqrt{\tau h}\,e^{-c_t(\tau h+k)}.       \tag{6}
$$
在 $H<1$ 时，仍用 (3)，改取 $q=(1+t)/2$，直接得到
$\mathbb E[e^{H+tU}\mathbf1_{\{H<1,\ k\le K_*<k+1\}}]\lesssim_t e^{-c_t k}$。综上，在 $\eta e^{H+tU}$ 的有限测度中，$K_*$ 有一致小指数尾。可以把 $\tau H$ 限在任意充分大的正紧区间，丢掉的质量任意小。这一步还未使用第一轴压强的精确极限。

## 去掉第一轴的余重叠

令
$$
        U_1=\sum_{i<j}A_{ij} M_i^1 M_j^1,\qquad
        P=I-vv^{\mathsf T},\qquad
        R_*=\sum_{i<j}A_{ij}\|
                          (P Y_i)^{\mathsf T}L_{ij}P Y_j\|_{\rm F}.
$$
此处 $R_*$ 合计全部颜色，故在共同旋转下不变。$|H-U_1|\le R_*$。按 $e^W$ 归一的概率下 $R_*$ 紧。
确实在只用 $\frac12\sum_{ij} A_{ij} M_i\cdot M_j$ 倾斜的律下，所有余重叠有[联合高斯二次型极限](layer.md#只给主模耦合)，取全部有限个颜色组合即可。补上余重叠的指数后，归一常数之比的极限等于极限高斯的对应积分，由全耦合压强可知。故该指数一致可积，得到 $R_*$ 的紧性。

在 $\tau H\ge a>0,\ K_*\le b$ 上，$e^{H+tU}\le C_b e^W$。用 (4) 并保留 $R_*$ 的事件，
$$
   \eta\,\mathbb E\left[
           e^{H+tU}\mathbf1_{\{\tau H\ge a,\ K_*\le b,\ R_*>l\}}\right]
                \lesssim_{a,b} \eta^N
                         \mathbb E[e^W\mathbf1_{\{R_*>l\}}] .
$$
故由 (6)，$H-U_1$ 在 $\eta e^{H+tU}$ 的有限测度下也紧。特别当 $t=0$ 时，在只按 $e^{U_1}$ 倾斜归一的图中，$e^{H-U_1}$ 一致可积。分母 $\eta\mathbb E e^{U_1}$ 有严格正的有限极限，直接按[主模积分](layer.md#只给主模耦合)只给第一轴加实场即可。

## 其余轴严格收缩

在 $e^{U_1}$ 的律下，$H-U_1$ 和所有 $B_{ij}$ 共同收敛。第一项是第一轴的余高斯重叠，其余各项用其余轴的全部高斯模式，含空间主模。这两组在极限独立，由[同一主模倾斜证明](layer.md#只给主模耦合)中的空间截断及中心场极限即可。刚证的一致可积性给 (1) 的 $R_{ij}=0$ 情形，且在 $\mathbb Q_H$ 下，$B_{ij}$ 仍有相同的联合极限。结合 (6) 也就得到 (2)。

最后，若 $\|R_{ij}\|\le t<1$，则
$$
            \mathbb E e^{W_R}\le \mathbb E e^{H+t U}.
$$
给定第一轴所有标量，剩余各层是逐点半径给定的 $O(n)$ 铁磁球面图。在内部边和层间边作配对展开，闭圈上的矩阵积之迹至多为 $n$ 乘各因子算子范数。即得所需比较，第一轴的条件权为正。把每个 $R_{ij}$ 同乘某个 $p>1$ 仍可取 $pt<1$，由 (2) 得 $e^{W_R-H}$ 在 $\mathbb Q_H$ 下的一致可积性。于是取上述 $B_{ij}$ 的极限，所得高斯实二次积分的行列式正好是 $\psi_1$ 中其余 $n$ 轴的主模及余模因子。迹项为零，非主空间的极限按二范数取 $\det_2$，得到 (1)。
