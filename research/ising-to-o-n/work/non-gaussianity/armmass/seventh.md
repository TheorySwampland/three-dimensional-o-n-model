# 在三荷中段保留两个弱磁端的幂

**研究推导，待复核。** 用[中段密度比](middle.md)的三维最近邻球面、$N=3,4$、偶周期磁化率端点和全部记号。先取热力学极限或其上极限。固定 $3/2<\rho<3$，取二进 $R$ 满足 $b_l\lesssim (R/l)^\rho b_R$ 于 $1\le l\le R$。记
$$
       a=\sqrt{g_R},\qquad b=b_R,\qquad H=b^4/a^2.
$$
给 $Q_{C_0 R}$ 内的非负磁窗 $w,W$，格点权不超过 $C_0/(R^3a)$。本页不要求 W 高斯反设。

## 结论

给任意 $\epsilon>0$，有 $\xi>0$，使得对 $i,j\in Q_{C_0R}$，$|i-j|_\infty\ge R^{1-\xi}$，有
$$
 \boxed{\begin{aligned}
     \int D_q(i,j)\,G_q(i,w)^6\,d\mu_{ij}
                            &\lesssim_\epsilon R^\epsilon H (b/a)^{6/7},\\
     \int D_q(i,j)\,G_q(i,w)G_q(j,W)\,d\mu_{ij}
                            &\lesssim_\epsilon R^\epsilon H (b/a)^{2/7}.
 \end{aligned}}                                                     \tag{1}
