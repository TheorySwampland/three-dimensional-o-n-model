# 固定周期内的指数精度局部实现

**研究推导，待复核。** 取三维最近邻各向同性 XY 的 $\beta_\chi$。本页针对[无缝传播](../equality/full.md)中的有限周期几何。局部实现的范数上界暂允许指数增长。需要误差下降的指数任意大于范数增长的指数，且误差仍可写成带固定时间留白的紧支欧氏块，以便把局部实现本身送回全格。

## 结论

空间取 $n\times n$ 周期整数面，$n$ 是四的倍数。以 $A$ 为顶本征值归一的正转移，$H=-\log A$，$P_u=\mathbf1_{[0,u]}(H)$。令 $0<r<1/10$ 固定，可任取小。取同层自旋乘子收缩 $W$，支在 $[-\epsilon n,\epsilon n]^2$。定义
$$
 \begin{aligned}
 G_{m,t}(W)
    &=\int_{\mathbb R}\frac{e^{-s^2/(4\gamma m)}}{\sqrt{4\pi\gamma m}}\,
          e^{i(t+s)H}W e^{-i(t+s)H}\,ds ,\\
 f_{m,t}(v)&=\exp(itv-\gamma m v^2).
 \end{aligned}                                                       \tag{1}
$$
$G_{m,t}$ 在输出能量 $b$、输入能量 $a$ 间乘以 $f_{m,t}(b-a)$。给定任意固定 $J_0\ge100$，有 $\epsilon,\gamma,c,\lambda,\sigma,\kappa_0>0$ 及 $C<\infty$，使每个固定 $0<\kappa<\kappa_0$、$m=\lfloor\kappa n\rfloor$、$|t|\le c m$ 时，下述结论对充分大 $n$ 成立。所列常数都可独立于 $\kappa$ 选择。

1. 有支在 $[-rn,rn]^2$ 的同层算子 $Z$，满足
   $$
   \boxed{\quad
        \|Z\|\le e^{\sigma m},\qquad
        \|(Z-G_{m,t}(W))P_\lambda\|
        +\|(Z^*-G_{m,t}(W)^*)P_\lambda\|\le e^{-J_0\sigma m}.
   \quad}                                                            \tag{2}
   $$
2. 有系数 $p_l$，$0\le l\le C m$，$\sum_l|p_l|\le e^{Cm}$，使
   $$
      \left\|\left(\sum_l p_l A^l W A^{-l}-G_{m,t}(W)\right)
                     P_\lambda\right\|\le e^{-J_0\sigma m}.           \tag{3}
   $$
   同一公式对 $W^*$ 使用同样的 $p_l$。负幂只作用于低能带。此项对全格自由平面也成立，不涉及有限周期的局部实现。

## 两种次数的同一对多项式

写 $f=f_{m,t}$，令 $x=e^{a-b}$。取 $0<r_0<1/100$ 充分小。对任一固定 $D\ge1$ 及整数 $m\le N\le Dm$，有次数至多 $C N$、幂系数绝对和至多 $e^{C N}$ 的多项式 $P_N,Q_N$。它们分别匹配
$$
                   f(-\log x),\qquad f(\log x)
$$
在 $x=1$ 的 Taylor 系数至次数 $\lfloor c_0 N\rfloor$，并在 $0\le x\le e^{r_0}$ 上连同一次导数逼近上述函数，误差至多 $e^{-c_1 m}$。两个函数在零处补零。

