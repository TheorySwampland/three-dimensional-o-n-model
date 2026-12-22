# 固定一处投影比例后的双向半径导数

**研究推导，待复核。** 任意有限图、零场，$J_{ij}\ge0$，$N=3,4$。$q_i>0$ 是自旋平方半径，所有物理标签都包含所在点的实际半径。取前两个实轴的平面 $A$，余下为 $B$，写
$$
       e=N-2,\qquad \lambda=e/2,\qquad \kappa=1+\lambda=N/2,
       \qquad z_i=X_i+\mathrm iY_i .
$$
沿用[实际时间切口 (4)–(5)](active.md#普通链的绝对时间)的双实色质量 $F$、同号三点 $U_i$ 和链测度 $\mu_{gh}^q$；$V=F/2$ 是单实轴质量。所有外窗权都非负，且在求导时固定。以下比较不要求度数、耦合或图大小的一致上界。

## 普通两点和一枚标记

固定任意点 $i$，则
$$
 \boxed{\quad
   -\frac{(N-2)(N+2)}{16q_i^2} U_i(g,h)
       \le \partial_{q_i} V_q(g,h)
       \le \frac{N+2}{8q_i^2} U_i(g,h) .
 \quad}                                                            \tag{1}
$$
特别是[负导数估计](../spur/radial.md)中 $N=4$ 也可取一次幂。右侧常数在单点孤立图和 $g=h=\delta_i$ 取等。还有
$$
 \boxed{\quad
     -2\lambda(\lambda+3)\!\int T_i T_x\,d\mu_{gh}^q
        \le q_i^2\partial_{q_i} U_x(g,h)
        \le 2(\lambda+3)\!\int T_i T_x\,d\mu_{gh}^q .
 \quad}                                                            \tag{2}
$$
允许 $x=i$。式 (1)、(2) 先对每项取正部、负部或绝对值再对两窗的任意非负分拆求和，仍分别由未分拆的右侧时间量支付，绝对值使用两个常数中较大者。

## 其余振幅的条件序

取一张平衡荷表 $\mathcal A$，含 $m$ 枚 $z$ 和 $m$ 枚 $\bar z$，同点两腿各自保留，允许任意非负加权。记 $P(q)=\langle\mathcal A\rangle_q$。用[两块振幅 (1)](color.md#一份公共的底层测度)，$a_j$ 为 $A$ 的平方振幅，$c_j=q_j-a_j$。给定 $a$ 后平面条件均值记为 $P_A(a)$，它对每个 $a_j$ 非负递增，由圆周 Ginibre 和物理半径的显式因子即得。

只在 $i$ 处固定 $a_i=a,\ c_i=c$。把其余振幅及全部角度积去以后的均值记作 $\Psi(a,c)$。有
$$
                   \partial_a\Psi\ge0,\qquad \partial_c\Psi\le0 .
                                                                    \tag{3}
$$
事实上其余振幅 $a_{-i}$ 的密度正比于
$$
   H_2(a,a_{-i})H_e(c,q_{-i}-a_{-i}).
$$
在内部参数上各块的混合对数导数非负，给定 $a,c$ 的条件振幅律满足 FKG 格条件，见[振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)。增大 $a$ 时密度比随 $a_{-i}$ 递增，增大 $c$ 时递减。对 $P_A$ 再计入显式变动即得 (3)。边界可以用连续极限，不把 $i$ 处单点先验的奇性留在归一化条件律中。

写 $\alpha=a_i/q_i$，令 $\psi(\alpha)=\Psi(q_i\alpha,q_i(1-\alpha))$。由全局旋转，$\alpha$ 的边缘恰为 $\beta=\mathrm{Beta}(1,\lambda)$，不随 $q_i$ 变。有
$$
 \begin{gathered}
   P(q)=\int\psi\,d\beta,\qquad
   \psi'=q_i(\partial_a\Psi-\partial_c\Psi)\ge0,\\
       -(1-\alpha)\psi'(\alpha)
              \le q_i\partial_{q_i}\psi(\alpha)
              \le \alpha\psi'(\alpha).
 \end{gathered}                                                     \tag{4}
$$
这里求 $q_i$ 导数时 $\alpha$ 固定。只在完整零场球面图用均匀的单点方向，已经对 $a_{-i}$ 条件化时并不使用该边缘。

$\psi$ 恰为次数至多 $m$ 的多项式。先固定 $i$ 处单位方向为第一基向量，将整套自旋在第一、第三轴的平面内一起转动，使该方向变为
$\sqrt{\alpha}\,e_1+\sqrt{1-\alpha}\,e_3$。这样得到给定新方向的物理律。再在两块内各自作均匀共同转动，就得到只给定 $\alpha$ 的律。每根标签对上述旋转矩阵的元至多一次。转角的正、余弦分别换号给出相同条件平均，故只留偶次幂。有限图上系数可对 $q_i>0$ 光滑求导。于是 (4) 可直接积分。

## 同一点的时间分布

将 $\mathcal A$ 的正负腿指定配对，按普通路径规则对全部配对求和，写 $d\Pi$ 为所得链组测度，质量为 $P(q)$，$T_i$ 为这组链在 $i$ 的全部停留之和。由[共同染色 (2)](color.md#一份公共的底层测度)把所有指定链归给 $A$。给定实际链组后，原振幅比例 $\alpha$ 在这份偏置律上按
$$
                    \alpha=\tau+(1-\tau)\alpha',\qquad
                 \tau=T_i/q_i,\qquad\alpha'\sim\beta                 \tag{5}
$$
抽取。因为剩余图在 $i$ 的单位方向仍均匀。由此
$$
     \psi(\alpha)=\int_{\{\tau\le\alpha\}}(1-\tau)^{-\lambda}d\Pi,
              \qquad 0<\alpha<1 .                                  \tag{6}
$$
确实左边为 $\alpha$ 边缘相对 $\beta$ 的密度，(5) 右边平移伸缩后的密度比正是被积式。这里允许 $\tau=0$ 的原子，其余时间在 $(0,1)$ 内有密度，且 $\tau<1$。所以
$$
    \psi(0)=\Pi\{\tau=0\},\qquad
        d\Pi(\tau\in dt)=(1-t)^\lambda\psi'(t)\,dt
                                      \qquad(0<t<1).                \tag{7}
$$
此处 $d\Pi(\tau\in dt)$ 表时间比例的像测度。(5)–(7) 和多项式性只用整体旋转、指定配对以及所选块为平面，因而对任意整数 $N\ge3$ 成立。用 $\psi'\ge0$ 亦可直接从 (7) 读出。限制 $N\le4$ 的是 (3) 对两个变量分别给出的符号。

特别在 $m=1$ 时，只要有命中，在命中条件下 $\tau$ 恰为 $\mathrm{Beta}(1,\kappa)$，与两端、点和图无关。对 $m=2$，命中后则是 $\mathrm{Beta}(1,\kappa+1)$ 与 $\mathrm{Beta}(2,\kappa)$ 的混合，因为 $\psi'$ 是非负仿射函数。这里对给定端点的所有允许配对求和，不能对已按步列或停留时长筛过的路径作此断言。

## 积分两侧的导数

将 (4) 对 $\beta$ 积分并用 (7)，得到
$$
 \boxed{\quad
       -\lambda\Pi\{T_i>0\}\le q_i\partial_{q_i}P
             \le\lambda\int\frac{T_i}{q_i-T_i}\,d\Pi.
       \quad}                                                       \tag{8}
$$
对任意固定 $m$ 两侧都可用 $C_{m,N}\int\tau\,d\Pi$ 控制。三份积分的权分别为 $(1-t)^\lambda$、$t(1-t)^{\lambda-1}$ 和 $t(1-t)^\lambda$，被积函数均为 $\psi'\ge0$。在次数至多 $m-1$ 的多项式上，带这三种权的 $L^1$ 范数等价即可。

具体地，$m=1$ 时两侧系数分别为 $\lambda(\lambda+2)$ 和 $\lambda+2$，因为命中后 $\mathbb E[\tau]=1/(\lambda+2)$，$\mathbb E[\tau/(1-\tau)]=1/\lambda$。普通两点 $P=F=2V$，$\int T_i\,d\mu_{gh}=U_i(g,h)/2$，故 (1) 成立。

$m=2$ 时把 $\psi'$ 写成 $1-t,t$ 的非负组合，分别按 (7) 积分，系数至多为 $\lambda(\lambda+3)$ 和 $\lambda+3$。对 $P=U_x(g,h)$，两枚同点同号标签的两种接法正是按实际时间在 $x$ 切开，并乘二。因此
$$
                \int T_i\,d\Pi=2\int T_iT_x\,d\mu_{gh}.
$$
这里 $i=x$ 仍成立，因为切开不会损失原来的总停留时间。代入得 (2)。所有比较只针对物理荷表和其非负分拆。没有将 (8) 断言为任意指定步列的逐点界，也没有预设半径导数非负。
