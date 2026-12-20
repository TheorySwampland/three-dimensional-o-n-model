# 正交投影的带噪观测与磁窗四阶亏损

在有限自由图上取零场球面模型，先验是单位球面的均匀概率，边权为 $\exp(J_{ij}s_i\cdot s_j)$，$J_{ij}\ge0$。取非负磁窗 $f$，写 $M=\sum_i f_i X_i$，$X$ 为第一坐标，归一成 $\mathbb E M^2=1$。令
$$
 d=1-\mathbb E M^4/3.
$$
本文对 $N\ge4$ 证明，沿 $d\to0$ 的序列，可同时在所有格点观测 $N-3$ 个正交分量，使每个受 $f$ 控制的磁窗都能以趋零的均方误差读出，而整套记录对剩余分量的磁窗二阶矩仍给出趋零的预测增益。对可随图变化的任意记录事件给出统一界。证明用到带单点权的球面协方差支配，与图的维数、边强和体积无关。

## 给定半径的差额

令 $P$ 是包含 $X$ 的坐标平面，$\rho_i=|P s_i|$。给定整个 $P^\perp$ 投影后，平面角度是自由 XY，边强为 $J_{ij}\rho_i\rho_j$，磁窗变成 $f_i\rho_i$。只给定 $(\rho_i)_i$ 得到同样的角度律。置
$$
 V_2=\mathbb E[M^2\mid \rho],\qquad
 d_2=V_2^2-\tfrac13\mathbb E[M^4\mid\rho].
$$
由[同轴场纵横比较 (1)](../ising-ii/signed.md) 有 $d_2\ge0$。确实，对条件 XY 加场 $hM$，令 $m(h)=\mathbb E_h M$。整体转角给横向磁窗的二阶矩 $m(h)/h$，纵向方差 $m'(h)$ 不超过它。两者之差在 $h^2$ 的系数正是 $d_2$。于是
$$
 \boxed{\quad \mathbb E d_2=d+\operatorname{Var}V_2.\quad}              \tag{1}
$$
这对 $N\ge2$ 成立。譬如 $N=4$ 的两正交平面由同一组半径确定。设互补平面的对应量为 $V_2'$，条件角度独立及整体旋转只直接给出
$\mathbb E V_2 V_2'=\mathbb E M^4/3=1-d$。这条等式自身没有给出 $\operatorname{Var}V_2$ 的上界。

以下 $N\ge4$。在 $P^\perp$ 中取 $k$ 个正交坐标，$1\le k\le N-3$，合写为 $W_i$，预留三个正交坐标 $X,Y,Z$，其中 $X,Y$ 张成 $P$。记 $I=\{i:f_i>0\}$。仅观测 $W_I$，也允许 $I$ 随图增大。

## 一个带外场的二次型

先在原律上乘任意单点权
$$
 \prod_i\exp\{b_i\cdot W_i-a_i|W_i|^2/2\},\qquad a_i\ge0.
$$
本节用尖括号记此律。设
$$
 K_{ij}=\langle Y_iY_j\rangle,\quad p_i=(Kf)_i,\quad
 U=\langle M^2\rangle,\quad D=U^2-\langle M^4\rangle/3,\quad
 C_i=\operatorname{Cov}(M^2,W_i).
$$
$K_{ij}\ge0$ 可由给定其他坐标及 $|Y|$ 后符号的零场铁磁 Ising 律得到。$p_i>0$ 对 $i\in I$ 成立。对支撑在 $I$ 的任意 $g_i\in\mathbb R^k$，写 $J_g=\sum_i g_i\cdot W_i$，则
$$
 \boxed{\quad
 \left(\sum_i g_i\cdot C_i\right)^2
 \le D\left(\sum_{i\in I}\frac{p_i}{f_i}|g_i|^2
                     -\operatorname{Var}(J_g)\right),\qquad
 \sum_{i\in I}\frac{f_i}{p_i}|C_i|^2\le D .
 \quad}                                                               \tag{2}
$$
右端第一式中的两个因子分别非负。

