# 给定任意壁角的白报告非零谐波

**条件原格定理，研究推导待复核。** 三维最近邻零场自由 XY，$\beta_\chi$，假设 W 和 H。记
$$
       G(x)=E[s_0\cdot s_x],\quad \chi_s=\sum_{Q_s}G,\quad
       a_s^2=\chi_s/s^3,\qquad b_s^2=E[z_0^2\bar z_{se_1}^2],
            \qquad z_x=e^{\mathrm i\theta_x}.
$$
取 $1/2<\Delta<\nu<3/4$。$a_s,b_s$ 的正规变化指数为 $-\Delta,-D_2$，$2\Delta<D_2<3/2$，见[本荷单位](../channel/mesoscopic.md)。这里 $a_s$ 与该文轴距定义相差一个趋于正常数的因子。

任取 $R\ge 32s\ge32$，给定 $\partial Q_R$ 的任意真角 $\omega$，内部用原格 Gibbs 核。在 $Q_s$ 内给出
$$
        Y_x=\sqrt{t_x/\chi_s}\ s_x+N_x,\qquad
          0\le t_x\le t,\qquad N_x\sim\mathcal N(0,I_2)
$$
且噪声相互独立。记 $k_\omega$ 为给壁后的报告密度，参考 $\gamma$ 为相同维数的标准白噪声。令 $\Pi_m$ 表同时转动报告中所有两色向量的第 $m$ 个角 Fourier 投影，$\Pi_{\ge j}=1-\sum_{|m|<j}\Pi_m$。

## 结论

对任意固定 $1\le p<\infty$，记 $J_\nu=3/(3-4\nu)$。则
$$
 \boxed{\quad
 \begin{aligned}
   \|k_\omega\|_p+\|k_\omega^{-1}\|_p
                  &\le C_p\exp(C_p t^{J_\nu}),\\
   \|\Pi_{\ge 1} k_\omega\|_p
                  &\le C_p\exp(C_p t^{J_\nu})\,a_R/a_s,\\
   \|\Pi_{\ge 2} k_\omega\|_p
                  &\le C_p\exp(C_p t^{J_\nu})\,b_R/b_s .
 \end{aligned}
 \quad}                                                              \tag{1}
$$
各范数对 $\gamma$。比例与格距可同时变化，无需尺度比超过小盒半径的对数幂。这里控制的是给定强度白报告中的角型。首行还允许内部边强任意削弱，观测的 $s_x$ 改成 $p_x s_x$，$p_x\in[0,1]$。此时只须 $R\ge4s$，边界与内部的边也能削弱。

## 一次选出所需的接场端

取 $n$ 枚格点 $x_i\in Q_s$，可重合，令
$$
         d_i=\max\big(1,\min(s,\min_{j\ne i}|x_i-x_j|_\infty)\big).
$$
最小值空时用 $s$。对 $\sigma_i=\pm1$ ，$j=0,1,2$ 及 $|\sum_i\sigma_i|\ge j$，有
$$
 \left|E_\omega \prod_{i=1}^n z_{x_i}^{\sigma_i}\right|
     \le C^n h_j a_s^n\prod_i(s/d_i)^\nu,\qquad
       h_0=1,\quad h_1=a_R/a_s,\quad h_2=b_R/b_s .                  \tag{2}
$$
按[任意角度与全对齐比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)先对齐外角。$j=0$ 时只须在各点取半径 $d_i/4$ 的不交小盒并给定其外所有角，条件独立。小盒内的绝对均值由[全正一臂](../crown.md)至多 $C a_{d_i}$，再用正规变化。$d_i<8$ 的位置直接用一。此论证也给首行所说的削弱情形，因对齐后按 Ginibre 可增边，$p_x$ 因子模至多一。

