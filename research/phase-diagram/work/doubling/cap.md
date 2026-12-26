# 从相对转角的亲和度定量读出各荷首能量

研究推导，待复核。三维零场最近邻球面，$2\le N<\infty$ 固定，截面为任意偶宽 $L$ 的正方周期图，面积 $B=L^2$，$c_q=q(q+N-2)$。沿用[长周期的能量差](filter.md)的 $P,\pi,K,\lambda,E_q$。$E_q$ 是在给定宽度先取无穷时间后的首能量。$J$ 为给定有序紧区间。

## 结论

任取 $0<\delta<1/2$，存在 $b>0$，在 $\beta\in J$ 上
$$
         \boxed{\quad
             \sup_{1\le q\le L^{1/2-\delta}}
                  \left|\frac{B E_q}{c_q}-\frac1{2\rho}\right|
                                           \le C_{J,\delta} L^{-b}.
          \quad}                                                     \tag{1}
$$
相比[次面积荷的系数](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/coefficient.md#定理)，这里对较小荷给幂次误差，特别包括固定第一、二荷。因此[第一荷热响应](budget.md#结论)中
$$
        0\le \frac1N+\frac{N-1}N e^{-E_2}-e^{-2E_1}
                                        \le C_J L^{-2-b}.
$$
这也使[模长控制 (2)](pulse.md#结论)前两行改为 $O_J(L^{-1-b})$ 和 $O_J(L^{-2-b})$，将 $b$ 取小于一即可。由 $\int_J\partial_\beta^2\log\lambda\,d\beta\le 6 B$，
$$
              \int_J |\partial_\beta E_1|^2\,d\beta\le C_J L^{-b}.
                                                                      \tag{2}
$$
这里尚未把导数除以 $E_1$，也没有把紧区间常数延至有序分支边界。

## 只需补空间的谱隙下界

先说明[非角向谱隙](filter.md)的下界在 $J$ 上一致。取任一 $\beta_L\to\beta\in J$。由[压强的幂次误差](aspect.md#结论)，固定整数 $r$ 的热迹主项沿此列仍成立，$\rho_{\beta_L}\to\rho_\beta$ 由[刚度连续性](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md#结论)。低能层长度用[乘权的局部更新](filter.md#小能量乘权下的层长度)，在任意极限仍得到 $\beta$ 的平移不变态。层差的共轭常数在 $J$ 上有统一界。为用[方向热迹下界 (6)](filter.md#在方向投影上用尽热迹的主项)，还只须
$$
       \limsup_L \frac B j \mathbb E_{\beta_L}|M_j-M_0|^2
                        \le (N-1)m_\beta^2/\rho_\beta ,
                          \qquad j=\lfloor\sqrt L\rfloor .
$$
这里取真空链。给出变温列的理由。

按[时间频带的热迹假设 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/frequency.md#热迹条件与结论)，需要正交及面对角转移在任一固定正倍 $L$ 时间的归一化热迹对数为 $o(L)$。由[立方压强](aspect.md#结论)在最短边以下邻近偶宽的 $O(L^{-3}\log L)$ 每点误差，用[正交与斜向单调性](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/thermal.md#三只对两尺寸之差撤场)即得 $O(\log L)$。频带证明中的衰减常数只用此上界、固定频带和单点测试的模界。故该文 (3) 的极限只需固定位置的真空链局部收敛，得到 $\beta$ 的内部旋转不变平移不变态。[时间谱在零附近的上界 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/coefficient.md#二取出最小能量)遂沿该列成立，右侧低频谱取固定 $\beta$。其后用 $1-e^{-jE}\le j E$ 及单步增量估计，即得所需上限。

由此[旋转平均试验族](filter.md#一个低能向量产生一族试验)的反证沿任意此列仍成立。由该文的不可约表示单射论证，对任意 $0<a<2\pi$，所有首副本以外均有 $-\log P\ge a/L$，在 $J$ 上一致。此处未要求增长荷的首向量有预先给定的逼近速度。

## 一个方向决定的球冠

取[长宽比估计](aspect.md)中的 $\kappa$，固定 $0<\theta<\min(\kappa/2,\delta)$，置
$$
          r=\lceil L^\theta\rceil,\qquad l=rL,\qquad
          \tau=l/B,\qquad \Theta=\operatorname{Tr}P^l .
$$
于是对某个 $\epsilon>0$ 有
$$
                \Theta=\frac1{c_N}(\rho/\tau)^d(1+O(L^{-\epsilon})),
              \qquad d=(N-1)/2.
$$
在自旋层 $s$ 记 $n(s)=M(s)/|M(s)|$，对 $0\le\alpha\le\pi$，按 Haar 条件律取 $g\in O(N)$ 使 $n(s)\cdot g n(s)=\cos\alpha$。即先在 $n(s)^\perp$ 均匀选单位方向 $v$，令 $g n(s)=\cos\alpha\, n(s)+\sin\alpha\,v$，再均匀选其余作用。记此平均为 $\mathbb E_{\alpha,s}$。置
$$
   I(\alpha)=\frac{1}{\operatorname{Tr} K^l}
              \int \mathbb E_{\alpha,s} K^l(s,g s)\,d\sigma(s),
       \qquad x=\frac{2\sin(\alpha/2)}{\sqrt\tau}.
$$
$\sigma$ 是整层先验。$I(\alpha)$ 无需先除以其球面积分。记
$$
       d\mu_N(\alpha)=
            \frac{\Gamma(N/2)}{\sqrt\pi\,\Gamma((N-1)/2)}
                             \sin^{N-2}\alpha\,d\alpha ,
       \qquad D(\alpha)=e^{-\rho x^2/2}.
$$
将证明对某个 $b>0$，
$$
          \boxed{\qquad
              \int(1+x^2)|I-D|\,d\mu_N\le C\tau^d L^{-b}.
          \qquad}                                                   \tag{3}
$$
关键是短周期真实层对的亲和度只给上界，而完全的热迹提供匹配的总质量。

## 只看层差的上界

取长度 $l$ 环上的两层 $s,t$，相隔 $l/2$。相对于 $\sigma(ds)\,\sigma(dt)$，其联合密度为 $K^{l/2}(s,t)^2/\operatorname{Tr}K^l$。再按 $\mathbb E_{\alpha,s}$ 选 $g$。保持 $s,g$，将 $t$ 变为 $g t$。两个三元组律的 Hellinger 亲和度恰为 $I(\alpha)$，由对称性和共同旋转不变性积分 $t$ 即得。取
$$
        Z=\tau^{-1/2}\,\frac{g n-n}{|g n-n|}\cdot M(t)
          =-\frac x2 n\cdot M(t)
                  +\cos(\alpha/2)\,v\cdot Y ,
       \qquad Y=\tau^{-1/2}(M(t)-M(s)).
$$
在推前律下 $Z$ 的分布恰是原律下的 $-Z$，因为 $g^{-1}$ 对给定 $s$ 有相同条件律。以下只考虑 $0<\alpha<\pi$。

对全部 $\alpha$，用 $|M(s)|\ge m/2$ 时 $Z\le -m x/4+|Y|$ 和[层均值尾 (3)](aspect.md#结论)，分到正负两半作 Cauchy，
$$
                   I(\alpha)\le C e^{-c x^2}.                         \tag{4}
$$
这里 $x\le2/\sqrt\tau=2\sqrt{L/r}$，坏层的指数尾足够。再取小常数 $a>0$，在 $0\le x\le L^a$ 说明
$$
                 I(\alpha)\le D(\alpha)+ C L^{-b_0}                 \tag{5}
$$
对某个 $b_0>0$ 成立，$b_0$ 在进一步减小 $a$ 时不变。按层合并的亲和度至多为只读 $Z$ 再叠加任一独立中心高斯后的亲和度，由条件 Cauchy 即得。

给出定量化的细节。按[层差的特征函数 (3)](aspect.md#结论)取其中的 $\epsilon$ 足够小，$a\le \epsilon/10$。由该式及 $\sqrt\tau=o(L^{-1/4})$，在 $|u|\le L^{\epsilon/10}$，
$$
  \left|\mathbb E e^{\mathrm i u (Z+mx/2)}
                 - e^{-Au^2/8}\right|
   \le C\big[L^{-4\epsilon}
             + |u|x L^{-\epsilon}+|u|\tau x^2\big]
   \le C L^{-3\epsilon/4}.
$$
加方差 $L^{-\epsilon/10}$ 的高斯后，密度与同样平滑的 $N(0,A/4)$ 的一致差至多 $C L^{-\epsilon/2}$。确实在上述频率段积分，外段由平滑因子给任意负幂。两密度在 $[-L^{\epsilon/10},L^{\epsilon/10}]$ 之外的质量至多 $C L^{-\epsilon/10}$，用上式之前的分解及统一一阶矩即可。故总变差有严格幂次。Hellinger 亲和度误差至多为总变差平方根的常数倍。两个目标高斯的均值相差 $m x$，共同方差为 $A/4+L^{-\epsilon/10}$，其亲和度为
$$
                    \exp\!\left(-\frac{m^2x^2}{2A+8L^{-\epsilon/10}}\right)
                         =D(\alpha)+O(L^{-\epsilon/10})
$$
且误差关于 $x$ 一致。由此得到 (5)。

## 用迹补齐质量

在 $x$ 坐标下，$\mu_N$ 的密度为
$$
          \frac{\Gamma(N/2)}{\sqrt\pi\,\Gamma(d)}
                    \tau^d x^{N-2}(1-\tau x^2/4)^{(N-3)/2},
                   \qquad 0<x<2/\sqrt\tau .
$$
因此 $\int D\,d\mu_N=c_N(\tau/\rho)^d(1+O(\tau))$。结合 (4)、(5)，先使 $a(N+1)<b_0/2$，积分得
$$
                 \int(1+x^2)[I-D]_+\,d\mu_N
                                      \le C\tau^d L^{-b_0/2}.
$$
大 $x$ 处可用总质量一和 (4)，这也处理了 $N=2$ 的端点奇性。

另一方面，对 $g$ 作完整 Haar 平均，$\int I\,d\mu_N$ 等于 $\operatorname{Tr}P^l$ 在 $O(N)$ 不变子空间的迹除以 $\Theta$。保留真空即得下界 $1/\Theta$，与前面 $D$ 的总质量同主项且有严格幂次误差。故负部的未加权积分也有严格幂次误差。给它乘 $1+x^2$ 时再在任意充分小的正幂 $L^{a'}$ 处截断，外段用 $D$ 的高斯尾，得 (3)。

## 从球冠到首副本

取实球谐正交归一基，$h_q=\dim\mathcal H_q$。把其取值表除以 $\sqrt{h_q}$ 记为单位评价向量 $v_q(n)$，令 $p_q(n\cdot n')=v_q(n)\cdot v_q(n')$。首副本的归一协变向量 $F_q$ 满足 $P F_q=e^{-E_q} F_q$，$\pi|F_q|^2=1$，$F_q(g s)$ 与 $v_q(g n)$ 按同一个正交矩阵变换。置
$$
                     A_q=\pi|F_q(s)\cdot v_q(n(s))|^2\le1 .
$$
球谐正交性给出
$$
        \Theta\int p_q(\cos\alpha) I(\alpha)\,d\mu_N(\alpha)
                   =e^{-l E_q}A_q+O_D(L^{-D})                       \tag{6}
$$
对任一固定 $D>0$ 成立，误差关于 $q$ 一致。事实上给定 $s$ 时对 $g$ 直接用 Haar 平均，首副本的对角核项为 $h_j F_j(s)\cdot F_j(g s)$ 乘 $\psi_0(s)^2 e^{-l E_j}$。和 $v_q(n)\cdot v_q(g n)$ 相乘，只有 $j=q$ 留下，积分给 $(F_q(s)\cdot v_q(n))^2$。对补空间用正核矩阵的 Cauchy，核在 $(s,g s)$ 的模至多为在 $(s,s)$ 的值，因为该空间的投影与共同旋转交换。其迹由本页第一节和 $\operatorname{Tr}P^L=O(L^d)$ 控制到任意负幂，因 $r\ge L^\theta$。式 (6) 也适用于 $q=0$，此时 $A_0=1$。

对 $q\ge1$，有
$$
                          1-A_q\le C c_q/L .                         \tag{7}
$$
取 $W=|M|v_q(n)/(\pi|M|^2)^{1/2}$，由[层差共轭和球谐弦长界](filter.md#在方向投影上用尽热迹的主项)，其单步 Dirichlet 型至多 $C c_q/B$。将 $W$ 投到首副本之和，其余部分平方范数由本页第一节至多 $C c_q/L$。按 $O(N)$ 等变性，该投影是 $F_q$ 的常数倍。因 $W$、$F_q$ 二阶归一，选取符号后 $\pi|W-F_q|^2\le2C c_q/L$。$W$ 逐样本平行于 $v_q(n)$，故得 (7)。这一步没有先假设 $A_q$ 的幂次速度。

对任一 $q\ge1$，有
$$
      0\le1-p_q(\cos\alpha)\le C c_q\tau x^2,\qquad
      1-p_q(\cos\alpha)
        =\frac{c_q}{2(N-1)}\tau x^2+O(c_q^2\tau^2 x^4).
$$
首式为弦长界。次式沿一条大圆把 $p_q$ 写成频率至多 $q$ 的余弦的凸组合，二阶导数在零处是 $-c_q/(N-1)$，四阶导数绝对值至多 $q^4$。以此测试 (3)，用 $D\,d\mu_N$ 归一化后的二阶 $x$ 矩为 $(N-1)/\rho+O(\tau)$，四阶矩有界。由 (6) 的零阶和第 $q$ 阶作差，
$$
      1-e^{-lE_q} A_q
             = c_q\tau\left[\frac1{2\rho}
                               +O(L^{-b}+ c_q\tau)\right]
                     \qquad(1\le q\le L^{1/2-\delta}).
$$
由 (7)，去掉 $A_q$ 在方括号中至多多付 $C/(L\tau)=C/r$。因 $c_q\tau\le C L^{\theta-2\delta}$，对剩余指数取对数并缩小 $b$，即得 (1)。式 (2) 用第一节的补空间隙和[比热估计 (1)、(6)](budget.md)即可。
