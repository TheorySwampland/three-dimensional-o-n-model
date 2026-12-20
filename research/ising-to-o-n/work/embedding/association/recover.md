# 有序相的纵向长波可由横向记录重构

设 $N\ge5$，$\beta>0$。取三维最近邻铁磁单位球面模型的任一平移遍历零场 Gibbs 态 $\nu$，设其磁化为 $m e_X$，$m>0$。由[磁化长度分类](../../continuity/sphere.md)及[正场逼近](../../continuity/face.md)，$m$ 是平移不变态的磁化长度上界，且 $\nu$ 可由齐次正场 $h_L\downarrow0$ 的偶周期格极限得到。

任取一个完全横向的 $d=N-4$ 维投影 $p$，令
$$
 s_i=(p_i,u_i),\qquad u_i=(X_i,Y_i,Z_i,T_i).
$$
给定自旋，沿用[整数记录](count.md#抽样)的单块版本，独立抽每边的标准 $d$ 维高斯 $G_{ij}$，令
$$
 W_{ij}=G_{ij}+\sqrt\beta(p_i+p_j),\quad
 b_i=\sqrt\beta\sum_{j\sim i}W_{ij},\quad
 z_i=|p_i|\,|b_i|.
$$
各点独立抽取非负整数
$$
 \Pr(K_i=k\mid s,W)=
 \frac{(z_i^2/4)^k}{k!(d/2)_k\,\Phi_d(z_i)},\qquad
 \Phi_d(z)=\int_{S^{d-1}} e^{z\sigma_1}\,d\omega(\sigma).
$$
若 $d\ge2$，最终只保留每点一个整数 $K_i$。若 $d=1$，对 $K_i=0$ 的点再保留[单轴上阈值](threshold.md#五分量的单轴版本)，即给定 $x=|p_i|^2$ 及 $K_i=0$ 再独立抽取
$$
 y_i\sim\sqrt x\left(\delta_1(dy)+
              \tfrac12 \mathbf1_{\{x<y<1\}} y^{-3/2}\,dy\right).
$$
这些例外点几乎必然有 $x>0$。把最终记录的 $\sigma$ 代数记作 $\mathcal R$，不保留 $W$。

**定理。** 取 $Q_R=[-R,R]^3\cap\mathbb Z^3$，有
$$
 \boxed{\qquad
 \lim_{R\to\infty}R^{-5}\mathbb E
       \operatorname{Var}\!\left(\sum_{i\in Q_R} X_i\ \middle|\ \mathcal R\right)
       =0 .
 \qquad}                                                           \tag{1}
$$
特别地，给定整个 $p$ 也有同一结论，因为记录只经过 $p$ 和独立随机数生成。这里允许一次所观测的横向维数 $d$ 任意大。对 $N=5$，只需观测一根横轴。式 (1) 尚不控制后验条件均值本身的方差。

以下把正关联与径向分部积分都留在有限图。取上述偶周期格逼近，角标 $L$ 指原自旋律和相应记录的联合期望。先固定全部局部尺度和 $R$ 再令 $L\to\infty$。所有固定窗联合律均收敛，因为观测局部生成，各连续变量的例外边界均为零测集，整数核有一致指数尾。

## 有限图的条件核

由[整数记录的径向积分](count.md#给定记录后的径向律)和[五分量的单轴处理](threshold.md#五分量的单轴版本)，给定 $(W,\mathcal R)$ 后 $u$ 的条件律仅依赖 $\mathcal R$。故在有限图，$u$ 与 $W$ 给定 $\mathcal R$ 后独立。写
$$
 a_i=X_i^2+Y_i^2,\quad c_i=Z_i^2+T_i^2,\quad
 x_i=1-a_i-c_i.
$$
条件于记录，$u$ 在单位球内的密度相对于体积乘积正比于
$$
 \exp\left(\beta\sum_{ij}u_i\cdot u_j+h_L\sum_i X_i\right)
 \prod_i w_i(x_i),\qquad
 w_i(x)=e^{-3\beta x}
 \begin{cases}
    x^{d/2+K_i-1},&d\ge2\ \text{或}\ K_i\ge1,\\
    \mathbf1_{\{x\le y_i\}},& d=1,\ K_i=0 .
 \end{cases}                                                       \tag{2}
$$
这里 $0\le x\le1$，边和按无向边计。即使 $d>4$ 也只对余下四维用方向比较。这里不需要从分块半径恢复 $p$ 的角律。

令 $C_{ij}=X_iX_j+Y_iY_j$，$D_{ij}=Z_iZ_j+T_iT_j$。在给定 $a,c$ 后，两平面的方向分别为非负同轴场及零场的 XY 模型。$(a,c)$ 的条件律对 $a$ 增、$c$ 减的偏序正关联。确实，单点权 $w_i(1-a-c)$ 对 $a+c$ 对数凹，支撑是两条平行斜线间的带与正象限的交，在上述偏序下为子格。两份方向配分函数保留格条件，见[软球夹逼](../../ising-ii/noisy.md#软自旋的二点夹逼)。因此给定记录，任意 $F=X_v$ 的方向条件均值和 $C_{ij}$ 的方向条件均值均随此偏序递增，$D_{ij}$ 的方向条件均值递减。同时
$$
 \operatorname{Cov}(C_{ij},F\mid a,c,\mathcal R)\ge0,\qquad
 \operatorname{Cov}(D_{ij},F\mid a,c,\mathcal R)=0 .
$$
这些比较还说明增加非负纵场使各点的 $X$ 均值不减。取任一不小于零的场值，条件于长度的 $X$ 均值随场不减。长度密度的对数导数也是递增的方向条件均值。

## 横向二次量的后验方差

对局部读数 $F$，记 $S_R(F)=R^{-5/2}\sum_{i\in Q_R}F_i$，下标为平移。用
$$
 B_{R,L}(F,H)=\mathbb E_L\operatorname{Cov}_L
                       (S_R(F),S_R(H)\mid\mathcal R).
$$
这是半正定形式。其对角线不超过原态方差。因此[块最大相关](../../continuity/maximal.md)给半径 $r$ 的固定局部自旋读数
$$
 \limsup_{L\to\infty}B_{R,L}(F,F)\le C(1+r)\|F\|_{L^2(\nu)}^2
 \qquad(R>r).                                                       \tag{3}
$$
下文说一个量趋零均指先对 $L$ 取绝对值上极限，再送 $R\to\infty$。

任意两根横轴 $Y,Z$ 都有
$$
 \operatorname{Var}_\nu S_R(Y^2-Z^2)\longrightarrow0.                \tag{4}
$$
事实上由[横向二阶支配](../../ising-ii/prism/flow.md#二阶支配)及旋转对称，
$$
 0\le \nu[(Y_i^2-Z_i^2)(Y_j^2-Z_j^2)]
   =4\nu(Y_i Z_i Y_j Z_j)\le 4\nu(Y_iY_j)^2
   \le C(1+|i-j|)^{-2}.
$$
两端求和即可。

另有 $B_{R,L}(|p|^2,|p|^2)\to0$，即使没有一项逐点精确长度记录。关键等式是
$$
 \mathbb E_L[4K_i(K_i+d/2-1)\mid s,W]=z_i^2.
$$
由 (2) 式所用的[抽样级数](count.md#抽样)把正次数移低一即可。定义估计量
$$
 P_i^\epsilon=\mathbf1_{\{|b_i|>\epsilon\}}
              \frac{4K_i(K_i+d/2-1)}{|b_i|^2}.
$$
零分母时取零。给定原自旋，$\mathbb E_L(P_i^\epsilon\mid s)=|p_i|^2-f_i^\epsilon(s)$，其中
$$
 f_i^\epsilon(s)=|p_i|^2\Pr(|b_i|\le\epsilon\mid s)
      \le C\epsilon^d .
$$
这是固定一阶邻域连续读数，因为给定自旋的 $b_i$ 是协方差 $6\beta I_d$ 的高斯平移。给定原自旋，估计量噪声只在相邻点可能相关，且固定 $\epsilon>0$ 时有统一二阶矩。因此长波和的条件噪声方差至多是 $C_\epsilon R^{-2}$。估计量虽然还读 $W$，但被估计的 $|p_i|^2=1-|u_i|^2$ 在有限图给定 $\mathcal R$ 后与 $W$ 独立。故用 $S_R(P^\epsilon)$ 加上偏差的确定均值来估计，
$$
 \limsup_L B_{R,L}(|p|^2,|p|^2)
 \le C_\epsilon R^{-2}+\operatorname{Var}_\nu S_R(f^\epsilon)
 \le C_\epsilon R^{-2}+C'\epsilon^{2d}.
$$
先送 $R$ 再送 $\epsilon\downarrow0$。结合 (4)，任一横向坐标的平方与 $|p|^2/d$ 相差若干横向平方差的线性组合。再用单位球面约束，得到
$$
 B_{R,L}(a,a),\quad B_{R,L}(c,c),\quad B_{R,L}(a-c,a-c)\longrightarrow0.  \tag{5}
$$

## 沿固定和的径向积分

在 (2) 中对 $a_i,c_i$ 用保持 $a_i+c_i$ 不变的微分算子，乘子为 $a_i c_i$。两平面各为两维，所以单点体积的长度因子是常数倍的 $da_i\,dc_i$。给定和后，区间两端的乘子为零，且 $w_i$ 沿区间为常数，故有截断时也无需对它求导。对 $F=X_v$、$i\ne v$，分别带和不带 $F$ 作积分并相减，得
$$
 2\operatorname{Cov}(a_i-c_i,F\mid\mathcal R)=
 \beta\sum_{j\sim i}\operatorname{Cov}(c_i C_{ij}-a_iD_{ij},F\mid\mathcal R)
 +h_L\operatorname{Cov}(c_iX_i,F\mid\mathcal R).
$$
令 $D^+_{ij}=c_i(C_{ij}-1)$、$D^-_{ij}=a_i(1-D_{ij})$。二者给定记录后与 $F$ 的协方差均非负。对方向条件均值只需 $0\le\mathbb E(C_{ij}\mid a,c,\mathcal R),\mathbb E(D_{ij}\mid a,c,\mathcal R)\le1$ 及单调性，方向条件协方差的符号在前面已经给出。于是
$$
 0\le\beta\operatorname{Cov}(D^+_{ij},F\mid\mathcal R)
   \le(2+6\beta)\operatorname{Cov}(a_i-c_i,F\mid\mathcal R)+2h_L .
$$
对两个窗口求和，$i=v$ 仅给 $O(R^{-2})$，场误差固定 $R$ 时随 $L$ 消失。由 (3)、(5) 和 Cauchy–Schwarz，$B_{R,L}(D^+_{ij},X)\to0$。

取 $U_\epsilon=\min(1,c_i/\epsilon) C_{ij}$，则
$$
 D^+_{ij}-\epsilon U_\epsilon=(c_i-\epsilon)_+C_{ij}-c_i,\qquad
 \epsilon U_\epsilon-c_i=\min(c_i,\epsilon)C_{ij}-c_i
$$
给定记录后与 $F$ 的协方差也非负。故 $B_{R,L}(U_\epsilon,X)\to0$。在原态中 $c_i>0$ 几乎处处，由 (3) 可送 $\epsilon\downarrow0$，得 $B_{R,L}(C_{ij},X)\to0$ 于任一近邻边。

## 路径与块平均

对固定有限组原边，把第一平面上的耦合从 $\beta$ 降至 $\beta-d_e$，$0\le d_e\le\beta/2$。由[有限降耦和路径提取](longitudinal.md#降低纵向块的有限组键)，有
$$
 |\operatorname{Cov}(\exp(-\sum d_e C_e),F\mid\mathcal R)|
 \le C\sum_e d_e\operatorname{Cov}(C_e,F\mid\mathcal R).
$$
具体地，给定 $(a,c)$ 后只改第一平面，方向协方差的双角非负级数比较常数与长度一致。条件配分比也只依赖 $a$，其下降差由原 $C_e$ 条件均值的上升差控制。对 $(a,c)$ 用上述偏序的正关联即可。因而所引证明不要求 $c_i=1-a_i$。

对一条固定路径取上述指数的有限差分，用 (3) 送差分步长趋零，得到路径上 $C_e$ 乘积与 $X$ 的 $B_{R,L}$ 配对趋零。方向余弦展开中两条贯通的同向项合给路径端点的 $C_{ij}$ 乘以内部 $a$ 之积和正常数。其余各项给定记录后与 $F$ 的协方差非负，理由是第一平面的非负场和振幅正关联。用内部 $a$ 之积的下截断以及 (3) 去掉该乘积，正如[路径到任意两点](longitudinal.md#从路径到任意两点)。同点由 $C_{ii}=a_i$ 已知，故对任意固定 $i,j$ 都有 $B_{R,L}(C_{ij},X)\to0$。

对固定 $b$ 令 $V_b$ 为 $Q_b$ 中 $(X,Y)$ 的平均。于是 $B_{R,L}(|V_b|^2,X)\to0$。写
$$
 |V_b|^2=m^2+2m((V_b)_X-m)+|V_b-(m,0)|^2 .
$$
由[纯态高斯支配](../../continuity/ergodic.md)，末项在 $\nu$ 中的二阶范数为 $O(1/b)$，在 (3) 中代入，和 $X$ 配对所付误差至多 $C/\sqrt b$。固定 $b$，以 $(V_b)_X$ 代替 $X$ 的长波和只引入 $O_b(R^{-1/2})$ 的确定上界。再送 $b\to\infty$ 并用 $m>0$，便得
$$
                     B_{R,L}(X,X)\longrightarrow0.                  \tag{6}
$$

## 把预测传到固定纯态

条件方差的上界不自动随联合弱极限传递。这里只需传递条件单点均值的有限组线性组合。给定记录，将 (2) 的场强改为固定 $h>0$，记所得均值为 $m_i^{L,h}$。当 $h_L\le h$ 时，有限图上有
$$
 0\le m_i^{L,h_L}\le m_i^{L,h}\le1.                                \tag{7}
$$
这里记录仍按原来的 $h_L$ 抽取。由[整数记录的正场锁定](count.md#软球模型)及[单轴上阈值的锁定](threshold.md#五分量的单轴版本)，固定 $h$ 时 $m_i^{L,h}$ 可以用只读有限记录的有界函数在均方下一致逼近，先取充分大的壳，再令 $L$ 增长。整数尾对有限图一致，上阈值情形的锁定常数不依赖阈值。于是固定有限多个这样的读数和原自旋有共同联合极限。记极限读数为 $m_i^h(\mathcal R)$。

有
$$
                        \lim_{h\downarrow0}\mathbb E_\nu m_i^h=m.       \tag{8}
$$
下界由 (7)。上界所需的平稳重拼如下。保留 $\nu$ 的 $(W,\mathcal R)$，根据记录在余下的四维取共同正场内部极限。给定 $u$ 后，按长度 $\sqrt{1-|u_i|^2}$ 和场 $b_i$ 取各点的 $p_i$ 方向，单轴时同样按该场补符号。该补全核与原始联合律相同，因为整数和上阈值的抽样只依赖长度和 $W$。这组拼合律平移不变。沿 $h\downarrow0$ 任一联合聚点，给定全部 $(W,\mathcal R)$ 的 $u$ 律满足 (2) 的零场局部更新核。具体可用任意有界连续的记录柱函数和盒外读数乘局部更新公式并取极限，记录边缘固定、整数紧及 $y_i>0$ 几乎处处保证通过极限。原始联合律给定记录也满足此核，由对原自旋窗更新并乘入高斯与计数的局部密度得到。两步补全在聚点中保持相同。

因此两份 $u$ 律在任意方盒中给定相同的全记录后，都相对于同一自由参考有表面积阶的对数密度比。唯一跨界作用是 $u$ 的近邻点积。用相同的条件方向核和记录边缘积分，再只留自旋，密度比界仍成立。由[表面积熵论证](../../ising-ii/quartet.md#固定一个方向块)，聚点的自旋边缘是原模型平移不变 Gibbs 态，所以它的 $X$ 均值至多 $m$，证得 (8)。这个上界不需要预先证明给定无限记录的零场 Gibbs 态唯一。

最后对固定 $R$ 以 $S_R(m^h)$ 估计 $S_R(X)$。由固定 $h$ 时的联合极限、有限图上的条件正交投影和 (7)，
$$
 \begin{aligned}
 \mathbb E_\nu\operatorname{Var}(S_R(X)\mid\mathcal R)
 &\le \mathbb E_\nu|S_R(X)-S_R(m^h)|^2\\
 &\le\limsup_L B_{R,L}(X,X)
       + R^{-5}|Q_R|^2(\mathbb E_\nu m_0^h-m).
 \end{aligned}
$$
这里用 $(m_i^{L,h}-m_i^{L,h_L})^2\le m_i^{L,h}-m_i^{L,h_L}$ 及平移不变性。先在这个固定 $R$ 上令 $h\downarrow0$，再由 (6) 送 $R\to\infty$，得到 (1)。

## 尚余的标量问题

给定记录后纵向二阶误差已经消失，所以若纵向振幅严格正，同一非零高斯长波必须可以从任意一份这样的纯横向记录中重构。各横向坐标平方差没有长波，却仍可能有共同的标量长波。这正是单靠 (4) 和 (1) 不能排除的情形。
