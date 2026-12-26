# 正纵场中横向李杨根和不带对数的质量上界

**研究定理，推导待复核。** 三维最近邻铁磁 XY，普通耦合 $b>0$，纵场 $h\ge0$ 的权为 $\exp(h\sum X_i)$，$X_i=\cos\theta_i,\ Y_i=\sin\theta_i$。取全格自由耗尽。$h=0$ 时只取 $b<\beta_\chi$，$h>0$ 时也允许 $b\ge\beta_\chi$。记
$$
      K(i,j)=\langle Y_iY_j\rangle_{b,h},\qquad
      \chi_T=\sum_j K(0,j),\qquad M=\langle X_0\rangle_{b,h}.
$$
$m_T$ 是[横向整层和的指数率](../../../ising-to-o-n/work/lee/screen.md#屏蔽判据)。在 $h=0$ 时 $m_T=m_{\rm ax}(b)$，$\chi_T=\chi(b)/2$。沿用[热力学李杨边](slit.md) $\alpha_b$ 的原格单位，$b\ge\beta_\chi$ 时置 $\alpha_b=0$。

## 结论

令 $\ell=\max(1,\lceil m_T^{-1}\rceil)$。有绝对常数 $c>0$ 使
$$
             \boxed{\qquad
                 (\alpha_b^2+h^2)\,\chi_T\ell^3\ge c.
                \qquad}                                            \tag{1}
$$
特别地，对每个 $b\ge\beta_\chi$，当 $h\downarrow0$，
$$
                   m_T(b,h)^3\le C h M_b(h).                        \tag{2}
$$
这去掉了[由化学势增压所得上界 (6)](../../../ising-to-o-n/work/lee/series.md#化学势压强与横向质量)的对数。取 $b=\beta_\chi$，再有 $m_T(b,h)\le C h^{2/5}$。不要求标准柱曲率上界。这里得到的是质量的**上界**，尚缺[推出柱曲率界所用的反向](../../../ising-to-o-n/work/lee/screen.md#屏蔽判据)。

以下把长度单位 $r\ge1$ 取为整数，磁场单位 $\zeta>0$，设
$$
             r m_T\ge a>0,\qquad
       \zeta^2 r^3\chi_T\le B,\qquad 0\le h/\zeta\le B .             \tag{3}
$$
命题中的常数允许依赖 $a,B$。对任意有限点集 $A$，记
$$
       Z_A(z)=\left\langle
                 \exp\left(\zeta z\sum_{i\in A}Y_i\right)
                         \right\rangle_{b,h}.
$$
则 $Z_A$ 的根都在虚轴，且 $|z|\le c(a,B)$ 时无根。若 $A\subset D$，按重数排列的第 $j$ 个正虚根在 $D$ 上的高度至多为在 $A$ 上的高度。以全格齐次增压作为大立方体极限，全部根的相应支撑上端由下文 (9) 给出。[端点质量的装箱论证](packing.md)还会给有限支撑到全格的误差和近端测度的下界。

## 对横向变量的稳定性和逐根比较

在有限自由图上，用[双荷稳定逼近](../../../ising-to-o-n/work/lee/response.md#单点谱表示)的每点有限乘积和普通非负边算子。把两个荷变量代成 $h+u_i,h-u_i$，对应纵场 $h$ 和横场 $\pm\mathrm i u_i$，整体符号无关。所得多项式为实系数，且在所有 $\operatorname{Im}u_i>0$ 时非零。确实，把两种荷变量分别乘 $-\mathrm i,\mathrm i$，不改变任何单项式，因为每项的两种荷数相同。新变量的实部都是 $\operatorname{Im}u_i$。令任意点集以外的 $u_i$ 为零仍稳定，由 Hurwitz 及原点非零即得。把余下全部 $u_i$ 取为 $\zeta v$，得到实偶多项式，全部根为实数。

令 $A\subset D$。在 $D$ 上取 $u_i=\zeta(v+w\mathbf1_A(i))$，外面取零。关于 $v$ 的次数为总次数，最高次齐次项正比于
$$
                 v^{2k|D\setminus A|}(v+w)^{2k|A|},
$$
这里每点截断到 $k$ 个因子。确实在 $D$ 上达到最高次时，不能有任何边算子的微分落在这些点上，外部剩下正的常数。固定实 $w$ 时关于 $v$ 只有实根，齐次化后沿 $v$ 双曲。由[确定表示的同一用法](equation.md#任意横向轮廓的导数上界)，除以常数项后可写成
$$
       \frac{\det(C+v I+w P)}{\det C},
                \qquad C=C^{\mathsf T},\quad P=P^{\mathsf T}.
$$
由最高项，$P$ 是正交投影。取 $w=0$ 时，正根的负倒数为 $C^{-1}$ 的负本征值。取 $v=0$ 时同样的量为 $P C^{-1}P$ 在投影像中的负本征值，由 $\det(I+w C^{-1}P)$ 读出。压缩的第 $j$ 小本征值不小于原矩阵的第 $j$ 小本征值。故 $D$ 上第 $j$ 个正根至多为 $A$ 上相应的根。

先送有限乘积，再将固定支撑的图送至全格。均由局部一致收敛及按重数的零点收敛传递，缺少的根按无穷大处理。全格在固定支撑上的极限由余弦矩的 Ginibre 单调性和有界性给出。对 $Z_A$，有限支撑保证指数型，故按[偶函数乘积](../../../ising-to-o-n/work/os/gaussian.md#leeyang-的单方向约束)有
$$
    Z_A(z)=\prod_j(1+s_{A,j}z^2),\qquad
    s_{A,j}\ge0,\qquad
    s_{A,j}\le s_{D,j}\quad(A\subset D) .                            \tag{4}
$$
$s_{A,j}$ 是相应正虚根高度的倒数平方，按不增排列。于是若 $P_0$ 在所有相关根的坐标区间上非负且不减，则
$$
        \sum_j s_{A,j} P_0(s_{A,j})
                \le \sum_j s_{D,j} P_0(s_{D,j}) .
$$
这里不需要同一个矩阵同时表示多于两个集合。

## 正交场的重叠比较

记 $p_k(A)=\sum_j s_{A,j}^k$，$\sigma_A=\sum_j s_{A,j}\delta_{s_{A,j}}$，$p_1(A)=\sigma_A([0,\infty))$。$P_A=\log Z_A$ 在零处取零。由 (3) 和正谱尾，
$$
 \begin{aligned}
      p_1(A)&=\tfrac12\zeta^2\sum_{i,j\in A} K(i,j)
                                             \le C |A|/r^3,\\
      \sum_{|j|_\infty\ge d}K(0,j)&\le 6\chi_T e^{-m_T d},\qquad
                                      M=h\chi_T.                    \tag{5}
 \end{aligned}
$$
几何尾逐轴使用[整层正谱及 Ward](../../../ising-to-o-n/work/lee/screen.md#屏蔽判据)。对 $A=A_1\cup A_2$，$A_{12}=A_1\cap A_2$，设两片独有部分的距离为 $d$，$\max(1,|A|/r^3)\le N$。则
$$
       D=P_A+P_{A_{12}}-P_{A_1}-P_{A_2},\qquad
              |D(x)|\le C e^{-a d/r}\qquad(|x|\le c/N,\ x\in\mathbb R).
                                                                    \tag{6}
$$
确实先取 $x\ge0$。在公共部分放横场 $\zeta x$，两侧独有部分的横场分别从零积到 $\zeta x$。各中间表为 $0\le w_i\le\zeta x\mathbf1_A(i)$，由[任意实向场的协方差 (4)](../../../ising-to-o-n/work/xy-cft/arm/axis.md#任意实向场的协方差)，
$$
       |\operatorname{Cov}_{(h,w)}(Y_i,Y_j)|
          \le 2^{4\sum_l w_l M}\,K(i,j)
          \le e^{C x N} K(i,j).
$$
这先在有限图成立，再在固定支撑上送至全格。最后用 $\zeta r^3 M=(h/\zeta)\zeta^2r^3\chi_T\le B^2$。故混合积分至多 $C x^2 N e^{C xN-a d/r}$，负数情形由对称性即得。没有假设已有横场后两点还随加场下降。

在 $|z|\le c/N$，(4)、(5) 给每份 $|P|\le2|z|^2 p_1\le C$。上下半盘的两常数估计传递 (6) 到半径一半处，Cauchy 在原点读系数，给出
$$
 \left|p_k(A)+p_k(A_{12})-p_k(A_1)-p_k(A_2)\right|
              \le C k (C N)^{2k} e^{-c d/r},\qquad k\ge1 .         \tag{7}
$$
特别允许 $A_1,A_2$ 不交。这里小盘随总体积缩小，后文只会对距离足够大的两片用 (7)。

## 一致无零盘

取 $n=1+r^{-1}\sum_{i=1}^3\operatorname{diam}\operatorname{proj}_i A$。在最长方向按前、后各四分之三作重叠分片，得子径至多 $\rho n$，$\rho<1$ 固定，独有部分的距离至少 $c n r$。只在 $n$ 大时操作，空部分可直接省略。此时 $N\le C n^3$，取 $k=\lceil\log^3(2+n)\rceil$ 后，(7) 的右端至多一。由 $s_{A,1}^k\le p_k(A)\le s_{A,1}^{k-1}p_1(A)$，丢弃交集的非负幂和，可得
$$
       \log\max(1,s_{A,1})
         \le \max_{i=1,2}\log\max(1,s_{A_i,1})
                                     +C/\log^2(2+n).
$$
沿较大的子表继续，余项按几何径可和，小径由 (5) 起步。这就是[同向表上的最近根递推](zero.md#从幂和到最近零点)，现在用于正纵场中的横向探针。故
$$
                    s_{A,j}\le B_0(a,B)                             \tag{8}
$$
对所有 $A,j$ 成立。可把 $B_0$ 取至至少一。

## 齐次极限和真实支撑

令 $Q_L$ 为边长 $L$ 的格点立方体，$n=L/r$。则 $n^{-3}\sigma_{Q_L}$ 弱收敛到紧支撑测度 $\lambda$，满足
$$
 \begin{aligned}
 F(z)&=r^3[P_\infty(b,\sqrt{h^2+\zeta^2z^2})-P_\infty(b,h)]
            =\int\frac{\log(1+s z^2)}s\,d\lambda(s)
                                                  \quad(z\in\mathbb R),\\
               \sup\operatorname{supp}\lambda
                      &=\frac{\zeta^2}{\alpha_b^2+h^2}.             \tag{9}
 \end{aligned}
$$
首行在 $s=0$ 取连续值。先固定 $b,r,h,\zeta$。由 (5)、(8) 可抽测度极限。取实 $z$，删去跨越盒边界的键对 $\log Z_{Q_L}(z)$ 的改变量至多 $C b L^2$。盒内统一旋转后即得所写的两个增压之差，再用 (4)。紧区间测度由零处的各阶系数唯一决定，所以整列收敛。

当 $b<\beta_\chi$ 时，按[原格热力学测度](slit.md)将其坐标 $s$ 换成 $\zeta^2 s/(1+h^2 s)$，权乘 $r^3\zeta^2/(1+h^2 s)$，即得第二行。当 $b\ge\beta_\chi$ 时 $h>0$。在齐次有限自由盒直接用零场起的纵向李杨乘积，每个新坐标为 $\zeta^2/(\alpha_j^2+h^2)$，$\alpha_j$ 为齐次原格正虚根高度。测度总质量至多 $r^3\zeta^2/(2h)$，故在固定参数下也可作紧区间极限，得到同一 $\lambda$。支撑上端至多 $\zeta^2/h^2$。若严格较小，则每点增压作为外场平方 $x$ 的函数，在 $x=0$ 附近导数有界。确实有限盒积分在任意 $x>0$ 上的分母 $1+(x-h^2)s/\zeta^2$ 一致离开零，故积分表示可先传给全体 $x>0$，再用严格上端界把导数延至零。另一方面，$M_b(\sqrt x)/\sqrt x$ 在 $x\downarrow0$ 时趋于无穷。固定任意自由小盒，齐次磁化按增边不减，以该盒中心的响应作下界，先送场至零再增盒即得。这里用到 $\beta_\chi$ 处的[自由磁化率发散](../../../ising-to-o-n/work/infrared/scale.md)。正轴上压力导数等于磁化，由有限盒内点夹逼或李杨表示即可。矛盾证明 (9)。

最后取 $r=\ell,\ \zeta=(\chi_T\ell^3)^{-1/2}$。若 $h\ge\zeta$，(1) 已成立。否则 (3) 可取 $a=B=1$，(8)、(9) 给 (1)。当 $b\ge\beta_\chi$，有 $\alpha_b=0$ 且 $h^2\chi_T=h M\le h$，故 $h$ 充分小时 $\ell>1$，(2) 随即成立。临界自由态由 (5) 将 $\chi_T$ 截在 $C\ell$ 内，再用 $2K\le G_{\beta_\chi}$ 和[盒和红外上界](../../../ising-to-o-n/work/infrared/scale.md)得 $\chi_T\le C\ell^2$，从而 $1\le C h^2\ell^5$。这给出所称 $2/5$ 次幂。
