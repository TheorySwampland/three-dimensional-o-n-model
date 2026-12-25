# 零绕数的观测后验与固定记录变温

取[立方绕数](winding.md)的模型与记号，$N\ge3$，$L$ 按二次幂，$\beta$ 在有序开集内给定紧区间 $J$。以下为研究推导，待复核。

## 两种记录

一种记录为平面外的所有分量 $z_i=P^\perp s_i$。另一种为平面外的高斯观测，先按原自旋律取 $z$，再取
$$
       G_{ij}=z_i+z_j+\beta^{-1/2}\xi_{ij},
              \qquad \xi_{ij}\sim\mathcal N(0,I_{N-2})
$$
每条无向边独立一次。用 $Y$ 表示 $z$ 或 $G$，$p_\beta(Y)=\Pr_\beta(W=0\mid Y)$。条件于 $z$ 时 $W$ 只按该处给出的圆周 Fourier 律取样，独立于噪声。定义
$$
      e_L=\overline s/|\overline s|,\qquad x_L=|P e_L|^2 .
$$
零均值的零测集可任意约定。$x_L$ 在每张图上都服从 $\operatorname{Beta}(1,(N-2)/2)$。

对每个 $1\le p<2$，有
$$
 \boxed{\quad
   \left\|\sqrt L\,p_\beta(Y)-
              \frac1{\sqrt{2\pi\rho x_L}}\right\|_p\to0,\qquad
   \Pr\{\sqrt L\,p_\beta(Y)>t\}\le C_J/t^2\quad(t>0).
        \quad}                                                      \tag{1}
$$
对数之差在每个固定有限阶范数趋零。由于 $x_L$ 的负一次矩无穷，(1) 的强矩范围不能延到二。$x_L$ 本身不要求从记录中精确读出。

如果比较记录在 $W=0$ 条件下和未条件化时的律，则似然比逼近
$$
                x_L^{-1/2}/\mathbb E x_L^{-1/2}.
$$
特别是给未条件化的自旋和噪声乘这项权后取 $Y$ 的边缘，与在 $W=0$ 条件下的 $Y$ 边缘总变差趋零。这项权相当于把球面方向限制到与平面内一根固定轴垂直的赤道，再看平面外分量。事实上给定 $e_L$ 后，$z$ 的条件律只依赖 $P^\perp e_L$。赤道上 $(|P e_L|^2,P^\perp e_L/|P^\perp e_L|)$ 的第二项仍是独立均匀方向，第一项的 Beta 分布第一参数恰从一变成 $1/2$。这里可用整体转动得到的等变条件核，无需直接条件于一个零概率事件。

## 一致于实角的亲和度

对同一个平面的时间绕数，有
$$
        0<\mathbb E e^{\mathrm i\theta W}
           \le \frac{C_J}{1+L\theta^2},\qquad |\theta|\le\pi .       \tag{2}
