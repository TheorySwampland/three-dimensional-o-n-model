# 条件资料的角度倍增和跳跃代价

**研究推导，待复核。** 沿用[撤场方向](profile.md#条件律和结论)的三维临界模型、偶周期选态、W、可积二荷纪录和极限次序。$N\ge3$ 固定，$G$ 允许任意正 Yukawa 混合。这里给出合并两根磁轴的熵代价，控制[牛顿情形的合并](../plateau/gather.md)在非局部逆核下多出的项。以下 $P$ 可有零集。

## 资料熵不等式

只取两根隐藏磁轴，视为复平面，写 $F=Pn$，其中 $P=|F|$，$|n|=1$，$n$ 在零集上任取。$F_j=Pn^j$，$j\in\mathbb Z$。用[逆核能量](../rotation/energy.md)中 $\mathcal E(H)=\|H\|^2$ 的跳跃测度 $J$，置
$$
 \begin{aligned}
       D_j &= \|F_j\|^2-\|P\|^2,\\
       B_j &= j^2 D_1-D_j\\
          &=\frac12\int dx\int J(dz)\,P(x)P(x+z)
             \left(j^2|n(x)-n(x+z)|^2
                         -|n(x)^j-n(x+z)^j|^2\right)\ge0 .
 \end{aligned}
$$
各 $F_j$ 在磁能量空间。确实复平面上的变换 $v\mapsto |v|(v/|v|)^j$ 在零点补零为 Lipschitz 映射，故按[局部紧性](profile.md#能量空间及有界熵的长度)中的逼近及差分界即可。当梯度项出现时，在非零处径向导数不变，切向导数长度乘 $|j|$，两者正交，在零集上各分量的弱导数几乎处处为零。因此 $B_j$ 只剩所示跳跃项。

设任意一列资料律 $Q$ 相对于 $Q_F$ 的熵是 $o(t^2)$，包括 $Q=Q_F$。则每个整数 $j\ge2$ 有
$$
 \boxed{\quad
    \limsup_t\frac{(j^2-1)\mathsf D(Q\mid Q_{F_0})
                        +\mathsf D(Q\mid Q_{F_j})}{t^2}
                     \le \frac12 B_j .
          \quad}                                                     \tag{1}
$$
特别是
$$
    B_2=\frac12\int dx\int J(dz)\,P(x)P(x+z)|n(x)-n(x+z)|^4 .
$$
若 $n=e^{\mathrm i\epsilon u}$，$u$ 有界且 $P u$ 有有限能量，则 $B_2=O(\epsilon^4)$。因为 $\iint P(x)P(x+z)(u(x)-u(x+z))^2J(dz)dx$ 有限，这由将 $Pu$ 的差分拆开、对 $P(x)^2$ 与 $P(x+z)^2$ 分别估计即得。单一 Yukawa 核的 $J=0$，所以可无损重复合并。一般情形只得到上界 (1)。

还可在原来的磁倾斜中另加固定其余轴的轮廓 $V$，即把 $Q_{F_j}$ 同时换成 $\mu_{F_j+V}|_{\mathcal H_I}$。这些轴均为资料可见。对任意更大的隐藏真子块，取 $Q=\mu_{F+V}$ 在该子块资料上的限制，同样的熵上界成立，因为可将两轴的结论投回较粗资料。

## 强制方向

写 $\mu^V=\mu_V$，两轴的无场参考条件律在此改变后仍为 $K_I$，两轴边缘仍为原高斯。以下 $Q_U$ 都指 $\mu_{U+V}$ 的资料边缘。令 $\eta_{t,U}$ 是先按 $Q$ 抽资料，再依 $\mu_{U+V}$ 的条件律补齐。记
$$
      d_t=t^{-2}\mathsf D(Q\mid Q_0),\qquad
      a_t(U)=\mathbb E_Q A_I(U).
$$
则
$$
   t^{-2}\mathsf D(\eta_{t,U}\mid\mu^V)
                 =d_t+t^{-1}\mathbb E_{\eta_{t,U}}\mathsf X(U)-a_t(U).
                                                                    \tag{2}
$$
如[有界熵下的轮廓](../plateau/gather.md#有界熵下的轮廓)和同页[只换条件律](../plateau/gather.md#只换条件律)，在 $U=F$ 处得到 $\mathsf X(U')/t\to(U',F)$ 于一阶均值，对每个两轴测试 $U'$ 成立，并有
$$
                    d_t-a_t(F)=-\tfrac12\|F\|^2+o(1).
$$
同时 $d_t$ 有界，对其余固定 $U$，(2) 两边各项均有界，因 $a_t(U)\ge0$ 且可用 $a_t(2U)\le d_t+2\|U\|^2$ 及凸性。于是这些补全律相对原 $\mu$ 的熵都是 $O_U(t^2)$，可对 $d\mu^V/d\mu$ 的对数用外轴磁测试的一阶界。

因此在 $\eta_{t,U}$ 下可对两根磁轴应用[有界熵的长度](profile.md#能量空间及有界熵的长度)，记极限轮廓为 $H$。对 $\eta_{t,F}$ 有 $H=F$，(3) 的资料读数由共有边缘 $Q$ 固定，故每个 $U$ 都有 $|H|=P$。并有
$$
         \liminf_t t^{-2}\mathsf D(\eta_{t,U}\mid\mu^V)
                                  \ge\tfrac12\mathbb E\|H\|^2
$$
在所取子列上成立，因参考律的两轴边缘为原高斯。这些结论也说明可直接在任意固定 $\mu^V$ 底律下工作，并未对额外变化后的余张量尾作假设。

固定 $j$，取 $0\le w_L\le1$ 光滑紧支，在半径 $L$ 的球上为一。令
$$
     U_i=G(\lambda w_L n^i),\qquad M_L=\int w_L P,\qquad
       C_i(t)=a_t(U_i)-a_t(F)-\lambda M_L+\|F\|^2
                    \quad(0\le i\le j).
$$
实内积下 $\lambda>0$。在 $t$ 的任一共同极限，(2) 给出
$$
   \lim C_i(t)
       \le\tfrac12\|F\|^2-
             \mathbb E\left[\tfrac12\|H\|^2+
                         \lambda\int w_L(P-H\cdot n^i)\right],
                                                                    \tag{3}
$$
这里 $H$ 取对应 $U_i$ 的极限。另一方面，按 $F$ 下的条件均值作配分凸性有 $C_1(t)\ge-o_t(1)$。

## 保留两个熵

[两份圆周](../plateau/torsion.md#两份圆周)给出
$$
     C_{i+1}(t)+C_{i-1}(t)+2C_0(t)\ge2C_i(t)+2C_1(t).
$$
可测相位的传递见[共同条件律](../plateau/gather.md#共同的条件律极限)，实指数先用固定的有界可测窗逼近。取二次差分后累加即有
$$
                 C_j(t)+(j^2-1)C_0(t)\ge j^2 C_1(t).
                                                                    \tag{4}
$$
故在 $t$ 极限后，$C_0,C_j$ 两者均有与 $\lambda,L$ 无关的下界，因为 (3) 给二者上界。于是对于这两份 $H$，(3) 控制平均能量，又控制非负罚项。先送 $\lambda\to\infty$，再送 $L\to\infty$，得到
$$
                     \mathbb E(F_i,H)\longrightarrow\|F_i\|^2
                                               \qquad(i=0,j).
$$
事实上在任意固定球上用 $|H-F_i|^2=2P(P-H\cdot n^i)$，先截断 $P$ 再用 $P^2$ 局部可积去掉截断，得局部平均二阶收敛。能量内积只须利用平均能量有界，将 $F_i$ 用有限光滑磁窗生成的能量向量逼近即可。

对 $a_t(F_i)$ 在 $U_i$ 使用配分凸性，有
$$
   a_t(F_i)-a_t(F)
       \ge C_i(t)+\lambda M_L-\|F\|^2
                      +t^{-1}\mathbb E_{\eta_{t,U_i}}\mathsf X(F_i-U_i).
$$
先送 $t$ 时，$\mathbb E(U_i,H)\le\lambda M_L$。用准确的资料密度
$$
      t^{-2}\mathsf D(Q\mid Q_{F_i})
                  =d_t-a_t(F_i)+\tfrac12\|F_i\|^2
$$
可知在三次极限中，左边的上界为
$$
                \tfrac12(\|F\|^2-\|F_i\|^2)-\lim C_i(t)+o(1)
                                       \qquad(i=0,j),
$$
其中 $o(1)$ 随最后两次极限消失。可先取实现 (1) 上极限的列，再对整数 $\lambda,L$ 同时取上述聚点。因此按 (4) 的系数相加、用 $C_1\ge0$，就得 (1)。

这项代价也可反方向读成已知信息导致的跳跃下界。若某一对轮廓 $F,F_0$ 的真实外轴资料在 $t^2$ 熵单位上有严格正的下限，则单质量已被排除，且 $B_2$ 至少是该下限的六倍。压强的主项还不能说明该下限严格为正。
