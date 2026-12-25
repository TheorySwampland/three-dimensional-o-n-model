# 临界 XY 的任意边界经稀疏无限观测后等价

研究推导，待复核。三维最近邻 XY，$0<\beta\le\beta_c$，$\pi$ 取零场平移不变参考态，$\eta$ 可为任意 Gibbs 态。写 $G(i,j)=\pi(s_i\cdot s_j)$。取非负强度 $v_i<\infty$。在各点加独立标准二维高斯 $g_i$，记录
$$
           Y_i=\sqrt{v_i}\,s_i+g_i .
$$
记记录律为 $\rho_\eta$，全部噪声的乘积律为 $\gamma$。这里取真实自旋作为输入，与[割边处的高斯插值](../interface/fisher.md)使用不同记录。

## 仅需核的平方和有限

假设
$$
                A^2=\sum_{ij}v_i v_j G(i,j)^2<\infty .
$$
则 $\rho_\eta$ 与 $\gamma$ **相互绝对连续**。$\rho_\eta$ 的密度在每个有限 $L^q(\gamma)$ 中，范数上界与 $\eta$ 无关。更精确地，若仅在集合 $U$ 上记录，写 $A_U^2$ 为相应的双和，$A_U<1$ 时有
$$
 \boxed{\quad
        \int \left(\frac{d\rho_{\eta,U}}{d\gamma_U}-1\right)^2d\gamma_U
                    \le \exp\{A_U^2/(4-A_U^2)\}-1 .
       \quad}                                                       \tag{1}
$$
因此对 $1<p<3/2$ 满足[严格幂 (1)](../xy/endpoint.md)，可取任一固定的
$$
              v_i=C (1+|i|_\infty)^{-2+\delta},
                        \qquad 0<\delta<p-1 .
$$
在 $U=Q_R^c$ 有 $A_U^2\le C' R^{-2(p-1-\delta)}$。确实按两点较远者的距离 $r$ 作二进分段。两点离原点均与 $r$ 同阶时，先对一端固定后用距离至多 $4r$ 上的 $\sum G^2\le Cr^{3-2p}$。另一种情形下，两点距离与 $r$ 同阶，直接用 $\sum_{|i|\le2r}v_i\le C r^{1+\delta}$。分段和收敛。故即使在每个大环带中，强度比半径的负二次幂多一个严格的幂，这些外部记录的分布仍然一致趋近纯噪声的分布。

## 二阶矩

先取 $U$ 有限，记密度 $f$。对 $s,t$ 独立同律的两份 $\eta$，有
$$
    \int f^2 d\gamma
       =\mathbb E_{\eta\otimes\eta}\exp\sum_{i\in U}v_i s_i\cdot t_i
       \le\mathbb E_{\pi\otimes\pi}\exp\sum_{i\in U}v_i s_i\cdot t_i .
$$
因为右端指数化后有绝对可和的非负系数 Fourier 展开，每项比较的是同一个荷的模平方。零磁化下的[任意外角比较](../../../ising-to-o-n/work/lee/phase/exterior.md#对-gibbs-态的推论)足够，连同总荷不为零的情形。令 $Z_i$ 是中心圆复高斯，$\mathbb E Z_i\bar Z_j=G(i,j)$，另取独立同律的 $W$。由[自由态复 Wick 界](../../../ising-to-o-n/work/sector/matching.md)，对指数中两份自旋都可逐单项式以 $Z,W$ 替换，得到上界
$$
 \begin{aligned}
  \mathbb E\exp\sum_{i\in U}v_i\Re Z_i\bar W_i
      &=\det(I-T_U^2/4)^{-1},\\
      T_U&=\operatorname{diag}(\sqrt v)\,G\,\operatorname{diag}(\sqrt v)
                                \quad\text{限制在 }U .
 \end{aligned}
$$
事实上展开时两根复荷各有系数 $v_i/2$，圆高斯的相应矩是全部正负荷的配对之和。可先比较偶阶，再用独立共同反号及 $\cosh$ 的非负级数求和。先积去 $W$ 再对角化即得行列式。$\|T_U\|_{\rm HS}^2=A_U^2$，对数上界为 $A_U^2/(4-A_U^2)$，即得 (1)。

任一固定整数 $q\ge2$ 的密度矩等于 $q$ 份输入之间全部 $\binom q2$ 个两两作用的指数平均。Hölder 后只需对强度 $\binom q2 v$ 使用 (1)。将有限个中心点的强度先删去可使上述条件成立，恢复它们最多另乘 $\exp(\binom q2\sum_{\rm 删去处}v_i)$。因此沿有限集穷竭的记录密度鞅在每个有限阶上均有界，给出无穷记录的密度并保留 (1)。

若只对任一有限子集再给出记录，给定其它记录后它的密度是以条件自旋为随机均值的平移高斯混合，相对于对应的标准高斯处处正。因此无穷记录密度的正集，模 $\gamma$ 零集，能对每一有限集只按该集外的坐标来读。这一事件在独立高斯下的概率只能为零或一，且密度积分为一，故为一。

## 在同一份随机场上留下不同 Gibbs 态

若有另一份 $\eta\perp\pi$，给定同一个 $Y$，记两份自旋后验为 $\eta^Y,\pi^Y$。对 $\gamma$ 几乎每份 $Y$，这是同一最近邻图上有实向量场
$$
                            b_i=\sqrt{v_i} Y_i
$$
的两份互相奇异 Gibbs 态。事实上每处的 $\exp(-v_i |s_i|^2/2)$ 为常数，因此在有限窗对原有 Gibbs 核只要乘入实际的线性项。对两份原态的分离事件作条件期望，仍由相互绝对连续得到同一份记录下几乎处处的分离。这个推论允许把 $Y$ **直接按独立标准高斯取样**。故只要能证明此类独立无界实场中有正概率唯一，就能排除原图的全部异态。

还有
$$
 \boxed{\qquad
        \sum_i v_i\big(|\eta^Y s_i|^2+|\pi^Y s_i|^2\big)<\infty
                       \qquad \gamma\text{ 几乎处处}.
       \qquad}                                                     \tag{2}
$$
为见此，先在有限记录集上把所有强度乘同一个 $\lambda$，记相对标准高斯的熵为 $D(\lambda)$。由[高斯观测的导数](../anisotropy/noise.md#观测的信息量)，或将每处输入先乘 $\sqrt{v_i}$ 再应用该式，
$$
      \frac12\sum_{i\in U} v_i
       \mathbb E_{\rho_\eta}\big|\mathbb E_\eta(s_i\mid Y_U)\big|^2
                          \le D(2)-D(1) .
$$
这里条件期望用包括噪声的联合律。上界一致有限，由强度 $2v$ 时的二阶密度矩立即得到。对每个固定位置用鞅收敛，再取非负和的下极限，最后利用两种记录律的等价性，得到 (2)。仅凭这个加权平方和，还不能断言两份随机场后验相同。
