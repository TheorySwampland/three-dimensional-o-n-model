# 投影长度接近零时的二次输运

**研究推导，待复核。** 取有限铁磁单位球面图，$N=d+1$，$d\ge3$，边强 $J_{ij}\ge0$，$\sup_i\sum_j J_{ij}\le D_0$。写 $s_i=(z_i,T_i)$、$z_i\in\mathbb R^d$、$r_i=|z_i|$、$t_i=|T_i|$。实场为 $hT$，$0<h\le1$。记 $\rho$ 为所有 $z_i$ 的联合律。令
$$
   d_*(z,z')^2=|z-z'|^2+\min\{1,|\log |z|-\log |z'||^2\}
$$
用于非零投影。可以约定恰有一个投影为零时第二项为一、两者都为零时为零。

有只依赖 $N,D_0$ 的常数 $C$，使每个概率 $\lambda$ 都满足
$$
 \boxed{\quad
   \inf_{\lambda,\rho\ {\rm 的耦合}}\;
      \mathbb E\sum_i d_*(z_i,z'_i)^2
                   \le \frac C h D(\lambda\Vert\rho).
 \quad}                                                              \tag{1}
$$
只需对有限相对熵证明，故零投影约定无影响。它比[单符号投影的欧氏输运](../../../ising-to-o-n/work/uniform-phase-diagram/center/transport.md)多控制了小半径的相对变化。关键是单点 Hardy 不等式可以用投影平方恒等式中的对角二阶导数支付，而无需将小半径当作例外事件。

## 隐轴的两枚标号

给定 $z$ 后，$T_i=t_i\sigma_i$，$\sigma$ 为铁磁 Ising 符号。采用[正场标记路](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md)的条件记号
$$
 m_i=\langle T_i\rangle,\qquad
 M_{ij}=\langle T_i T_j\rangle-K^\circ_{ij},\qquad
 D=mm^{\mathsf T}-M .
$$
有 $0\le M_{ij}\le m_i m_j,\ D\succeq0$。本节用到
$$
 m_i\asymp t_i^2 b_i,\qquad M_{ii}\ge c h t_i^2 m_i,\qquad
 b_i=h+\sum_{j}J_{ij}\langle T_j\rangle_{-i}.                         \tag{2}
$$
下标 $-i$ 表删去 $i$ 的符号图，故 $b_i$ 不读 $z_i$。常数一致于所有投影。

令 $H=h+\sum_j J_{ij} T_j$，给定其它符号后积去 $i$，得到
$$
        m_i=t_i\frac{\langle\sinh(t_iH)\rangle_{-i}}
                          {\langle\cosh(t_iH)\rangle_{-i}} .
$$
分母在 $[1,\cosh(1+D_0)]$ 内。分子的双曲正弦级数每项均值非负，因场、边展开后各点只保留偶次项。保留一次项得下界。上界可直接用 Ising 单调耦合。把删点图中全正场与全负场的符号按逐点序耦合，给出 $H^+\ge H^-$，其中常数项也取 $h,-h$。$H^-$ 与 $-H^+$ 同律。由 $\sinh(t_i u)$ 在该区间的 Lipschitz 常数至多 $C t_i$，
$$
      2\langle\sinh(t_iH)\rangle_{-i}
        \le C t_i\,\mathbb E(H^+-H^-)=2 C t_i b_i .
$$

$M_{ii}$ 为两枚测试腿分别到场的配对权。保留第一枚测试腿直接接到 $i$ 的一枚场腿，第二枚在其余半边中只需一枚接到 $i$ 的腿，可以是另一枚场腿或一枚普通边半边。在 $i$ 恰有四枚标号，规定配对的因子是 $1/3$。若两枚都是场腿，第一枚可接其中任一枚，消去 $2!$。其余图只须按一枚到达邻点的测试腿求和，该腿在剩下的配对中必接场。此部分总权除以配分恰为
$$
     \frac{h t_i^4 b_i}{3\langle\cosh(t_i H)\rangle_{-i}},
$$
由 $m_i$ 的上界得 (2)。

## 单点 Hardy 估计

设正密度律 $\rho_B\propto e^B\rho$，$B$ 光滑，改变任意一个 $z_i$ 时振幅至多一。常数不依赖于全图上 $B$ 的振幅。对每个光滑向量表 $w$ 有
$$
 h\,\mathbb E_B \sum_i \frac{m_i |w_i|^2}{r_i^2}
    \le C\,\mathbb E_B\sum_i
       \left(h m_i |w_i|^2+M_{ii}\|\partial_i w_i\|_{\rm HS}^2\right).
                                                                         \tag{3}
$$
事实上 $r_i\ge1/4$ 不用导数。固定 $z_{-i}$，在 $r_i\le1/2$ 内条件密度相对于 Lebesgue 测度上下有界，因为单点投影先验密度正比于 $(1-r_i^2)^{-1/2}$，单点作用振幅一致有界。由 (2) 有 $m_i\asymp b_i$、$M_{ii}\ge c h b_i$。把 $w_i$ 乘支在半径 $1/2$ 内、在半径 $1/4$ 内等于一的光滑截断后，逐分量用
$$
      \int_{\mathbb R^d}\frac{|u(x)|^2}{|x|^2}\,dx
             \le\frac4{(d-2)^2}\int_{\mathbb R^d}|\nabla u|^2\,dx .
$$
这由对 $x/|x|^2$ 作分部再用 Cauchy 得到。截断导数由无导数项支付。

## 非线性记录的方差

取逐点光滑记录 $y_i=\sqrt h\,\Phi(z_i)$，每点值在某个有限维欧氏空间，设
$$
        |\Phi(z)|\le C_0,\quad
        \|\Phi'(z)\|_{\rm op}\le C_0/r,\quad
        \|\Phi''(z)\|_{\rm op}\le C_0/r^2,\qquad r=|z|>0 .             \tag{4}
$$
最后一个范数用双线性映射。设 $U$ 是全部记录的实光滑函数，$\|U''\|_{\rm op}\le2$，在各点模至多 $C_0\sqrt h$ 的乘积上，$\max_i|\partial_{y_i}U|\le C_1\sqrt h$。足够小的 $0\le a\le a_0(C_0,C_1,N,D_0)$ 下取 $B=a U(y)$，则 $B$ 的单点振幅至多 $2a C_0 C_1 h\le1$。对任意光滑 $G$，
$$
       \operatorname{Var}_{\rho_B}G(y)\le C\,\mathbb E_B|\nabla_yG|^2 . \tag{5}
$$

为证此式，使用[正场平方恒等式](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md#有实际场的单符号投影)及[非局部势](../../../ising-to-o-n/work/uniform-phase-diagram/center/transport.md#一非局部势)。$w_i=\partial_i\psi$ 时，$\mathcal L_B\psi=-\rho_B^{-1}\sum_i\operatorname{div}_i(\rho_B m_i w_i)$。原恒等式的非负项至少包括 (3) 右端期望内的两项。扰动额外带来
$$
            -\sum_{ij} M_{ij}\,w_i^{\mathsf T}B''_{ij}w_j .
$$
涉及 $U''$ 的部分用 $M=mm^{\mathsf T}-D$ 两个 Gram 矩阵分别估计。每个矩阵对角元至多 $m_i^2$，对向量 $\sqrt h\,\Phi'(z_i)w_i$ 张上对应 Gram 向量后使用 $U''$ 的算子范数。涉及 $\Phi''$ 的部分只出现在对角项，直接用 $|\partial_{y_i}U|$。故总绝对值至多
$$
             Ca h\sum_i m_i^2 |w_i|^2/r_i^2 .
$$
用 $m_i\le1$ 及 (3) 吸收，得 $h\,\mathbb E_B\sum_i m_i|w_i|^2/r_i^2\le C\|\mathcal L_B\psi\|_2^2$。分部配对
$$
   \mathbb E_B[G(y)\mathcal L_B\psi]
      =\mathbb E_B\sum_i m_i\sqrt h\,(\Phi'(z_i)w_i)\cdot\partial_{y_i}G
$$
用 Cauchy、(4) 和上述估计即可。原像稠密性允许光滑严格正的密度扰动，在这里保持。所有常数与记录维数无关。

## 从方差到输运

在记录空间将 $\rho$、$\lambda$ 的像记成 $\gamma,\nu$，二阶 Wasserstein 距离记成 $W$。沿用[最优耦合构造](../../../ising-to-o-n/work/uniform-phase-diagram/center/transport.md#三从最优耦合中取测试)，有一阶连续、梯度 $2$-Lipschitz 的 $U$，使
$$
        \nu U-\gamma U\ge W^2/2,\qquad \gamma|\nabla U|^2\le4W^2 .
$$
还可要求上节的分点梯度截断。确实令最优耦合支在凸函数 $\varphi$ 的次微分上。可将 $\varphi$ 取为所有耦合支撑点 $(u,v)$ 给出的支撑仿射函数 $\varphi(u)+v\cdot(\,\cdot-u)$ 的上确界。这样每个次梯度均在第二边缘支撑的闭凸包内。取
$$
 U(y)=|y|^2-(\varphi+|\cdot|^2/2)^*(2y),
     \qquad X(y)=\arg\max_x\{2y\cdot x-\varphi(x)-|x|^2/2\}.
$$
则 $2y-X(y)\in\partial\varphi(X(y))$，而 $\nabla U(y)=2(y-X(y))$。故在上节乘积内 $|\partial_{y_i} U|\le4 C_0\sqrt h$。先按半径小于 $\sqrt h$ 的光滑核卷积，再令半径趋零，常数可用 $C_1=4 C_0+2$。

对 $G=U$ 及 $G=|\nabla U|^2$ 应用 (5)。因 $|\nabla G|\le4|\nabla U|$ 对第二个函数成立，$A(a)=\mathbb E_{aU}|\nabla U|^2$ 满足 $|A'|\le C A$。故在 $[0,a_0]$ 上积分两次，有 $\log\gamma\exp(a(U-\gamma U))\le C a^2 W^2$。熵不等式给 $W^2/2\le a^{-1}D(\nu\Vert\gamma)+CaW^2$。取固定小 $a>0$ 并用数据处理，得到 $W^2\le C D(\lambda\Vert\rho)$。

## 记录相对长度

令 $\varphi_0$ 是实线上模平方积分为一的光滑紧支非零函数。在 $L^2(\mathbb R)$ 取
$$
       \Phi_\epsilon(z)=
       \left(z,\ \varphi_0\!\left(\cdot-\tfrac12\log(|z|^2+\epsilon^2)\right)\right).
$$
它满足 (4)，与 $\epsilon>0$ 无关。先把第二个分量正交投影到递增稠密的有限维空间。固定 $\epsilon$ 时，记录像紧，投影误差一致趋零。最优耦合提升回输入空间，取弱极限，得到全记录的相同代价界。再令 $\epsilon\to0$。在 $r_i,r_i'$ 离零的区域代价一致收敛，小半径区域质量由固定两边缘控制，故又可取耦合弱极限。

最后，$\|\varphi_0(\cdot-a)-\varphi_0\|_2^2\asymp\min(1,a^2)$。小 $a$ 用导数，大 $a$ 用支撑不交，其余用非零紧支函数没有非零周期。由记录输运界除以 $h$ 即得 (1)。
