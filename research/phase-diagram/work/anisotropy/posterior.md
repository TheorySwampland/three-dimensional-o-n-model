# 稀疏记录后均值和协方差的熵估计

**研究推导，待复核。** 取偶环面 $\Lambda=\mathbb T_L^3$、$V=L^3$、任意有限 $N\ge3$，各向同性铁磁球面，正紧区间内的齐次最近邻耦合 $\beta$，场为 $hX$，$0<h\le1$。用 $\mu$ 表示原律，$Y,W$ 是两根不同的横轴。记 $M=\mu X_0$。各点独立以概率 $p$ 加入 $S$，$h\le p\le1$。记录 $\mathcal R=(S,Y_S)$，定义
$$
 m_i=\mu(X_i\mid\mathcal R),\qquad
 K_{ij}=\mu(W_iW_j\mid\mathcal R),\qquad
 G_{ij}=\mu(W_iW_j).
$$
含记录的联合均值记作 $\mathbb E$。有
$$
 \boxed{\begin{aligned}
   h\,\mathbb E\sum_j K_{ij}^2
       &\le C p^{1/3}+\frac{2M}{hV},\\
   \Pr(m_i<M/2)
       &\le C p M^{-6}\log^2(2/p)+\frac{C}{M h V}
                \quad\text{若 }L\ge C M^{-2}\log(2/p).
 \end{aligned}}                                                       \tag{1}
$$
常数只依赖 $\beta$ 所在紧区间及 $N$。第一式的要点是条件协方差的大特征值占用记录提供的信息。第二式把稀疏记录对条件均值的影响放在梯度上估计，再在小块中用原律的高斯尾。没有按每一步揭示分别估计四次矩。

## 记录的信息量

令 $U=X$ 或 $U=W$ 表示整根坐标表，$\mu_U$ 为其原律，$\nu_U$ 为给定记录的条件律，$D_U=D(\nu_U\|\mu_U)$ 为相对熵。则
$$
                       \mathbb E D_U\le C p V.                       \tag{2}
$$
取 $S$ 确定。由互信息和相对熵的链式公式，
$$
 \mathbb E D_U=I(U;Y_S)\le
       \mathbb E D\big(\mathcal L(Y_S\mid U)\,\big\|\,\rho^{\otimes S}\big)
$$
其中 $\rho$ 是单点球面先验的 $Y$ 边缘。在右边按任意次序逐点展开。给定 $U_i=u$ 及别点全部自旋时，$Y_i$ 的条件律相对球面给定 $U_i=u$ 的投影律 $\rho_u$ 有一致上下界，因为单点作用有界。只保留 $U$ 和已记录的别点 $Y$ 时同样成立。故每项条件相对熵至多为
$$
       C+C\int |\log(d\rho_u/d\rho)(y)|\,d\rho_u(y).
$$
$\rho$ 密度正比于 $(1-y^2)^{(N-3)/2}$，$\rho_u$ 是密度正比于 $(1-v^2)^{(N-4)/2}$ 的 $v\in(-1,1)$ 乘 $\sqrt{1-u^2}$ 的律。因 $1-y^2\ge1-v^2$，上式至多 $C(1+|\log(1-u^2)|)$。它对 $U_i$ 可积且有统一界，同样由单点作用有界。故固定 $S$ 时为 $C |S|$ 的上界，平均即得 (2)。此步只用 $S$ 与原自旋独立及其平均大小。

## 非零频协方差