$$
此式对全部偶数边长成立。证明中只需固定精度的整盒模长集中，见[式 (2)](round.md#固定精度的零场集中)，该处的 $\mathcal A_n$ 用固定大小的滑动平均，算子估计和经验概率不要求 $n$ 整除 $L$。

取相隔半个周期的两层，记其自旋平均为 $M_0,M_*$，未扭角的两层联合律为 $\lambda$，只把第二层按 $P$ 旋转 $\theta$ 的推前为 $\lambda_\theta$。由[两层亲和度 (1)](../../../ising-to-o-n/work/continuity/overlap.md#一个有限体积等式)，左边为 $\int\sqrt{d\lambda\,d\lambda_\theta}$。未扭角下
$$
      \Pr(|M_0|<m/2)\le Ce^{-cL},\qquad
           \Pr(|M_*-M_0|>d)\le C e^{-c L d^2}.
$$
见[层间振荡 (4)、(5)](../../../ising-to-o-n/work/continuity/atom.md#层间振荡与任意一荷乘算子)，将电流沿竖链送至相隔半周期的层即可得到第二项。

先去掉 $|M_0|<m/2$，两律对第一层相同。在 $r/2<|P M_0|\le r$，$r=1,1/2,\ldots$ 的环带上，未扭角与扭角预测的两个中心 $M_0$ 和 $R_\theta M_0$ 相隔至少 $c r|\theta|$。把 $M_*$ 归到更接近的一方。未扭角的误判概率限制在该环带后至多为
$$
                         C r^2 e^{-c L r^2\theta^2}.
$$
确实误判要求 $|M_*-M_0|\ge c' r|\theta|$。后者为整体转动不变量，再平均一个整体转动即有 $C r^2$ 的方向概率。扭角的误判也一样，对第二层先转回来。两侧的整条环带概率至多 $C r^2$，对两类判决分别用 Cauchy，故该环带的亲和度至多 $C r^2 e^{-c' L r^2\theta^2}$。按二次幂求和得 (2)。若 $N=2$，在未丢弃部分 $|P M_0|=|M_0|\ge m/2$，直接有 $C e^{-c L\theta^2}$。

## 临界矩阶与后验极限

令 $\varphi_Y(\theta)=\mathbb E(e^{\mathrm i\theta W}\mid Y)$。对 $z$ 是实角配分比，对 $G$ 取其条件平均，因此 $0\le\varphi_Y\le1$。由 (2) 及 Fourier 反演，
$$
       \sqrt L\,p_\beta(Y)=
          \frac{\sqrt L}{2\pi}\int_{-\pi}^{\pi}\varphi_Y(\theta)\,d\theta,
       \qquad
       \frac{\sqrt L}{2\pi}\int_{|\theta|\ge M/\sqrt L}
                  \mathbb E\varphi_Y(\theta)\,d\theta\le C/M
$$
其中积分仍限于 $[-\pi,\pi]$。中段至多 $M/\pi$，取 $M=\pi t/2$，对外段用 Markov 即得 (1) 的尾界。

记 $x(z)$ 为[条件局部极限 (2)](winding.md#结论)中的截断二次读数。由同一经验概率收敛，$x(z)-x_L\to0$ 于概率。故 $Y=z$ 时 (1) 由该局部极限及刚得的尾界推出。对高斯表，取
$$
      \overline G=\frac1{6V}\sum_{ij}G_{ij}
             = \overline z+\frac1{6V\sqrt\beta}\sum_{ij}\xi_{ij}.
$$
则 $\big[1-|\overline G|^2/m^2\big]_{[0,1]}-x_L\to0$ 于概率。给 $x^{-1/2}$ 取任一固定上截断，便得到记录可测的有界逼近。先取条件平均，再去上截断，用 $L^p$ 收缩性即得 $Y=G$ 的结论。

最后 $k(z)=\mathbb E[W^2\mid z]/L\le\beta$ 由均匀角的接触项界得到，所以 $\varphi_z(\theta)\ge1-\beta L\theta^2/2$，在小角积分并用全区非负，得 $\sqrt L\,p_\beta(Y)\ge c_J$。这和上尾界保证对数的全部固定阶矩收敛。

## 真实变温中的两项

记 $U=\sum_{i\sim j}s_i\cdot s_j$，令
$$
        S_z=U,\qquad S_G=U-\frac1{2\beta}\sum_{ij}|\xi_{ij}|^2,
        \qquad d_\beta(Y)=-\partial_\beta\log p_\beta(Y)
                         \quad\text{固定 }Y .
$$
有 $d_\beta(Y)\ge0$，且对任意两个有序点 $\alpha,\gamma$，
$$
 \boxed{\begin{aligned}
  &\lim_{L\to\infty}\int_\alpha^\gamma
    \left\{\operatorname{Cov}\left(
         \log\!\big[\sqrt{2\pi L x_L}\,p_\beta(Y)\big], S_Y\right)
                         -\mathbb E d_\beta(Y)\right\}\,d\beta\\
  &\hspace{46mm}=\frac12\log(\rho_\alpha/\rho_\gamma).
 \end{aligned}}                                                      \tag{3}
$$
积分内不要求每个温度都有序。特别若 $\alpha$ 有序且有序分支有有限右端，则令 $\gamma$ 在分支内趋向该右端，先取尺寸极限，两项之差的积分趋于正无穷。但在每个有序紧区间内，协方差中第一项在所有固定有限阶范数上都趋于仅依赖温度的常数。第二项的非负性不需有序假设。

先证固定记录的单调性。圆周图上允许任何实扭角 $B_e$。加扭角的配分比对任一未扭的非负系数 $c_e$ 不增。事实上将扭角与未扭的两份角写成 $u+v,u-v$，记 $a_g(w)=p_g\cdot w+B_g/2$，作用为 $2\sum_g c_g\cos a_g(u)\cos a_g(v)$。这里允许每个 $p_g$ 为整数列。微分比值时插入
$$
       -2\sin a_e(u)\sin a_e(v).
$$
逐项展开作用的指数，得到非正系数乘实积分的平方。该复环面上线性变换保 Haar，因为是满射群同态。于是 $Y=z$ 时对所有角的比值积分即得 $d_\beta\ge0$。

固定 $Y=G$，使用[活动平面条件图](../disorder/rank-two.md#实际记录)，把角图半径换成 $\sqrt\beta |P s_i|$。没有扭角的半径分布随 $\beta$ 随机增加，见[上尾和乘入其余作用](../disorder/rank-two.md#乘入其余作用)。给定这些半径后，角图的 $p_0$ 已没有显式的 $\beta$，并逐半径不增，因而 $d_\beta(G)\ge0$。更具体地，该文的三种微分方向对 $-\langle p_0\rangle$ 全非负，因为它是半径的不减函数，故同样有该文 (2) 的相对导数夹逼。

实际在原图和高斯观测的联合密度上，温度分数即 $S_Y-\mathbb E S_Y$，在 $Y=G$ 时须固定 $G$ 计算。于是
$$
    \partial_\beta\mathbb E\log p_\beta(Y)
        =\operatorname{Cov}(\log p_\beta(Y),S_Y)-\mathbb E d_\beta(Y).
$$
有限体积的微分可先在对数外使用配分的有限球面积分，分数至多为常数乘图大小及高斯二次式之和，除以 $p_\beta(Y)$ 时用上述一致下界。$x_L$ 与 $S_Y$ 独立，因为整体自旋方向与 $U$ 独立，而噪声独立于自旋。故协方差可插入 (3) 的因子。最后只在两端用 (1) 的对数极限。尚缺对实际分数与小误差之间协方差的单侧控制，单凭范数趋零还不够。
