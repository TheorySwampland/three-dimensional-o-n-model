# 横向键能的二阶长波与有限环

在三维单位球面模型固定有序点 $\beta=e^s$，整数 $2\le N<\infty$。取磁化 $m e_X$ 的原纯态 $\nu$，写 $S=(X,Y)$，$Y\in\mathbb R^{N-1}$。用[能量的一阶长波](energy.md)及[无限路径极限](../ordering/wiener.md)中的 $d,D,\alpha=m/(2d)$。本页的键能用 $R^{-2}$ 定标。只扣除一份中心化的 Wick 平方后，就能把横向自由场从全部这些读数中分离出来。这里不要求能量读数本身紧。以下为研究证明，待复核。

## 陈述

取光滑紧支实函数 $u$、实对称矩阵场 $H$ 和实列 $f$，矩阵和列在横向空间上。格边 $b=ij$ 的测试下标表示在中点除以 $R$ 后取值。记
$$
 \begin{aligned}
   B_R(u,H)&=\beta R^{-2}\sum_{b=ij}
                   (u_b S_i\cdot S_j+Y_i^{\mathsf T}H_b Y_j),\\
   E_R(u,H)&=B_R(u,H)-\nu B_R(u,H),\\
   \Phi_R(f)&=R^{-5/2}\sum_i f(i/R)^{\mathsf T} Y_i,\qquad
   G=(-D\Delta)^{-1},\quad C=\frac{m^2}{2d}\,G .
 \end{aligned}
$$
$C$ 就是原横向自由场 $\Phi$ 的协方差，每根轴一份。对任意包住测试支撑的有界盒，算子 $G$ 以下读作两侧限制到此盒的全空间牛顿势。取双线性配对，记
$$
         G_H=G^{1/2}(I-\mathrm i G^{1/2} H G^{1/2})^{-1}G^{1/2}.
$$
则
$$
 \boxed{\quad
   \nu e^{\mathrm i E_R(u,H)+\mathrm i\Phi_R(f)}
      =\nu e^{\mathrm i E_R(u,H)}
           \exp\!\left\{-\frac{m^2}{4d}(f,G_H f)\right\}+o(1).
        \quad}                                                       \tag{1}
$$
并且
$$
 \boxed{\quad
   \limsup_R |\nu e^{\mathrm i E_R(u,H)}|
       \le |\mathbb E e^{\mathrm i Q(H)}|
       =\det\!\left(I+(G^{1/2}H G^{1/2})^2\right)^{-1/4},
  \qquad Q(H)=\frac d{m^2}\int :\!\Phi^{\mathsf T}H\Phi\!: .
       \quad}                                                        \tag{2}
