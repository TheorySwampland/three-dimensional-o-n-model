# 两份四分量场的四元数变量

**研究推导，待复核。** 取两份相同的有限图 $O(4)$ 球面铁磁，耦合 $J_{ij}\ge0$。在第一份沿单位四元数的标量轴加场 $h_i\ge0$，在第二份先用同一个场。以下给出两份球面之间的一种变换，变换后的两个单位四元数表有正半定的联合核。可在 $N>4$ 时先给定四轴外的共同记录，吸收得到的半径到各边和各点场。

## 变换

记 $\mathbf i,\mathbf j,\mathbf k$ 为标准虚四元数，内积为 $\operatorname{Re}(\bar x y)$。先验中每点独立取 $A_i,B_i$ 两个 Haar 单位四元数，以及独立的 $t_i\in[0,\pi]$，密度为 $(2/\pi)\sin^2 t_i$。令
$$
      U_i=\bar A_i e^{\mathbf i t_i/2} B_i,\qquad
      V_i=\bar A_i e^{-\mathbf i t_i/2} B_i .
$$
则 $U_i,V_i$ 为独立均匀单位四元数。事实上 $U_i$ 在给定 $A_i,t_i$ 时仍然均匀，而 $U_i\bar V_i=\bar A_i e^{\mathbf i t_i} A_i$ 也均匀，因为虚部方向均匀且与实部 $\cos t_i$ 独立。

按两份的真实权
$$
  \exp\left[\sum_{ij} J_{ij}(U_i\cdot U_j+V_i\cdot V_j)
                  +\sum_i h_i\,\operatorname{Re}(U_i+V_i)\right]
$$
重权，所得均值为 $\mathbb E$。则对任意实连续 $f$，任意非负整数表 $m_i$ 及任意有界非负可测 $G$，
$$
     \boxed{\quad
       \mathbb E\left[
        f(A)f(B)\,G\big((|\cos t_i|)_i\big)\prod_i(\cos t_i)^{m_i}
                      \right]\ \ge 0 .
            \quad}                                                    \tag{1}
$$
这里可取整个图上的函数，不要求 $f$ 分解。$(\cos t_i)$ 是原两份在各点的内积。证明不能把下面的每个边系数在给定 $t$ 时都当成非负。

## 符号

对同一条边写
$$
       Q_{ij}^\alpha(A)=(A_i\bar A_j)_\alpha,\qquad
                        \alpha=0,1,2,3
$$
为四个实坐标，$B$ 同样。利用实部在循环置换下不变，两份边内积之和等于
$$
  2\cos((t_i-t_j)/2)\!\!\sum_{\alpha=0,1}
                   Q_{ij}^\alpha(A)Q_{ij}^\alpha(B)
  +2\cos((t_i+t_j)/2)\!\!\sum_{\alpha=2,3}
                   Q_{ij}^\alpha(A)Q_{ij}^\alpha(B).
$$
确实 $\operatorname{Re}(\bar U_i U_j)$ 读出
$e^{-\mathbf i t_i/2}(A_i\bar A_j)e^{\mathbf i t_j/2}$ 与 $B_i\bar B_j$ 的内积。与 $\mathbf i$ 对易的部分使用角差，反对易的部分使用角和，加上另一份就只剩余弦。每个点的场项是 $2h_i\cos(t_i/2)\,A_i\cdot B_i$。

置 $C_i=\cos((t_i-\pi/2)/2)$，$S_i=\sin((t_i-\pi/2)/2)$。上面的两个边系数除以二后分别等于
$$
             C_i C_j+S_i S_j,\qquad
                         -S_i C_j-C_i S_j,
$$
而 $\cos(t_i/2)=(C_i-S_i)/\sqrt2$，$\cos t_i=-2C_iS_i$。全部换用 $C_i$ 和 $-S_i$ 作为变量后，各系数均非负。逐项展开指数，各项关于 $A,B$ 为同一个实多项式的乘积，关于角变量为 $C,-S$ 的单项式。$G$ 及角先验保留每个 $S_i$ 单独反号的对称性，所以只有各 $S_i$ 次数均偶的单项式保留，角积分均非负。两个 Haar 表再给平方，即得 (1)。有限图上所有展开一致绝对收敛。