直接用[二项式拼接](../../ising-iii/cutoff.md#兼顾全谱误差及低能-taylor-系数的多项式)。具体取 $d_0\in(0,1/8)$，$e^{r_0}-1<d_0/16$。在 $|x-1|\le d_0$ 的复盘上两个芽均有界于 $e^{C_0(\gamma m+|t|)}$。取 $k=\lfloor c_0 N\rfloor$ 阶 Taylor 多项式 $J_k$，在半盘内误差连同一次导数至多 $C N^2 2^{-k}e^{C_0(\gamma m+|t|)}$，幂系数绝对和至多 $e^{C_2 k+C_0(\gamma m+|t|)}$。以 $u=x e^{-r_0}$ 及
$$
          (1-d_0/2)e^{-r_0}<\alpha<(1-d_0/4)e^{-r_0}
$$
作二项尾 $B_N=\sum_{j\ge\alpha N}\binom Nj u^j(1-u)^{N-j}$。在 $x\le1-d_0/2$ 上 $B_N$，在 $x\ge1-d_0/4$ 上 $1-B_N$，连同一次导数都至多 $e^{-c_2 N}$。后者在 $1$ 的一个固定小复盘仍成立，常数可减小。将 $1-B_N$ 在 $1$ 的 $k$ 阶 Taylor 多项式加回 $B_N$，所得 $\widetilde B_N$ 的修正量在幂系数和下至多 $e^{-c_2 N+C_3 k}$。

对两个芽各取 $\widetilde B_N J_k$。先取 $c_0$ 小使修正及 $B_N$ 的左尾吸收 $J_k$ 的增长，再取 $\gamma,c$ 充分小使半盘误差指数小。剩余区间 $0\le x\le1-d_0/4$ 上原函数及导数由高斯因子直接给 $e^{-c_1 m}$，过渡区用 $0\le B_N\le1$ 和 $|B_N'|\le C N$ 时还须避免 $N$ 大于 $m$ 所致的损失。这里 $N\le Dm$，故只需减小 $c_1$。上述参数的选择与 $D$ 无关，起用的 $m$ 可随之改变。

将 $P_N$ 误差记作 $E_N$。由
$$
 E_N(e^{a-b})=E_N(e^{-b})+
 \int_0^\lambda\mathbf1_{a\ge u}\,e^{u-b}E_N'(e^{u-b})\,du,
                      \quad 0\le a\le\lambda\le r_0
$$
分离输入投影和输出乘子，算子范数的误差至多 $C e^{-c_1m}$。同理用 $Q_N$ 处理只限制输出。这里可先按有限谱段求和，再用谱积分，见[固定带估计](../energy/band.md#固定原始能带)。$N=m$ 时得到 (3)，最后再选 $\sigma$。

## 先固定外能量带

取 $S=[-rn,rn]^2$，$Y$ 为 $S^c$ 上的任意收缩。取满足[短周期选权](../equality/full.md#在短图上选权)的 $d\asymp rn$，可取在 $rn/4$ 与 $rn/2$ 之间，满足引用处的固定整除要求。令原热留白 $L=qd$，$q$ 是该文充分大的固定二次幂。减小 $\epsilon$ 使 $W$ 满足所需的中心支撑条件。

这次在 $P_N,Q_N$ 中取 $N=\lfloor\kappa_*d\rfloor$，其中 $\kappa_*>0$ 足够小但**先固定**，再取 $\kappa_0$ 使 $N\ge m$。用 $P_N,Q_N$ 的系数 $p_{Nl},q_{Nl}$，有某个 $c_2'>0$ 使
$$
 \left\|\sum_l q_{Nl} A^{L-l} W A^l Y A^L
        -\sum_l p_{Nl} A^L Y A^l W A^{L-l}\right\|
                   \le e^{-c_2'n}.                                    \tag{4}
$$
所需消去条件是 $Q_N(e^z)-P_N(e^{-z})$ 的零点阶数至少 $k+1$，由构造成立。具体在本 $n,n$ 截面直接取左侧矩阵的 Hilbert–Schmidt 平方，时间周期为 $4qd$。对两个时间槽使用[有号内插入与外部收缩](../equality/full.md#磁消去与原格传播)，不再需要该文横向复制所得的其余六胞。于是指数负项为 $-c_3\kappa_*\log(1/\kappa_*)d$，正项为 $O(\kappa_*d)+o(d)$。归一平环面热迹为 $e^{o(d)}$。在 $\kappa_*$ 充分小后即得 (4)。这里每一外支撑在两槽都可接近整个周期，代价无关其维数。

给 $Y$ 加任意维数至多 $e^{\alpha n}$ 的辅助系统，逐个矩阵元用 (4)，仅多付 $e^{\alpha n}$。撤去两端 $A^L$ 至 $P_\Lambda$ 多付 $e^{2L\Lambda}$，取 $\alpha,\Lambda$ 充分小且 $\Lambda\le r_0$。再用上一节的谱误差，此时整块算子直接估计，不付维数或指数。得到
$$
                 \|P_\Lambda [G_{m,t}(W),Y]P_\Lambda\|
                         \le e^{-c_4 m}.                              \tag{5}
$$
重要的是这里 $\alpha,\Lambda,c_4>0$ 全部独立于之后可任取小的 $\kappa$。伴随也满足 (5)。

## 有限次数的酉扩张

取大整数 $J\ge 100 J_0$，再取
$$
      0<v<\min(\alpha/4,\Lambda/4),\qquad 0<w<v/(100J).
$$
将 (1) 的谱乘子乘一个固定光滑函数 $\chi$，支于 $(-w,w)$，在 $[-w/2,w/2]$ 为一。记所得算子为 $B$。有某个 $c_5>0$ 使
$$
 \|B-G_{m,t}(W)\|\le e^{-c_5m},\qquad
 B P_u=P_{u+w} B P_u ,
$$
伴随也有相同能量转移限制。第一式用 $(1-\chi)f$ 的 Fourier 变换 $L^1$ 范数，由其 $H^1(\mathbb R)$ 范数控制，取高斯尾界即可。第二式见[能量转移](../../ising-iii/band.md#固定能量转移)。相应 (5) 仍成立，允许把 $c_4$ 减小。

选 $\sigma>0$ 充分小，使 $100 J\sigma$ 小于前述各正误差指数。令 $M=e^{\sigma m}$，$X=B/M$，以一个二元内标号取酉
$$
     U=\begin{pmatrix}
        X&(1-XX^*)^{1/2}\\ (1-X^*X)^{1/2}&-X^*
       \end{pmatrix}.
$$
两个根号的幂级数分别保留至 $J$ 次。由于 $\|X\|\le2/M$，算子范数尾至多 $e^{-J\sigma m}$。每个保留词转移能量不超过 $2Jw<v/8$。因此
$$
  \|(1-P_v)U^*P_{v/2}\|\le C e^{-J\sigma m},\qquad
  \|P_v(U^*YU-Y)P_v\|\le C_J e^{-J\sigma m}.                          \tag{6}
$$
第二式用 $U^*[Y,U]$，对截断词展开交换子，各项在 $[Y,B]$ 或 $[Y,B^*]$ 两端的能量不超过 $v+4Jw<\Lambda$，故可用 (5)。$Y$ 在二元内标号上恒等，外部辅助系统仍保留。

普通周期热迹给
$$
             2\operatorname{rank}P_v
                \le2e^{nv}\operatorname{Tr}A^n\le e^{\alpha n}.
$$
故每个支在 $P_v$ 和二元内标号上的密度矩阵都可用所允许的外标号纯化。(6) 使原纯化与经 $U$ 后纯化在外部和外标号上的边缘相距至多 $C_J e^{-J\sigma m}$。由[同时纯化及极小极大](../energy/band.md#只在输入端限制能量的实现)得到 $S$ 与二元内标号上的收缩 $C$，使
$$
                \|(C-U)P_v\|\le C'_J e^{-J\sigma m/2}.
$$
对 $\xi\in P_{v/2}$ 的单位向量，
$$
       \|(C^*-U^*)\xi\|^2
          \le 2\operatorname{Re}\langle \xi,(U-C)U^*\xi\rangle
          \le C''_J e^{-J\sigma m/2},
$$
后一步用 (6) 第一式。取 $Z=M C_{11}$、$\lambda=v/2$，并恢复高斯滤波，得到 (2)。与 (3) 的常数约定同时满足。
