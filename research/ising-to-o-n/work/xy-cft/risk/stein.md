# 逐点高斯观测的条件熵与交错号

采用[预留空盒](reserve.md)的三维自由 XY，$\beta=\beta_\chi$，$N\asymp L^3$，$L^{1/3}\le r\le cL$。给定距 $H$ 大于 $K\log(2L)$ 的所有真角及内域中空盒外的全部交错号，合记为 $X$。完整报告为 $Y=\sqrt\lambda S+W$，其中 $S$ 串接 $H$ 上的二维自旋，$W$ 为独立标准高斯。比较报告 $T$ 在给定 $X$ 后为分块独立高斯，均值 $\sqrt\lambda\, m^*$，协方差 $I+\lambda C^*$，两者仅由各块邻域的交错号计算。以下为研究推导，待复核。

## 对任意先验混合的估计

对任意只由 $X$ 生成的记录 $U$，令
$$
     D_U(Z)=\mathbb E_U D(\mathcal L(Z\mid U)\| \gamma),
$$
$\gamma$ 是同维标准高斯。允许 $U$ 考虑额外独立随机性，也允许不给资料。在 $0\le\lambda\le L^{-1}$ 上，任给 $B>0$，取足够大的局部半径常数，有
$$
 \boxed{\quad
       |D_U(Y)-D_U(T)|
              \le C_B N\log^6(2L)(\lambda^3+\lambda^2/r)
                                                     +C_B L^{-B}.
        \quad}                                                     \tag{1}
$$
上界还对几乎每个固定的 $U$ 成立。因而 $I(U:Y)$ 与 $I(U:T)$ 的差至多为右边两倍；若 $U=(A,B')$，则 $I(A:B'\mid Y)$ 与 $I(A:B'\mid T)$ 的差至多为右边六倍，只需 $I(A:B')$ 有限。这些代价不含端点字母数和两端间的互信息，也无须全格距极限。

总变差近似本身不足以给出 (1)。下面直接处理报告对数似然对原格分量的前三次导数。

## 两种对数似然

在 $U$ 的每个固定值下，以 $p,q$ 分别表 $Y,T$ 的混合密度，相对 $\gamma$。密度处处正，故
$$
     \int(p-q)\log q\,d\gamma
           \le D(p\gamma\|\gamma)-D(q\gamma\|\gamma)
           \le \int(p-q)\log p\,d\gamma.                            \tag{2}
$$
两端分别用到 $D(p\gamma\|q\gamma)$ 及逆向相对熵非负。

写 $w=C_1\lceil\log(2L)\rceil$，常数充分大。对 $\varphi=\log p$ 或 $\log q$，以及 $j=1,2,3$，有逐项导数界
$$
      \max_{i_1,\ldots,i_j}|\partial_{i_1}\cdots\partial_{i_j}
                                      \varphi(y)|
       \le C_j \lambda^{j/2}\big(1+\sqrt\lambda\,w^3\|y\|_\infty\big)^j.
                                                                    \tag{3}
$$
具体地，若取 $Y$，混合前只须考虑给定真自旋的高斯平移，对数密度梯度逐项为 $\sqrt\lambda S_i$，更高导数为零。取 $T$ 时，先给定 $X$，令 $M=I+\lambda C^*$，梯度为
$$
                  \sqrt\lambda M^{-1}m^*+(I-M^{-1})y.
$$
二阶导数为 $I-M^{-1}$，三阶导数为零。因 $C^*$ 的最大绝对行和为 $O(w^3)$，几何级数给 $I-M^{-1}$ 的同一行和为 $O(\lambda w^3)$。这里二阶导数单项还满足 $O(\lambda)$，因为 $C^*$ 的单项有界而 $M^{-1}$ 的绝对行和有界。对密度先求导再除回该密度，所得为各分量相应比值的后验平均。按对数微分的前三阶公式即得 (3)。在下文所有插值中，右侧括号的固定次数矩一致有界；各项有界平移外只用到方差一致有界的 $2N$ 个高斯的最大值。

## 先换成匹配的整张高斯

以下先固定 $X$，在相应原格条件律下记
$$
       m=\mathbb E S,\qquad V=S-m,\qquad C=\mathbb E VV^{\mathsf T}.
