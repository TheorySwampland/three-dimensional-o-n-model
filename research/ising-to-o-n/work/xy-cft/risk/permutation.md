# 稀疏编号的位置变换与后验高频

在[分格角函数](digit.md)的三维自由 XY、$H,E,N\asymp L^3$ 上，改用边长与 $r$ 同阶的长方体分块，$1\le r\le L$。每块 $D$ 含 $n_D\asymp r^3$ 个格点，给 $m_D\le\min(K,n_D/3)$ 个编号选择均匀无放回的位置 $\pi_D(j)$。各块独立选，完整计划 $\pi$ 先于自旋给出。以下估计不使用全列收敛、二点历史或柱曲率上界。以下为研究推导，待复核。

## 读数与结论

给定原格真自旋与计划，各编号独立给一枚答案。编号 $(D,j)$ 在格点 $x$ 时，单点似然相对预先固定的参考概率 $\nu_{Dj}$ 为
$$
      1+u_D z_{Dj}(y)\cdot s_x,\qquad u_D=\sqrt{\lambda n_D}\le 1/2,
       \qquad |z_{Dj}|\le1,\quad \int z_{Dj}\,d\nu_{Dj}=0.
$$
记 $w_{Dj}=\int |z_{Dj}|^2d\nu_{Dj}$，假设每块 $\sum_j w_{Dj}\le C$。完整答案表 $Y$ 按编号列出，不把位置并入 $Y$。以 $P$ 为各块分别取坐标均值的正交投影，$D_r=I-P$。有
$$
   \boxed{\quad
       \mathbb E_\pi H^2(P_{E,Y\mid\pi},P_{E,Y})
          \le C K\lambda\,
               \mathbb E\|D_r\mathbb E[H\mid E,Y,\pi]\|^2
          \le C' K\left(\lambda r^2 I(E:H)+N\lambda^2 r\right).
           \quad}                                                   \tag{1}
$$
$H$ 在条件均值中表示全部单位自旋向量，$H^2$ 为[位置更换](location.md)的 Hellinger 平方。此处**全部答案连同各自编号**都在两边保留。

## 只更换一个编号