设总荷为正，负时取共轭。硬边界作为非负纵场。按[正场标签分解 (2)](../amplitude/source.md#把二荷窗的矩带入正场)，同号腿不能互配，故至少有 $j$ 枚正腿接到了场。对这样的 $j$ 枚取并，先抽这几条实际路径。每份余图上其余 $n-j$ 枚显式腿的矩，按 Ginibre 恢复振幅后至多为原全正图相应磁矩。由 $j=0$ 的论证控制，所用 $d_i$ 仍可用全部原标签的距离，因为撤去标签后此距离只会变大。

对所选的 $j$ 枚接场路随后求和。余图真空配分比一直保留。$j=1$ 付一臂 $C a_R$。$j=2$ 时两条路合计恰为原全正边界的两枚同号腿矩，因为只留这两枚时都必须接场。对 $l=1\vee|x_i-x_k|_\infty$，用[全正场裂腿 (2)–(3)](../amplitude/split.md#结论)得
$$
        E_+[z_{x_i}z_{x_k}]
              \le C b_R\,a_l^2/b_l
              \le C h_2 a_s^2 (s/d_i)^\nu(s/d_k)^\nu .
$$
最后一步用 $D_2-2\Delta<2\nu$、$l\le 2s$。取并的 $n^2$ 并入 $C^n$。这给出 (2)。

## 整个角频尾

报告的第 $n$ 阶 Hermite 系数使用 $U_x=\sqrt{t_x/\chi_s}\,s_x$ 的矩 $E_\omega U^{\otimes n}$。同时转动与 Hermite 展开交换。将每个二维坐标换到单位复基，基向量的角次数是 $\pm1$，因此 $\Pi_{\ge j}$ 只保留 (2) 的那些项。

按[位置随机排序与最近距离](../replica/mixed.md#任意壁角下的白噪声密度)，在 $n$ 个独立均匀位置下
$$
            E\prod_i (s/d_i)^{2\nu}\le C^n(n!)^{4\nu/3}.
$$
确实随机次序下只看先出现的最近距离时，每个位置原定的最近点至少有一半概率已经出现。对对数平均再用 Jensen 得到双倍指数的乘积上盖。第 $i$ 步到已有位置集的 $4\nu$ 阶逆距离矩至多 $C i^{4\nu/3}$，因为距离小于 $us$ 的概率至多 $\min(1,C i u^3)$ 且 $4\nu<3$。据此，投影后第 $n$ 阶的二阶范数至多
$$
            h_j (C\sqrt t)^n(n!)^{2\nu/3-1/2}.
$$
对各阶用高斯超收缩，常数换成 $C_p$ 即可。由阶乘下界，级数和至多 $C_p h_j\exp(C_p t^{J_\nu})$，因为 $(1/2-2\nu/3)^{-1}/2=J_\nu$。最后按[增剂再降剂](../arm/report.md#整盒报告的负矩)，将全表的每个剂量先增大固定倍数 $2(1+p)$，反超收缩只用增剂后的二阶上界和均值一，即得 (1) 的负矩。

## 给外史后再看角

设外壁及更远处任意产生 $(T,D)$，给定壁后与报告条件独立。令 $W_0$ 为报告 $Y$ 的共同旋转轨道。则
$$
 \boxed{\qquad
       I(T:Y\mid D,W_0)
          \le C e^{C t^{J_\nu}}(a_R/a_s)^2\,I(T:\omega\mid D).
            \qquad}                                                  \tag{3}
$$
若把 $Y$ 先换成共同反号商 $Y^\pm$，则右边可改用 $(b_R/b_s)^2$。$W_0$ 在商上仍可读取。这里先给的是轨道，不能在右端预先扣除该轨道含有的外端信息。

固定任意壁角先验 $\pi$ 及中心化 $v\in L^2(\pi)$，记
$$
 K=\pi k,\qquad K_0=\Pi_0 K,\qquad H=\pi(vk),\qquad H_0=\Pi_0 H.
$$
两份预测平方之差正是
$$
     \int K\left|H/K-H_0/K_0\right|^2\,d\gamma
        =\int\frac{|(H-H_0)-(H_0/K_0)(K-K_0)|^2}{K}\,d\gamma.
$$
由 (1)、Hölder 和 Minkowski，$H-H_0,K-K_0$ 的各固定阶范数分别至多 $C_p e^{C_p t^{J_\nu}}h_1$ 乘 $\|v\|_2,1$。$H_0$ 只用不带 $h_1$ 的估计，两个分母用 (1) 和 Jensen。故积分至多 $C e^{C t^{J_\nu}}h_1^2\,\pi v^2$。共同反号商先把 $k$ 对 $\theta=0,\pi$ 平均，只留下偶频，故可用 $h_2$。沿[两份先验间的线段](residue.md#先验之间的线段)分别对报告和轨道积分，再取给定 $D$ 及给定 $(D,T)$ 的条件先验，链式公式给出 (3)。右端无穷时结论自动成立。

## 对两种硬端亏损的应用

若[小硬端亏损扰动](../witten/bias.md)的 $j=1$ 或 $2$ 满足 $\lambda_j<d_j$，$d_1=\Delta,d_2=D_2$，取其 $R=B_n s$ 及 $A_n=\tau_j(s,R)=B_n^{-\lambda_j+o(1)}$。则在任意固定 $T>0$ 和 $Q_{\lfloor Ts\rfloor}$ 上，逐点强度上限 $t_n/\chi_s$ 只要满足
$$
          t_n\le (\log B_n)^\epsilon,
                    \qquad 0<\epsilon<1-4\Delta/3 ,
$$
该有号扰动在整张白报告上的密度对纯噪声每个固定 $L^p$ 范数均为 $O(B_n^{-c})$，其中 $0<c<d_j-\lambda_j$ 任意。确实，将壁锁为一枚自由角 $\theta_*$，其条件报告密度为全正壁的密度在报告上转过角 $\theta_*$。乘 $e^{-\mathrm i j\theta_*}$ 积分，所得密度只留下绝对频率 $j$ 的单项，最后除以 $A_n$。固定倍半径的强度可比，取 $\nu$ 接近 $\Delta$ 使 $\epsilon J_\nu<1$，代 (1) 与正规变化即得。关于 $j=1$ 的真实报告另有[多项式剂量结论 (7)](stellar.md#对硬端亏损扰动的后果)。