为证此，再加场 $hM$，用下标 $h$ 表示。对任意实数 $u$，在点 $i$ 取方向向量 $f_i e_X+hu g_i$。所有单点权都是纵向投影上的对数凹函数，纵向空间可在 $\{Y,Z\}^\perp$ 中选取。因而由[球面协方差支配 (6)](../ising-ii/lorentz.md#任意分量数的协方差支配) 逐项求和，
$$
 \operatorname{Var}_h(M+hu J_g)
 \le\sum_{ij} K_{ij}(h)
      \sqrt{f_i^2+h^2u^2|g_i|^2}\sqrt{f_j^2+h^2u^2|g_j|^2}.
$$
$X,Y$ 旋转给 $f^{\mathsf T}K(h)f=\langle M\rangle_h/h$。与纵向方差之差是 $h^2D+O(h^4)$。又
$\operatorname{Cov}_h(M,J_g)=h\operatorname{Cov}(M^2,J_g)+O(h^3)$。
取 $h^2$ 的系数得到
$$
 D-2u\sum_i g_i\cdot C_i+
 u^2\left(\sum_{i\in I}\frac{p_i}{f_i}|g_i|^2
                    -\operatorname{Var}(J_g)\right)\ge0.
$$
判别式给第一式，代入 $g_i=f_i C_i/p_i$ 并舍去方差给第二式。这里保留两条完全未受场的轴是引用球面定理所需的条件。

## 同时观测所有格点

令 $\delta=(\sum_i f_i^2)^{-1}$。使用独立于自旋的标准 $k$ 维布朗运动 $B_i$，对 $i\in I$ 记录
$$
 dL_i(t)=\sqrt{\lambda_i(t)}W_i\,dt+dB_i(t),\qquad
 \lambda_i(t)=\frac1{\delta+p_i(t)/f_i}.
$$
$\mathcal F_t$ 为记录生成的信息。上节各量加下标 $t$ 或标明时刻表示在给定 $\mathcal F_t$ 下计算。速度由记录前缀计算。具体地，令 $a_i(0)=b_i(0)=0$，按
$$
 da_i=\lambda_i\,dt,\qquad db_i=\sqrt{\lambda_i}\,dL_i
$$
更新参数，在上节的单点权中计算 $p_i(t)$。有限图上 $0<p_i\le\sum_j f_j$，参数的一阶导数由有界变量间的协方差给出，系数有界且 Lipschitz，故过程有唯一强解。给定自旋，漂移有界。相对于无漂移记录的似然为
$\exp(\sum_i[b_i(t)\cdot W_i-a_i(t)|W_i|^2/2])$。故上节的律确为后验。

对任意 $T>0$ 有
$$
 \boxed{\begin{aligned}
 \operatorname{Var}\mathbb E[V_2\mid\mathcal F_T]
      &=\mathbb E D_T-d\le (e^T-1)d,\\
 \mathbb E\operatorname{Var}(V_2\mid\mathcal F_T)
      &=\mathbb E d_2-\mathbb E D_T .
 \end{aligned}}                                                       \tag{3}
$$
事实上给定全部 $P^\perp$ 投影后，记录只再用独立噪声，故 $\mathbb E[V_2\mid\mathcal F_t]=U_t$。后验似然的商用 Itô 公式求导给
$$
 dU_t=\sum_{i\in I}\sqrt{\lambda_i(t)}\,C_i(t)\cdot
    (dL_i-\sqrt{\lambda_i(t)}\langle W_i\rangle_t\,dt).
$$
括号内是记录下的布朗增量，由条件漂移为零和单位二次变差可见。利用 (2)，
$$
 \frac{d}{dt}\mathbb E D_t
   =\frac{d}{dt}\mathbb E U_t^2
   =\mathbb E\sum_i\lambda_i(t)|C_i(t)|^2\le\mathbb E D_t.
$$
积分并用 (1) 得 (3)。等价地，若以 $M^2$ 作密度改变原始自旋律而保持记录机制，整个记录律相对于原记录律的卡方散度至多 $(e^T-1)d$，因为记录密度恰为 $U_T$。

同时，对每个确定性向量窗 $|g_i|\le f_i$，同一套记录给出估计量
$$
 \widehat J_g=\frac1T\sum_i\int_0^T\frac{g_i\cdot dL_i}{\sqrt{\lambda_i(t)}},
 \qquad
 \boxed{\quad\mathbb E|\widehat J_g-J_g|^2\le 2/T.\quad}              \tag{4}
$$
这是因为 $\sum_{i\in I} f_i^2/\lambda_i(t)=1+U_t$，再用 Itô 等距即可。误差界对每个确定窗一致，不对随机选择窗的误差上确界作断言。若 $0<d\to0$，取 $T=\tfrac12\log(1/d)$，(3) 的上界至多 $\sqrt d$，而 (4) 同时趋零。普通的高斯有限维分布收敛本身没有直接控制这一整套随图变化的记录。

## 无噪声的指数测试

在同一条件下，还有绝对常数 $C$ 使任意 $|g_i|\le f_i$、任意复数 $z$ 满足
$$
 \boxed{\quad
 |\mathbb E[(V_2-1)e^{zJ_g}]|\le C\sqrt d\,e^{28|z|^2}.
 \quad}                                                               \tag{5}
$$
特别地，$m\ge1$ 时 $|\operatorname{Cov}(V_2,J_g^m)|\le (C\sqrt m)^m\sqrt d$。向量 $g_i$ 的方向可以逐点变化。

先证原律中 $\mathbb E e^{uJ_g}\le \mathbb E e^{uM}\le e^{u^2/2}$，$u$ 为实数。第一步展开所有边与源，单位球面偶矩是全部配对的和乘同一个正常数，这由标准高斯的半径方向分解可见。沿配对收缩后每个闭圈给 $N$，每条源端之间的链给 $g_i\cdot g_j$，上界为 $f_i f_j$。有限图展开绝对收敛。第二步在原律加场 $uM$，由上述纵横比较知 $\langle M\rangle_u/u$ 对 $u>0$ 不增，起始值为 $1$，积分即可。于是对 $0\le v<1/2$，引入一个实标准高斯还给出 $\mathbb E e^{vM^2}\le(1-2v)^{-1/2}$。

对 $z\ne0$ 取 $T=48|z|^2$，记
$$
 A=\widehat J_g-J_g,\qquad
 Q=T^{-2}\int_0^T\sum_i |g_i|^2/\lambda_i(t)\,dt,\qquad
 H=\exp(z\widehat J_g-z^2Q/2).
$$
给定自旋，$A$ 是布朗积分，二次变差为 $Q$。每个有限图上被积系数有确定性上界，故指数鞅给 $\mathbb E[H\mid s]=e^{zJ_g}$，复数情形可由解析延拓得到。又 $H$ 只依赖记录，故左边所估的期望等于 $\mathbb E[(U_T-1)H]$。

令 $a=\operatorname{Re}z$。对 $|H|^2$ 先提取指数鞅 $\exp(4aA-8a^2Q)$ 的平方根，再两次用 Cauchy 不等式，得到
$$
 \mathbb E|H|^2
 \le(\mathbb E e^{8aJ_g})^{1/4}(\mathbb E e^{12|z|^2Q})^{1/4}
 \le C e^{8|z|^2}.
$$
最后一步用 $Q\le T^{-1}(1+T^{-1}\int_0^T U_t\,dt)$，对时间和条件期望各用一次 Jensen，第二个期望至多 $e^{1/4}\mathbb E e^{M^2/4}$。与 (3) 合用即得 (5)。对半径 $\sqrt{m/56}$ 使用 Cauchy 系数界得矩估计。

## 临界应用的范围

在三维最近邻模型可先取固定有限磁窗和任意有限自由盒，再按所选无限体积极限为每个增大的窗选取充分大的自由盒，使二、四阶矩的误差趋零。上述结论直接沿这样的有限盒对角列使用。归一化磁窗趋于标准高斯时，前述次高斯界保证 $d\to0$。所有证明均在任意温度成立，尚未用到 $\beta_\chi$。

要推出条件 XY 亏损消失，仍须控制 (3) 第二行的剩余方差。观测只涉及 $N-3$ 个正交分量，且 (4) 对磁窗的精度不等于逐点重构半径的精度。若某一列 $\mathbb E d_2$ 有正下界且 $d\to0$，则在上述对数时长后这部分剩余方差仍有同样的正下界。特别地，仅凭两平面互补或低阶磁窗测试无法从本文推出整个半径场的自平均。$N=3$ 时在施加 $X$ 场后，若再观测一个分量就只剩一条完全未受场的轴，(2) 的证明也不再适用。