例如，向场项加入两份分别沿 $\mathbf v_i$ 和 $-\mathbf v_i$ 的实场，$\mathbf v_i$ 为纯虚四元数且 $|\mathbf v_i|\le h_i$，仍有 (1)。此时新增项为
$$
      2\sin(t_i/2)\,\mathbf v_i\cdot(\bar A_i\mathbf i B_i)
                   =2\sin(t_i/2)\, A_i\cdot L_i B_i,
        \qquad L_i B=\mathbf i B\,\bar{\mathbf v}_i.
$$
左乘和右乘对易，两个纯虚乘子都反对称，故 $L_i$ 实对称且范数为 $|\mathbf v_i|$。与原场相加后，$C_i$ 和 $-S_i$ 两个系数分别给 $h_i I+L_i,\ h_i I-L_i$ 乘同一正常数，均为正半定核，可按谱分解写成平方和。这也适用于将方向不同但模相同且夹角不超过直角的两份单点场整体转到上述排列的情形，要求能作同一个全局转动。

## 取回两份乘积

例如，在两份均无场，或只有相同非负标量场时，还可以只读两份在某条边上的差。令
$$
       L_i^A=\operatorname{Im}(U_i\bar V_i)
                              =(\sin t_i)\bar A_i\mathbf i A_i,\qquad
       L_i^B=\operatorname{Im}(\bar V_i U_i)
                              =(\sin t_i)\bar B_i\mathbf i B_i .
$$
于是
$$
      \sum_{i,j} f_i f_j \mathbb E[(L_i^A\cdot L_j^B)
                                 \prod_k (U_k\cdot V_k)^{m_k}]\ge0
$$
对任意实列 $f$ 成立。为在 (1) 中允许 $f(A)$ 的每个系数依赖全部 $|\cos t|$，先给定这些绝对值，所用符号对称性不变，再取回平均。

写 $(x_i,y_i,z_i,w_i)$ 为第一份自旋的四个坐标，$m_k=0$ 时，上式矩阵元恰为
$$
          6\,\mu(y_i y_j)
                       [\mu(x_i x_j)-\mu(y_i y_j)] .
$$
事实上 $L_i^A$ 和 $L_i^B$ 的三维向量部分中，标量乘虚向量的差相同，两个虚向量的叉积反号。当两份独立且都关于标量轴的稳定子不变时，前者的内积期望为 $6\mu(x_i x_j)\mu(y_i y_j)$，后者的内积期望为 $6\mu(y_i y_j)^2$。这里控制的是逐项乘积的矩阵序，而非仅对每一项定号。这个变换尚未给出单点二次谐波下界中的四次方改进，也未由它证明一般键能协方差非负。

## 斜放公共场

(1) 还有一个带中心化的推论。取四分量同向非负场，原坐标记为 $X,Y,Z,W$，场沿 $X$。令
$$
       m_i=\mu X_i,\qquad
       G_{ij}=\mu X_i X_j,\qquad K_{ij}=\mu Y_i Y_j,\qquad
       M_{ij}=G_{ij}-K_{ij}.
$$
那么用 $\circ$ 表示逐项乘积，有
$$
    \boxed{\qquad
       G\circ G-K\circ K
           = M\circ(2K+M)
             \succeq (m\circ m)(m\circ m)^{\mathsf T}.
       \qquad}                                                      \tag{2}
$$
把第一份的场转到 $(1+\mathbf i)/\sqrt2$，第二份转到 $(1-\mathbf i)/\sqrt2$，在上一节的 $L_i^A,L_i^B$ 中只取 $\mathbf i$ 分量。取 $U=(x+y,x-y,\sqrt2 z,\sqrt2 w)/\sqrt2$，另一份用独立的 $x',y',z',w'$ 并在第二个坐标反号，$(x,y,z,w)$ 的分布就是原来的 $(X,Y,Z,W)$。则两种 $\mathbf i$ 分量分别是
$$
                       x x'-y y'\ \pm\ (z w'-w z') .
$$
均值为 $m_i^2$，乘积的两点期望为
$G_{ij}^2+K_{ij}^2-2K_{ij}^2$。在 (1) 中取它们的线性组合减去常数，便得到 (2)。同样对于逐点固定的任意自旋半径也有 (2)，把每个 $i$ 的测试系数乘半径平方即可。