$$
在有界盒中 $G$ 为 Hilbert–Schmidt 算子，正规序用[二重 Wiener 积分](../../continuity/next-square.md#一wick-平方的定义)，极化后逐矩阵元相加。取任意有限组 $(u,H)$。若能量在一条子列上与横向场联合收敛，则极限满足
$$
                     E(u,H)=Q(H)+U(u,H),
               \qquad U\ \text{独立于整个 }\Phi .                    \tag{3}
$$
对只考虑部分磁窗的子列，可以再取子列包含生成场所需的可数个窗。

特别当 $u=0$、$\operatorname{tr}H=0$ 时，$E_R(0,H)$ 有一致的小指数矩，因而紧，(3) 无须假设紧性。对标量部分或总能量没有在这里主张同样的矩界。与[纵向磁窗](../../continuity/massless-square.md)的结论相比，本页用实际键副本的矩阵乘积，可以保留不交换的横向矩阵，且处理任意符号的特征函数。

## 一　把磁窗放在边上

置
$$
       A(f)=\begin{pmatrix}0& f^{\mathsf T}\\ f&0\end{pmatrix},
       \qquad \widetilde H=0\oplus H .
$$
由[轴向键能 (1)](energy.md#一邻边上的任意实轴)极化，
$$
       \alpha\beta R^{-5/2}\sum_{b=ij} S_i^{\mathsf T} A(f_b) S_j
                           -\Phi_R(f)\longrightarrow0\quad\text{于 }L^2 .
$$
把正向边起点改到边中点只付 $O(R^{-1/2})$ 的一致误差。把每一边的作用矩阵从单位阵改成
$$
  V_b=\exp\left(\mathrm i R^{-2}(u_b I+\widetilde H_b)
                   +\mathrm i\alpha R^{-5/2} A(f_b)\right).
$$
在自旋指数中，线性项以外的误差一致为 $O(R^{-1})$。故计算 (1) 左侧只须使用改动后的配分比再乘相同的中心化因子。按[矩阵恒等式 (3)](../ordering/segment.md#图的恒等式)，在无色零场图中每条有限环 $L$ 贡献沿环的有序乘积的归一迹，每条无限路径 $P$ 贡献沿路乘积的 $XX$ 元。各矩阵对称，取路的另一方向也一样。所有因子模长至多一。

提出每一枚副本的 $e^{\mathrm i R^{-2}u_b}$。以下在一个固定倍尺度的盒内数边副本，记一条路或环的计数为 $l$。 可把盒取大一层用访问数控制。有限环因子中令 $f=0$ 共付 $O(R^{-5}\mathbb E\sum_L l_L^2)=O(R^{-1})$，用的是[有限环二阶界 (4)](../ordering/segment.md#图的恒等式)。事实上在 $A$ 前乘实参数，沿线求两次导数，由 Duhamel 公式和幺正性控制；一阶导数因非对角插入而在零处消失。

## 二　无限路径的乘积成为确定量

由[路径平方和 (2)](wave.md#一剩余时钟的增量)，
$$
          R^{-5}\sum_P l_P^2=O_{\Pr}(1),
               \qquad R^{-5/2}\max_P l_P=o_{\Pr}(1).
$$
先取非负光滑上界即可。同样沿 $A$ 的系数作 Taylor 展开，余项总和至多 $C R^{-15/2}\sum_P l_P^3=o_{\Pr}(1)$。两次插入同一枚副本总共至多 $C R^{-5}\sum_P l_P=o_{L^1}(1)$。若插入点在不同副本，则在这两个副本自身上把横向传播矩阵换成单位阵，只再付 $C R^{-7}\sum_P l_P^2=o_{\Pr}(1)$。故提出标量后，无限路径因子的积为
$$
 \exp\!\left\{-\alpha^2 R^{-5}
       \sum_P\sum_{a<b\text{ 于 }P}
          f_a^{\mathsf T}\!\left(\prod_{a<j<b}^{\longrightarrow}
                                    e^{\mathrm i H_j/R^2}\right) f_b
        \right\}+o_{\Pr}(1).                                        \tag{4}
$$
确实每因子距一为 $O(R^{-5}l_P^2)$，平方和依概率趋零。

(4) 中 $R^{-5}$ 乘双和依概率趋于 $d(f,G_H f)$。具体地，把第一枚放在沿路访问的下一条边上，两个方向各取一半。先限步距至多 $T R^2$，由[访问处的空间平均 (4)](../ordering/cloud.md#一从固定小盒到实际观察窗)得到
$$
        d\int dx\, f(x)^{\mathsf T}\int_0^T
             \mathbb E_x\big[U_t f(B_t)\big]\,dt ,
          \qquad \dot U_t=U_t\,\mathrm i H(B_t),\quad U_0=I .
$$
这里 $B$ 的生成元为 $D\Delta$。在等度连续的紧路径集上，离散有序积到常微分方程及两个中点替换的误差一致趋零，紧集外只需 $C T$ 的界。时间尾由幺正性及[晚步回到有界盒的估计](../ordering/infinite.md#缩小起点窗)在均值下按 $C/\sqrt T$ 控制，故可去掉截断。

为识别无穷时间积分，在被积函数中先加 $e^{-\epsilon t}$。按 $U_t=I+\int_0^t \mathrm i H(B_s)U_{s,t}\,ds$ 在最早的插入处分开，用布朗 Markov 性，积分后的向量 $v$ 满足 $v=G_\epsilon f+\mathrm i G_\epsilon H v$，$G_\epsilon=(-D\Delta+\epsilon)^{-1}$。限制到测试盒后，同样用两侧平方根即解出 $v$。令 $\epsilon\downarrow0$，左侧由牛顿势支配，右侧的限制核于 Hilbert–Schmidt 范数收敛，实对称性使中间的逆范数至多一。得所述 $G_H$。

原来的无限路径因子之积有界，故其收敛到常数也在 $L^1$ 中成立。其余标量和有限环因子的模始终至多一，不需要证明它们有极限。留下的期望正是同一展开中令 $f=0$ 的一项。由 $\alpha^2d=m^2/(4d)$ 得 (1)。

## 三　去掉自由场

高斯积分给
$$
  \mathbb E e^{\mathrm i Q(H)+\mathrm i\Phi(f)}
     =\mathbb E e^{\mathrm i Q(H)}
                     \exp\!\left\{-\frac{m^2}{4d}(f,G_H f)\right\}.
$$
先在 $G^{1/2}H G^{1/2}$ 的有限秩谱截断上配方即可。常数项的模给出 (2) 的行列式，均方去掉截断，特别该常数不为零。

沿 $\nu e^{\mathrm i E_R(u,H)}$ 有极限 $z$ 的任一列，用 (1) 测试有限多个磁窗的任意线性组合，即得以 $e^{\mathrm i E_R}$ 乘权的极限复测度在各磁窗上的推前。它们来自自由场律乘
$$
               z\,e^{\mathrm i Q(H)}/\mathbb E e^{\mathrm i Q(H)} .
$$
确实复测度的全变差由未乘权磁窗律控制，故有限维紧，特征函数确定任一极限。于是上面密度在任何有限组磁窗下的条件均值模至多一。逐次加入能恢复 $Q(H)$ 的磁窗，得到 (2)。若能量联合收敛，同一个恒等式给出 $\mathbb E(e^{\mathrm i(E-Q)}\mid\Phi)$ 为常数。对任意实线性组合用此结论，便是 (3)。

最后对无迹矩阵，把有限维实对称无迹矩阵空间用固定的轴差 $a a^{\mathsf T}-b b^{\mathsf T}$ 张成，每对 $a,b$ 正交。对一项用[二次型指数矩 (3)](../../phase-diagram/wick.md#二谱范数半径内的行列式界)和 $|K(i,j)|\le C/(1+|i-j|)$，$K$ 是原横向二点。具体地，边权至多 $\epsilon/R^2$，对应矩阵与 $K$ 的乘积算子范数为 $O(\epsilon)$，Hilbert–Schmidt 范数亦为 $O(\epsilon)$，用盒内行和 $O(R^2)$ 和平方和 $O(R)$。有符号权在偶矩展开中可逐项取绝对值，因为换到两轴和差后全为横向坐标单项式，矩非负。故小的正负指数均一致有界。最后用 Hölder 合并有限多项，证毕。
