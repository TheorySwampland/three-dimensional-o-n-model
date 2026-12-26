# 两套有噪记录的面积律

三维 $\beta_\chi$ 全格零场自由 XY，假设标准柱曲率一致有界。沿用[原格谱和](bulk.md)，在全格给定真实逐点高斯
$Y_x=\sqrt\lambda\,s_x+W_x$，$0<\lambda\le1$。记
$$
     f(z)=\frac{z^2}{1+z},\qquad
     d(\lambda)=\sum_{j\ge0}2^{-3j} f(\lambda X_{2^j}),
            \qquad l_\lambda=\max(1,d(\lambda)^{-1/3}).
$$
级数收敛，用[任意两尺度上幂](../smoothing/scale.md)。$l_\lambda$ 用全部原格点二点给定，不必有幂次渐近。以下为研究推导，待复核。

## 上界

记 $Q_R$ 为原格立方体。以下取 $H$ 为全格，$E$ 为空。也可取 $H$ 为格边与 $L$ 同阶的固定比例壳或长方体，$Q_R\subset H$，$E$ 为离 $H$ 至少 $cL$ 的内外两端真角。常数可依赖柱曲率界。
$$
   \boxed{\quad
        I(Y_{Q_R}:Y_{H\setminus Q_R},E)\le C(1+R/l_\lambda)^2 .
      \quad}                                                       \tag{1}
$$
在有限报告区情形，$Q_R$ 可以偏心或接触 $H$ 边缘。若不给 $E$，右侧还可换为
$$
                  C\min\{(R/l_\lambda)^3,(R/l_\lambda)^2\}.
$$

先给出两个几何估计。若 $1\le w\le R/2$，有
$$
      I(s_{Q_{R-w}}:s_{Q_R^c})\le C(R/w)^2 .                       \tag{2}
$$
事实上在宽度 $w$ 的中间位置切开，把两端各减至一张真格层，再用[两侧自由图的扭转界 (2)](../../ising-ii/annulus/twist.md#有限图定理)。每张界面分成至多 $C(R/w)^2$ 个格边 $\asymp w$ 的小片，每片到另一端的扭转至多常数，用[固定比例分片](layer.md#次线性熵)与标准柱曲率界。$w$ 有界时直接沿切边估计，仍为同阶。

其次对每个 $x\in Q_R$，有
$$
         \lambda\mathbb E|\mathbb E[s_x\mid E,Y_H]|^2
                          \le C\big(d(\lambda)+R^{-3}\big).         \tag{3}
$$
在有限 $H$ 的情形，先用[任意线性报告的谱估计](spectrum.md#报告相对熵)及[真协方差谱和](bulk.md#谱求和和逐点下界)，全表的相对熵与 $\lambda$ 乘全表预测平方和均至多 $C |H|d(\lambda)$。给 $E$ 后至多增加常数，因为 $I(E:s_H)\le C$，对预测上界先将精度加倍再用凸性。按[整组平移](thin.md#逐点而非体积均值)对两端和报告区同时扩大，保留正比例间隙，得逐点上界 $C(d(\lambda)+L^{-3})$。$L^{-3}\lesssim R^{-3}$，即得 (3)。不给 $E$ 时无需加常数，先扩大到任意有限立方体，再按真实条件均值鞅取全格报告。注意 $E$ 与被观测区域之间有空隙。没有将全格弱观测和紧贴它的额外整张外部真角同时代入 (3)。

令 $I_0=Q_{R-w}$，$J=Q_R\setminus I_0$，$Z=(Y_{H\setminus Q_R},E)$。按链式公式，
$$
      I(Y_{Q_R}:Z)
        \le I(s_{I_0}:s_{Q_R^c})+
              \mathbb E D_{\rm KL}(\mathcal L(Y_J\mid Z,Y_{I_0})
                                                      \Vert\gamma_J).
$$
第一项用 (2)。第二项按[删片公式](bulk.md#删片)从零加回 $J$ 的精度，再用 (3) 及条件平均收缩，至多 $C R^2 w(d(\lambda)+R^{-3})$。$l_\lambda\le R/2$ 时取 $w=\lfloor l_\lambda\rfloor$ 即得 (1)。否则直接取 $J=Q_R$，只用第二项。此时不给 $E$ 的版本可删去 $R^{-3}$ 项，得所列三次幂。

## 面积阶下界

若另有[非零全格距磁极限](../endpoint/strict.md)，则对 $R\ge C_0 l_\lambda$ 有
$$
         I(Y_{Q_R}:Y_{Q_R^c})\ge c(R/l_\lambda)^2 .                \tag{4}
$$
只须给立方体一个面外侧与该面相邻的 $O(l_\lambda)$ 层弱观测。这里 $\ell^2$ 的二次型上界要用有号测试，直接对所有小块的系数取绝对值会丢失所需的阶。

确实按[全列尺度](bulk.md#全格距极限下的尺度)，取 $r=\min\{s:X_s\lambda\ge1\}$，有 $r\asymp l_\lambda$，$\lambda X_r\asymp1$。用二进求和从原文有限上限延至无穷，尾部用 $X_R/X_r\lesssim(R/r)^\nu$。在面两侧分别取边长 $r$ 的对齐格盒，每对盒在法向相邻。每组取两对，中心沿切向相距 $K_0 r$，其中 $K_0$ 为足够大的固定整数。各组放在互不交的边长 $4K_0r$ 的大盒中，大盒排满面内一个固定比例的方片。有 $n\asymp (R/r)^2$ 组。

对第 $i$ 组，内侧两盒的第一分量报告和作差再乘 $r^{-3/2}$，记为 $U_i$。外侧两个对应盒按同一顺序作差，记为 $V_i$。按轴向二点正则变化及立方比较，在固定 $O(r)$ 距离内二点下界为 $cX_r/r^3$。在相距至少 $(K_0-2)r$ 的两盒之间，二点上界为 $C K_0^{\nu-3}X_r/r^3$。故取 $K_0$ 大有
$$
                 \mathbb E U_i V_i\ge c\lambda X_r\ge c'>0 .
$$
且 $\mathbb E V_i^2\le C$，按二点行和即得。

对任意实向量 $v$，有
$$
                   \log\mathbb E e^{v\cdot U}\le C'|v|^2 .
$$
各组信号的系数在各自大盒内和为零，二范数为 $\sqrt{2\lambda}\lesssim X_{4K_0r}^{-1/2}$，盒子固定倍数放大后重叠有界，故用[零和窗的有号估计 (3)](../smoothing/signed.md#跳过磁化率几乎不变的尺度)再加独立高斯即可。按条件相对熵变分和 Cauchy，
$$
        I(U:V)\ge c\sum_i\mathbb E|\mathbb E[U_i\mid V]|^2
                 \ge c\sum_i\frac{(\mathbb E U_i V_i)^2}
                                      {\mathbb E V_i^2}
                 \ge c'n .
$$
由资料处理得 (4)。若 $r$ 有界，同样下界使用有限距离二点的严格正性。

面积律估计的是两套**相邻**的弱观测。下界由近面模式给出，不能据此推出留正间隔两端的残余信息有正下界。