更一般地，让第一份的场在某两轴 $X,Y$ 上分别为非负的 $\alpha_i,\beta_i$。第二份在同一个斜坐标系中关于 $\mathbf i$ 分量反射。仍有 $|\alpha_i-\beta_i|\le\alpha_i+\beta_i$，故 (1) 可用。记 $K_{ij}=\mu Z_iZ_j$。在 $\mathbf i$ 方向和任意一个垂直虚方向分别取线性组合，有
$$
  \boxed{\begin{aligned}
    \big[ (\mu X_iX_j)^2+(\mu Y_iY_j)^2
       -(\mu X_iY_j)^2-(\mu Y_iX_j)^2-2K_{ij}^2\big]_{ij}
        &\succeq dd^{\mathsf T},\qquad d_i=(\mu X_i)^2-(\mu Y_i)^2,\\
    \big[ K_{ij}\,\mu(X_iY_j+Y_iX_j)\big]_{ij}
        &\succeq0 .
  \end{aligned}}                                                     \tag{3}
$$
第一式按上面的乘积直接计算。第二式中，例如 $\mathbf j$ 分量由 $\big(z(x'+y')-(x+y)z'\big)/\sqrt2$ 加减 $\big(w(x'-y')+(x-y)w'\big)/\sqrt2$ 给出。两者乘积期望为 $2K_{ij}\mu(X_iY_j+Y_iX_j)$。两份都对 $Z,W$ 的单独反号不变，消去了混合项。

特别地，在第二式先把 $\beta_i$ 换成 $\epsilon b_i$，$b_i\ge0$，除以 $\epsilon$，送 $\epsilon\downarrow0$。在同轴场 $\alpha$ 下有
$$
        \left[K_{ij}\,\mu\left(
                (X_iY_j+Y_iX_j)\sum_k b_kY_k\right)\right]_{ij}
                       \succeq0 .
$$
这两个场的选择只用于四分量的同一张图。若先给定其它轴，左边是同一条件图上的两个读数的乘积平均，不能拆成两份全图读数。

## 允许两份图相互作用

(1) 的证明还允许任意 $c_i\ge0,\ d_{ij}\ge0$，在指数中增加
$$
       \sum_i c_i U_i\cdot V_i
          +\sum_{i<j}d_{ij}(U_i\cdot V_j+V_i\cdot U_j).
$$
第一类按 $\cos t_i$ 展开。第二类使两个边系数 $\cos((t_i-t_j)/2),\cos((t_i+t_j)/2)$ 交换位置，仍是 $C_i,-S_i$ 和 $C_j,-S_j$ 的非负系数多项式。可把两份的点对看成某一张有自由对合的图上的二元轨道。普通边强在对合下不变即可，要求两份各对互为镜像的点有相同半径。

有一个直接的边流比较。只取同一标量轴的非负场，四根轴按 $X,Y,Z,W$ 排列。对两份对应点之间的旋转，将生成元作用在平面 $P,Q$ 内，定义边流
$$
        j_i^{PQ}=(U_i)_P(V_i)_Q-(U_i)_Q(V_i)_P .
$$
对任意实列 $a_i$，
$$
 \boxed{\qquad
       \mu_{\rm joint}\bigg(\sum_i a_i j_i^{XY}\bigg)^2
                \ge \mu_{\rm joint}\bigg(\sum_i a_i j_i^{ZW}\bigg)^2.
       \qquad}                                                      \tag{4}
$$
两边是平方的期望。事实上 $L_{i,\mathbf i}^A,L_{i,\mathbf i}^B$ 恰是 $-j_i^{XY}\pm j_i^{ZW}$，故直接用 (1) 及角度绝对值条件化即可。这个证明特别不要求底图二部。

例如在四分量有限偶层柱上，上下端分别加镜像同向 $X$ 场，柱关于中央半整面反射对称。取中缝第 $i$ 条边的耦合为 $c_i$。将中缝同时扭转一单位，$XY$ 曲率为端角响应 $T$，而 $ZW$ 曲率为零。两者都是接触项减去流的方差，流均值为零。因而
$$
         0\le T\le
                \sum_i c_i\,\mu_{\rm joint}
                  \left[(U_i)_X (V_i)_X-(U_i)_Z(V_i)_Z\right] .
$$
这里 $Y,Z,W$ 的接触项相同。更一般地，若中缝各边扭转 $a_i$，两种曲率之差至多为同一右侧在每条边再乘 $a_i^2$。该估计仅作用于同一个对合上的对应点间边；沿整根柱分散扭转时，不能将每一层的镜面对合当作同一个对合。