$$
这里 $q$ 是只扣完这一条 $i\to j$ 普通桥的图，$D_q(i,j)=K_q(i,j)/(q_i^2 q_j^2)$。第二行可用第一行及反向版，再按[三荷 (3)](middle.md#先读中段再计两端)对 $D_q\,d\mu_{ij}$ 用 Hölder 即得。故 [中段问题 (1)](middle.md#先读中段再计两端) 在这段间距上
不必添加两臂门槛，总费用至多
$$
                  C_\epsilon R^{6+\epsilon} b^{30/7} a^{-16/7}.
$$
若沿所用纪录 $g_R\gtrsim R^{x-3}$、$b_R\lesssim R^{p-3}$ 且 $15p<12+4x$，就得到幂次小量。这里没有消除较短间距。

## 给一根普通角偶极取整步差

在有限零场铁磁圆周图上，写 $C(P)$ 为角荷 $P$ 的均值，不计外端半径。任意整数平衡荷 $A,B$ 和正整数 $m$ 满足
$$
          C(B)^{m+1}\,C(A)^{m(m+1)}
                        \le C(B+A)^m C(B-mA).                       \tag{2}
$$
确实由[两份独立圆周的比较](../slow/angle.md#有限图)，
$$
     C(B-lA)^2 C(A)^2
            \le C(B-(l-1)A) C(B-(l+1)A).
$$
对 $l=0,\ldots,m-1$ 各取 $m-l$ 次幂相乘即可。若有零值先加正耦合再取极限。这个离散比较保留了 $B-mA$ 端的高荷。

在中段图 $q$ 上给定前两轴的振幅 $r_u=|z_u|$，令帽表示所得的条件圆周均值，记
$$
      V=\widehat{z_i\bar z_w},\quad U=\widehat{|z_w|^2},\qquad
      K=\widehat{z_i^2\bar z_j^2}.
$$
由[振幅 FKG](../../os/vector/cluster.md#振幅单调差与正链权)及两份非负条件矩的单调性，
$$
              K_q(i,j)G_q(i,w)^6\le\mathbb E_{r\mid q} K V^6 .
$$

加一枚单位圆周点 $v$，以 $\sigma$ 记其角变量的指数形式 $e^{\mathrm i\theta_v}$。取 $\lambda=R^{-\delta}$，$\delta>0$ 留待选小。方括号表原条件角图与独立均匀的 $\sigma$ 一起积分，乘
$$
                 \exp(\lambda\bar\sigma z_w+\lambda\sigma\bar z_w)
$$
后不再归一，置 $Z_*=[1]$。令
$$
        L_+=[z_i^3\bar z_j^2\bar\sigma],\qquad
        L_-=[\bar z_i^4\bar z_j^2\sigma^6].
$$
在新图取 $A=i-v$、$B=2(i-j)$、$m=6$。角度 Ginibre 给 $C(B)\ge K/(r_i^2r_j^2)$，而只保留一次新作用给 $C(A)\ge\lambda V/(r_i Z_*)$。因此 (2) 给
$$
           K V^6\le \lambda^{-6} Z_*^5 L_+^{6/7} L_-^{1/7}.         \tag{3}
$$
事实上左边还可除以 $r_i^{8-22/7}$。振幅为零时按连续极限处理。

## 只保留固定次数

任给大常数 $M$。按 $d\mu_{ij}$ 及 $r$ 的条件律计算，可在左边除以 $q_i^2 q_j^2$ 后舍去 $U>R^\delta$ 及 $\min(q_i,q_j)<R^{-L}$，损失至多 $C_M R^{-M}$，$L$ 预先取到充分大。确实 $K/(q_i^2q_j^2)\lesssim1$，理由与[中段导数](middle.md#先读中段再计两端)的两点方向积分相同，$V\le\sqrt U$。$U$ 在归一中段律下有一致的任意固定阶矩。
这是先用 Jensen，再把中段两端放在另一块的实轴上，和磁窗偶矩反序比较。$w$ 的原方差由[普通增长](../twoplane/regular.md#结论)有界。中段两端各自还余一个空槽，参数为 $N/2>1$，故按[逆余量](../slow/variation.md#逆余量)有一致的一次逆矩。于是可用 Hölder 执行所述截断。

在其余部分，$Z_*\lesssim1$，且 $L_\pm$ 都可仅取新作用展开到固定次数 $l$ 的和 $L_\pm^{(l)}$，使 (3) 右侧除以 $q_i^2 q_j^2$ 后误差在 $C R^{-M}$ 内。确实将复磁窗取绝对值并用条件角图的[单窗高斯上界](../amplitude/tilt.md#一根外腿的高阶相对估计)，第 $n$ 次项至多
$$
                  \frac{(C\lambda\sqrt{n U})^n}{n!}
                             \le (C'R^{-\delta/2})^n .
$$
各系数非负，分数幂用 $|x^\theta-y^\theta|\le|x-y|^\theta$。取 $l$ 足以抵消 $R^{6\delta+4L+M}$ 即可。故由 Hölder 及放开截断只需估计
$$
        \lambda^{-6} I_+^{6/7} I_-^{1/7},\qquad
        I_\pm=\int
          \frac{\mathbb E_{r\mid q} L_\pm^{(l)}}{q_i^2 q_j^2}
                                               d\mu_{ij}.           \tag{4}
$$

## 将中段接到同向端

先设 $w$ 支在边长 $R^{1-\xi}/20$ 的一座格胞内。去掉 (4) 的逆幂，以 $z_i\bar z_j$ 或 $\bar z_i z_j$ 表示指定中段，
再放开这组配法，可以分别用以下固定阶原图磁矩的和上控，$0\le h\le l$，
$$
  \begin{aligned}
       I_+:\quad &\langle z_i^4\bar z_j^3\bar z_w |z_w|^{2h}\rangle,\\
       I_-:\quad &\langle\bar z_i^5\bar z_j z_w^6 |z_w|^{2h}\rangle .
  \end{aligned}                                                     \tag{5}
$$
第二行接回后在 $j$ 还会多出 $|z_j|^2$，给定平面振幅以后用角度矩非负即可丢掉。第一行中段朝 $i$ 端给正荷，第二行给负荷，两个积分可各取一次方向。

恢复逆幂时，可允许任意小的幂损失 $C_\delta R^{4\delta}$ 及 $O_M(R^{-M})$ 加性误差。具体地，先留中段接法。两点剩余的至少两枚同号原腿各需另一次接合，不占指定中段，所以条件于全部边数和配对时，两个逆二次矩的乘积至多为 $C(1+d_i+d_j)^4$，$d_i,d_j$ 为两点总接合数。总数不超过 $R^\delta$ 给第一项。超出时可用 $C e^{d_i+d_j-R^\delta/2}$，在指数系数微调后由更快的指数吸收四次幂。具体 $e^{d_i+d_j}$ 可由在两点的平方半径各乘 $e$ 得到，改动真空配分比有界。此时放开全部配对，固定次数读数只需用确定的振幅上界与 $\|w\|_1\lesssim1/a$ 的多项式代价，即得第二项。用宽纪录及 $b\lesssim g_R$ 可知 $1/a,1/b$ 均为多项式有界。

## 分开两根高荷

在 $i,j$ 最大坐标差方向的中间二分之一段中可取真格面，使两个点在两侧且 $w$ 完整地在其中一侧。两点距镜面至少为 $R^{1-\xi}/5$。对 (5) 用反射 Cauchy。任一侧的点为 $u$，点荷重数为 $m\in\{1,3,4,5\}$，可能同侧还有固定数目的普通窗。则该侧反射范数至多为
$$
       C_l R^{C_l\xi}
        \begin{cases}
             a,&m=1,\\
             b^{m-1}a^{2-m},&m\ge2.
        \end{cases}                                                 \tag{6}
$$
说明小于 $R$ 的镜距只需多付上述因子。在[固定背景移动次数](../slow/quartic.md#在剩余背景上移动次数)的记号中，$C_2$ 由[分离二荷与磁窗 (1)](../offdiagonal/window.md#结论)上控为 $C_l R^{2\rho\xi}b^2$。$C_1$ 上界用普通实色 Wick，把跨面二点上控为 $C R^{\rho\xi}g_R$，点到任一磁窗的响应均至多 $C a$。下界可在全部普通窗的共同包络中加上一座固定远窗，使 $C_1\gtrsim_l g_R$。这与引文的三角式相同，因为点到镜像的二点至少为 $c g_R$，到另选的 $DR$ 远窗至多为 $C a/D$，$D$ 可取大而与 $R$ 无关。对数凹即给 (6)。

因此
$$
       I_+\lesssim C_l R^{4\delta+C_l\xi} \frac{b^5}{a^3},
       \qquad I_-\lesssim C_l R^{4\delta+C_l\xi} \frac{b^4}{a^2},
$$
其中取 $M$ 大便可吸收加性误差。代回 (4) 给出第一行的结论，另有 $R^{10\delta+C_l\xi}$ 的损失。一般 $w$ 分到至多 $C R^{3\xi}$ 个小格胞，在六次矩范数上用三角不等式，多付至多 $C R^{18\xi}$。给定 $\epsilon$，先选 $\delta$ 足够小，再固定 $M,L,l$，最后令 $\xi>0$ 充分小，即得 (1)。

这一比较用于两点之间已走的中段，没有假定普通磁二点沿每一份删量单调。它保留的幂仍不足以单独覆盖全部 $p<3/2$。