$$
取独立高斯 $G\sim\mathcal N(0,C)$，与 $V,W$ 独立。$C$ 可退化。令
$$
       y_z=W+\sqrt\lambda(m+\sqrt z V+\sqrt{1-z}G),
                                      \qquad 0\le z\le1.
$$
对 $0<z<1$，高斯分部积分给
$$
    \frac{d}{dz}\mathbb E\varphi(y_z)
       =\frac{\sqrt\lambda}{2\sqrt z}
          \sum_i\left(\mathbb E V_i\varphi_i(y_z)
             -\sqrt{\lambda z}\sum_j C_{ij}
                                \mathbb E\varphi_{ij}(y_z)\right).    \tag{4}
$$
下标表偏导。有限维中 (3) 允许微分和积分。

对每个 $i$ 取 $D_i,D'_i$ 为半径 $6w,13w$ 的邻域，与 $H$ 相交并包含两种分量。记 $h=\sqrt{\lambda z}$，$y^{-D}=y_z-hV_D$，减去所列分量，其它不变。按[小盒外的完整符号带](reserve.md#包住一个点的完整符号带)，任取 $B_1$，加大 $C_1,K$ 后有以下三项估计。

* $V_i$ 与 $D_i$ 以外任意模至多一的真角函数协方差至多 $L^{-B_1}$。
* $j\in D_i$ 时，$V_iV_j$ 与 $D'_i$ 以外任意这样的函数协方差至多 $C' L^{-B_1}$。用半径 $[7w,8w]$ 或 $[10w,11w]$ 的一条无空点的完整带包住两点。
* $j\notin D_i$ 时 $|C_{ij}|\le C'L^{-B_1}$。

应用时可先固定 $W,G$，将待乘函数在其余自旋上的最大值提出，按 (3) 再平均，仍有相同的误差幂。

将 $\varphi_i(y_z)$ 在 $y^{-D_i}$ 一阶展开，得
$$
 \begin{aligned}
   \mathbb E V_i\varphi_i(y_z)
       &=h\sum_{j\in D_i}\mathbb E
                          V_iV_j\varphi_{ij}(y^{-D_i})\\
       &\qquad +O\big(\sqrt\lambda L^{-B_1}
                                +h^2w^6\lambda^{3/2}\big).
 \end{aligned}                                                      \tag{5}
$$
常数项用第一条，余项用三阶导数及 $|D_i|^2=O(w^6)$。将和式中的 $y^{-D_i}$ 改成 $y^{-D'_i}$，总费用 $O(h^2 w^6\lambda^{3/2})$。此时可用第二条将 $V_iV_j$ 换成 $C_{ij}$，再把导数中的点还原到 $y_z$，费用同阶加 $O(h\lambda w^3L^{-B_1})$。按第三条补齐 $j\notin D_i$ 的和。这就将 (4) 每一项括号控制为
$$
       C'\big(h^2 w^6\lambda^{3/2}
                    +(\sqrt\lambda+h\lambda N)L^{-B_1}\big).
$$
选 $B_1$ 充分大，积分 (4) 得
$$
             |\mathbb E\varphi(Y)-\mathbb E\varphi(y_0)|
                   \le C' N w^6 \lambda^3+C' L^{-B}.               \tag{6}
$$

## 切开各块

按[协方差局部化](reserve.md#二阶及三阶张量)，
$$
      \sum_i|m_i-m_i^*|\le C'N L^{-B_1},\qquad
      \sum_{ij}|C_{ij}-C_{ij}^*|
                  \le C'(Nw^4/r+N^2 L^{-B_1}).
$$
后一式只须数跨块的近邻对。沿 $y_0$ 与 $T$ 的高斯均值和协方差的线段插值。均值导数乘一阶偏导的期望，协方差导数乘二分之一二阶偏导的期望，后一步由高斯分部积分得到。用 (3) 得
$$
           |\mathbb E\varphi(y_0)-\mathbb E\varphi(T)|
                        \le C'N w^4\lambda^2/r+C' L^{-B}.            \tag{7}
$$
(6)、(7) 在给定 $X$ 下成立，而所测试的 $\varphi$ 始终取给定 $U$ 后的混合对数密度，常数对混合概率一致。按该概率积分再用 (2) 即证 (1)。互信息结论分别用 $I(U:Z)=D_U(Z)-D_{\emptyset}(Z)$ 和
$$
         I(A:B'\mid Z)=I(A:B')+I(A,B':Z)-I(A:Z)-I(B':Z).
$$