以所有计划的混合律作参考，$f_\pi$ 为 $P_{E,Y\mid\pi}$ 的平方根密度。由 Hellinger 平方的凸性及 Hilbert 空间方差张量化，(1) 左端至多为各块独立重抽一次计划时 $\mathbb E\|f_\pi-f_{\pi'}\|_2^2$ 的和。对一块，记新旧两份位置为 $x_1,\ldots,x_m$ 和 $y_1,\ldots,y_m$。从均未占用的位置再无放回取 $m$ 个 $v_j$，这是 $3m\le n_D$ 所保证的。依编号逐个将 $x_j$ 移到 $v_j$，再依次将 $v_j$ 移到 $y_j$。沿这条路用 Cauchy，每块只须以 $2K$ 倍累加每次换位的期望平方差。每次的两张计划在该块的共同位置和被交换的两个位置共含 $m+1$ 个互异点。因整体分布在任意格点置换下不变，这 $m+1$ 个位置按编号是均匀单射。其它各块保持独立同律。

固定一次更换，当前编号为 $(D,j)$。先给除该编号外的全部答案、它们的位置和 $E$，记 $a_i$ 为该条件下的真自旋预测，$\bar a_D$ 为其块平均。两种计划在这些资料下仍共用同一份条件先验。若本次的两个候选位置为 $x,y$，两个答案密度之差为 $u_D z_{Dj}\cdot(a_x-a_y)$，且密度均至少 $1/2$。Hellinger 平方至多
$$
                         C u_D^2 w_{Dj}|a_x-a_y|^2 .
$$
给定其余位置以后，$x,y$ 仍在至少 $2n_D/3$ 个空位中均匀无放回抽出，与此前真记录独立。平均上式得
$$
                C\lambda w_{Dj}\sum_{i\in D}|a_i-\bar a_D|^2.
$$
现在才把被移去的这一枚读数加回。对**整块**的预测差用条件 Jensen，上界是同一表达式将 $a$ 换成 $\mathbb E[H\mid E,Y,\pi]$ 后的期望。加回后的完整计划仍有原分布。两次遍历每个编号各遇一次，求和并用 $\sum_j w_{Dj}\le C$，得到 (1) 第一步。先在空位上取平均再加回，避免反复为已知位置的自身预测付费。

## 一份虚拟高斯

将[块差的红外论证](infrared.md#另读一次块差)应用于 $D_r$。任意资料 $F$ 满足
$$
 \begin{split}
          \mathbb E\|D_r\mathbb E[H\mid F]\|^2&\le C r^2 I(H:F),\\
          N^{-1}\mathbb E\|\mathbb E[H\mid F]\|^2
                           &\le C\left[L^{-1}+(I(H:F)/N)^{1/3}\right].
 \end{split}                                                        \tag{2}
$$
第二式只用格点两点 $G(x)\le C/(1+|x|)$，故在所引文的二范数求和中直接取 $d=1/2$。不涉及四阶插值。
将各块二分直到单格，得到 $D_r$ 在 $1\le l\lesssim r$ 的二进尺度上的正交分解。记其中一层为 $Q_l$，是边长约 $l$ 的子块均值与上一级均值的差。一致有
$$
          \mathbb E\|Q_l H\|^2\le C N/l .
$$
用相同的红外估计，$Z=l^{-1}Q_l H+W$ 有与维数无关的次高斯二次型上界，$W$ 是独立标准高斯。用熵变分及 $E$ 在给定 $H$ 后的条件独立，
$$
      \mathbb E\|Q_l\mathbb E[H\mid E,Y,\pi]\|^2
              \le C l^2 [I(E:H)+I(Z:Y,\pi)] .                      \tag{3}
$$

估计最后一项时不带 $E$。先给 $Z$，再按确定的编号顺序每次选出一个位置并立即给出答案。未选位置没有用来生成已有记录，故本点在余位中仍均匀。参考为同样的计划和各自独立的 $\nu_{Dj}$。记 $\mathcal F$ 是当前选择以前的资料，$a_i=\mathbb E[s_i\mid\mathcal F]$。本次相对熵在给定位置 $x$ 时至多为 $u_D^2 w_{Dj}|a_x|^2$，位置没有熵代价。对余位平均，并用完整预测的条件 Jensen，平均至多为
$$
         C\lambda w_{Dj}\sum_{i\in D}
                        \mathbb E|\mathbb E[s_i\mid Z,Y,\pi]|^2 .
$$

故 $I(Z:Y,\pi)\le C\lambda\mathbb E\|\mathbb E[H\mid Z,Y,\pi]\|^2$。又
$$
                  I(H:Z,Y,\pi)\le C N(l^{-3}+\lambda),
$$
前项用高斯信号的平均能量，后项逐位以给定 $H$ 后的 $\chi^2$ 计算。因 $\lambda r^3\lesssim1$，由 (2) 得
$$
                 I(Z:Y,\pi)\le C N\lambda/l .
$$
在 (3) 对各二进尺度求和，得到
$$
        \mathbb E\|D_r\mathbb E[H\mid E,Y,\pi]\|^2
               \le C\left(r^2 I(E:H)+N\lambda r\right).            \tag{4}
$$
这就完成了 (1)。

最后，(4) 对 $Y$ 换成各点标准高斯加 $\sqrt\lambda s_i$ 后同样成立。这时没有计划，逐点相对熵用[单点界 (1)](infrared.md#结果)，只多出 $C N\lambda^2$，被 $C N\lambda/l$ 吸收。对原格高斯的正交块平均压缩，按[正交补导数 (9)](digit.md#遗忘排列后的实际通道)积分，保留 $E$ 的参考补回代价也至多为
$$
                    C\left(\lambda r^2 I(E:H)+N\lambda^2 r\right)    \tag{5}
$$
的相对熵。因此扩大分块时，噪声引入的误差仅随边长一次增长。