由[周期位移高斯支配](even.md#保留零频的二点上界)，对正交于常数列的任意实表 $v$，
$$
       \log\mu \exp(v\cdot U)\le
                       \tfrac12 v^{\mathsf T}[\beta(-\Delta)]^{-1}v, \tag{3}
$$
逆只取在上述正交补。$K$ 是条件协方差，因为给定记录仍关于 $W$ 反射对称。其元非负，给定 $W$ 以外坐标后看符号 Ising 即可。$X,W$ 平面的共同转动不改变所记录的坐标，故
$$
       h K\mathbf1=m,\qquad 0\le h K\preceq I.                        \tag{4}
$$
第二式是正半定性和最大行和界。

给定 $0<r\le1$，把非零频按 Fourier 半径是否小于 $r$ 分成低、高两块，投影分别为 $Q,P$，另记常数列投影为 $\Pi_0$。由 (3) 的二阶比较以及 $\mathbb E K=G$，有
$$
     V^{-1}\mathbb E\operatorname{tr}(Q K Q)\le C r,\qquad
     V^{-1}\mathbb E\operatorname{tr}(\Pi_0 K\Pi_0)=M/(h V).
$$
高频空间上记 $\Sigma=P[\beta(-\Delta)]^{-1}P$，有
$\|\Sigma\|\le C/r^2$，$\operatorname{tr}(\Sigma^2)\le C V/r$。以上晶格和可按[二进壳](noise.md#从高频的两份独立输入估计二阶矩)求和。固定记录后令 $B=P K P$，在高频空间作矩阵
$$
                T=\Sigma^{-1/2} B\Sigma^{-1/2}.
$$
对每个记录取 $T$ 的特征值大于 $4$ 的空间的正交投影 $E$。在原律应用 (3)，用这个固定投影空间上的独立标准实高斯写出正平方，即有
$$
          \log\mu\exp(\|E\Sigma^{-1/2}P W\|^2/4)
                       \le \tfrac12(\log 2)\operatorname{tr} E .
$$
由熵变分上界，
$$
    \tfrac14\operatorname{tr}(E T)
         \le D_W+\tfrac12(\log 2)\operatorname{tr} E,
       \qquad \operatorname{tr}(E T)\le C D_W.
$$
这里的 $E$ 在逐个后验同原律比较时可以依赖记录，未将它视为原取样时已知的确定量。把 $B$ 分成
$$
 B_1=\Sigma^{1/2}(I-E)T\Sigma^{1/2}\preceq4\Sigma,\qquad
 B_2=\Sigma^{1/2}E T\Sigma^{1/2},\qquad
                  \operatorname{tr} B_2\le C D_W/r^2 .
$$
两部分非负且均不超过 $B$。故
$$
  h\operatorname{tr}B^2
   \le 2h\operatorname{tr} B_1^2+2h\operatorname{tr}B_2^2
   \le C h V/r + C D_W/r^2 .
$$
对低频与常数列的合块记 $J=I-P$。因为 $K\succeq0$，
$\operatorname{tr}K^2\le 2\operatorname{tr} B^2+2\operatorname{tr}(J K J)^2$，可对 $K^{1/2}P K^{1/2}$ 与 $K^{1/2}J K^{1/2}$ 用平方范数。用 (4) 得
$$
      h\,\operatorname{tr}(J K J)^2\le\operatorname{tr} J K J .
$$
用 (2)，取 $r=p^{1/3}$，因 $h\le p$，得
$$
     \frac hV\mathbb E\operatorname{tr}K^2
              \le C p^{1/3}+\frac{2M}{hV}.
$$
由平移不变性即为 (1) 首行。

## 条件均值的短程和长程部分

由 (3) 和熵变分公式取 $v=\beta(-\Delta)m$，逐记录得
$$
            \tfrac\beta2\sum_{i\sim j}(m_i-m_j)^2\le D_X .          \tag{5}
$$
记 $m_{i,R}$ 为边长 $R\le L$、一个角在 $i$ 的立方块上 $m$ 的平均值。沿固定格路将该块各点与 $i$ 相连，望远镜后用 Cauchy、平移不变及 (2)、(5) 得
$$
               \mathbb E|m_i-m_{i,R}|^2\le C p R^2 .
$$
记 $\bar m$ 为全图均值。对 $m_{i,R}-\bar m$ 用条件 Jensen，指数矩受原自旋同一块差控制。由 (3)，它有方差参数 $C/R$ 的次高斯尾。具体地，块均值的 Fourier 乘子模至多一，非零频中半径小于 $1/R$ 的部分用壳求和得 $C/R$，其余用 $C R^2$ 的谱上界乘块均值权的平方和 $R^{-3}$。最后
$$
          \mathbb E|\bar m-M|^2\le
              V^{-2}\operatorname{Var}_\mu\sum_i X_i
                        \le M/(hV),
$$
由[纵横比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)和 $hG\mathbf1=M\mathbf1$。取 $R=\lceil C_0 M^{-2}\log(2/p)\rceil$，$C_0$ 足够大。对上述三项各在 $M/6$ 处估计尾概率，就得到 (1) 第二式。

## 带噪记录及带权平方和

换成 $\mathcal R=(S,U_S)$，$U_i=Y_i+\xi_i$，$\xi_i$ 独立标准实高斯。数据处理给 (2)，故 (1) 对带噪记录仍成立。此外用相同的块平均证明，对
$E_i=\{|m_i-M|>M/2\}$ 有
$$
   \Pr(E_i)+\frac1M\mathbb E[m_i\mathbf1_{E_i}]
       \le C p M^{-6}\log^2(2/p)+\frac{C}{MhV} .                     \tag{6}
$$
只需将第二式的偏差概率对 $M/2\le s\le1$ 积分，右端分别用
$C p s^{-6}\log^2(2/p)+ CM/(hV s^2)$。以下仍用带噪记录。

给 $0<r\le1$，令 $Q$ 是分块平均正交投影，块为边长在 $[1/r,3/r]$ 内的矩形盒，$L$ 足够大即可分割。取 $P=I-Q$，$t=h/p$。有两种平方和上界
$$
 \boxed{\begin{aligned}
    \frac hV\mathbb E\sum_{ij}\frac{(P K)_{ij}^2}{m_j+t}
                  &\le C p/r^2,\\
    \frac h{MV}\mathbb E\sum_{i\in D,j}(Q K P)_{ij}^2
                  &\le C p/r^2+C h/(M r)+\frac{C}{V r^2}.
 \end{aligned}}                                                       \tag{7}
$$
$D$ 取所有满足 $(Qm)_i\le2M$ 的整块之并，因而可依赖记录。

仍取 $\Sigma=P[\beta(-\Delta)]^{-1}P$，只在 $P$ 的像上取逆。由块 Poincaré 有 $\|\Sigma\|\le C/r^2$。具体地，对块均值为零的表 $g$，用
$$
         g\cdot u=g\cdot Pu
               \le C r^{-1}\|g\|_2\sqrt{u^{\mathsf T}(-\Delta)u},
$$
块内 Poincaré 可逐方向用一维望远镜再将方差张量化。用前面的熵论证，$B=P K P$ 的大特征值质量满足
$$
      \sum_{\lambda_k(B)>C_0/r^2}\lambda_k(B)\le C D_W/r^2.
$$
确实 $B_1\preceq C r^{-2} I$，在大于两倍此界的子空间上 $B$ 的迹至多为 $2\operatorname{tr} B_2$。$A=K^{1/2}P K^{1/2}$ 与 $B$ 有相同的非零谱，故任意正半定阵 $C_1$ 有
$$
        \operatorname{tr}(A C_1)
          \le C r^{-2}\,[\operatorname{tr} C_1+\|C_1\| D_W].        \tag{8}
$$
第一式取 $C_1=h K^{1/2}\operatorname{diag}(m+t)^{-1}K^{1/2}$。因 $K$ 元非负且 $hK\mathbf1=m$，故 $hK\preceq\operatorname{diag}(m)$，从而 $\|C_1\|\le1$。又 $\operatorname{tr} C_1\le h V/t=pV$。对 (8) 取均值即得所求。

第二式取 $C_1=(h/M) K^{1/2}Q\mathbf1_D Q K^{1/2}$，$\mathbf1_D$ 表示对角投影。$Q\operatorname{diag}(m)Q=\operatorname{diag}(Qm)Q$ 给 $\|C_1\|\le2$。各块的均值方差如上文的块差，加上零频即得
$$
         V^{-1}\mathbb E\operatorname{tr}(Q K Q)
                      \le C r+M/(hV).
$$
代回 (8) 得第二式。

最后，固定 $B_0>0$，记 $\ell=\log(2/h)$，若
$r\ell\le c_{B_0}M^2$，$L$ 随后充分大，则
$$
   \Pr\big(i\notin D\ \text{或}\ (Q K Q)_{ii}>C_{B_0} r\ell\big)
           \le C h^{B_0}+\frac{C}{MhV}.                              \tag{9}
$$
$Qm$ 用 (3) 的块差及零频方差即可。$(Q K Q)_{ii}$ 是该块 $W$ 均值的条件二阶矩，减去全图均值后用条件 Jensen 及 (3) 的次高斯尾得该条件二阶矩超过 $C_{B_0}r\ell$ 的概率至多 $h^{B_0}$。全图均值的条件二阶矩由 (4) 至多为 $1/(h V)$，再乘常数吸收即可。
