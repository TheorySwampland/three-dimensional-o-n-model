# 平面另一侧的活动计数读出截幅参数

**原格研究推导，待复核。** 在 [Ga8](source.md) 和[同一层的共同单位](../sixshell/unit.md)中，选取 [C111](../closure/calibrate.md#内侧只留一枚) 的局部项。实活动记 $Z_w=|z_w|$，其[三次非磁系数](../sixshell/cubic.md#结论)为 $f$。在 [C110](../closure/floor.md#结论) 的反例子列上取
$$
  a=|f|=d^{\gamma+o(1)},\quad
    U=1/a,\qquad f/a\to v_*=\sum_\chi c_\chi v_\chi,\quad
           c_\chi\ge0,\qquad \sum_\chi c_\chi^2=1 .
$$
用 $P$ 记实际联合律，$R\asymp d^{-\alpha}$ 个本层格胞作一。原格真角平面 $\Pi$ 是时间零面，位置可按格胞中心平移。$q$ 记两孔图的物理角测度。荷标签取负半空间的正制备到达平面时的荷，必要时换成共轭，不改 $c_\chi$。以下只用 $c_\chi>0$ 的荷，称为本阶出现的荷。令 $\kappa=|B_1|=4\pi/3$，
$$
         T_\chi=\frac1{8a c_\chi},\qquad
         t_\chi=\frac8\kappa T_\chi=\frac U{\kappa c_\chi}.
$$

## 同一单位的角乘子

[近满盒 (1)](../sixshell/fullwall.md#结论)在一切固定倍率给出同一 $T_\chi$，故[平面单侧截幅](../pulse/lower.md#结论)和[单盒检验](../fixed/test.md#只用一份正向量)可直接在本单位使用。确实负半空间紧盒的细分只用每个固定位置、固定半宽上同一高度的近满盒集中、位移估计与正底点核。原来在最外层送物理单位到无穷的目的就是取得这些输入。这里可同时取有理几何，并按紧支积分的连续性换取任一预定紧盒。

具体地，$A$ 为开负半空间内的一只紧长方盒，写
$$
 W_{\chi,A}=\kappa^{-1}\int_A\psi_{\chi,x}\,d^3x,\qquad
       d_{\chi,A}=W_{\chi,A}/W_\chi,
$$
其中 $\psi_{\chi,x}$ 为正底点的平面热向量，$W_\chi$ 为同一式取整个开负半空间的非负积分。可选 $0\le w_{\chi,A}\le t_\chi$ 为 $W_{\chi,A}$ 的二阶强代表。记 $M_{\chi,A}=w_{\chi,A}/t_\chi$。对每根 $h_\chi\in\mathcal K_\chi$ 的强代表 $h'_\chi$，
$$
   \lim P[|h'_\chi|^2 M_{\chi,A}]
         =\int |h_\chi|^2 b_\chi\, d_{\chi,A}\,dq,\qquad 0\le b_\chi\le1 .
                                                                    \tag{1}
$$
下文 $b_\chi$ 始终是[截幅参数的条件均值](../fixed/test.md#条件独立的多份试验)，不是字母重块的倍率。

## 计数的真实预测

取 $J_A=\sum_{w/R\in A} Z_w$。有
$$
 \boxed{\qquad
       E_P[J_A\mid\Pi]
             =Y_A+\sum_{c_\chi>0} M_{\chi,A}+E_A,\qquad
       \|Y_A\|_\infty=o(1),\quad \|E_A\|_{L^2(P)}=o(a).
          \qquad}                                                  \tag{2}
$$
此处和下文的原格极限可用共同超滤。$A$ 总先固定，常数允许依赖其大小和到平面的距离。

给每个位置以半宽 $\lambda R$ 的小壁，$\lambda>0$ 按净距固定充分小。内部读数 $X$ 在平面上的预测满足
$$
             \|E_P[X\mid\Pi]\|_2^2
                   =P[X\,\theta X]\le C m_{\lambda R}(X)^2
$$
由两侧真实条件独立和[同时切盒](../transmission/finite.md#一份真场上的多盒)，$\theta$ 也反射私有数并共轭。按 [Z86 (1)–(2)](../sixshell/cubic.md#结论) 的逐项分解，磁项的总上确界为 $O_A(R^3 d^{1/10})=o(1)$。其余误差的预测二阶至多 $O_A(d^{\gamma+\kappa'})=o(a)$，$\kappa'>0$ 是该处的幂余量。非磁部分先换到 $f=a v_*+o(a)$，再将
$$
     R^{-3}\sum_{w/R\in A} E_P[W_3^w(v_*)\mid\Pi]
$$
读作 $\kappa\sum_\chi c_\chi W_{\chi,A}$ 的强代表。
确实[同点态的真实预测](../extended/alphabet.md#一枚点的读法)和[内点位移](../pulse/cube.md#任意严格内点的混合式)在紧集上一致，可先取有限和再送网距。直接用 $1/t_\chi=\kappa a c_\chi$ 即得 (2)。

式 (2) 对 $J_A\wedge1$ 也成立。舍去逐值小于 $d^{1/10}$ 的各项对两种读数只损失 $o(1)$ 的上确界。按 [C111 的两位置估计](../closure/calibrate.md#内侧只留一枚)，剩余正部可按相距至少 $d^{-\xi/2}$ 的地方见证对之和控制。每对的平面预测二阶范数至多 $C_A d^{3\rho/4}$。确实与镜侧成对以后，四个对数幂小盒各自取二阶起步，四座切口可在给定间距内同时选取。若同侧两位置相对镜距任意近，可先将这一对放入同一只距镜面有余量的小盒，在该盒内作两次切口。若两位置互距有固定正隙，则直接各用自己的小盒。故总计 $C_A R^6 d^{3\rho/4}=o(a)$。

## 任意本阶向量

若 $h=\sum_{c_\chi>0}h_\chi$，$h_\chi\in\mathcal K_\chi$，$h'$ 是其任意强代表，则
$$
  \boxed{\quad
          \lim P[|h'|^2(J_A\wedge1)]
                   = \sum_{\chi}\int |h_\chi|^2 b_\chi d_{\chi,A}\,dq
                   \ \le \sum_{\chi}\int |h_\chi|^2 b_\chi\,dq .
             \quad}                                                \tag{3}
$$
先只读 $|h'|\le K U$ 的部分。其平方的二阶至多 $K U\|h'\|_2$，故 (2) 两类误差均消失。撤去截幅只付[真面强代表同档 (3)](../sixshell/planeunit.md)的上尾，原来左侧及 (2) 的各 $M$ 都以一上盖。两根不同荷的强代表乘积在一阶趋零，因为物理角支撑互离，且[正部和模相容](../cofinal/polar.md#实正锥与乘法)。同样对 $\psi\ne\chi$，
$$
       P[|h'_\psi|^2 M_{\chi,A};\ |h'_\psi|\le K U]
           \le (K U/t_\chi)\,P[|h'_\psi| w_{\chi,A}]\longrightarrow0 .
$$
对剩下的同荷项用 (1)，即得 (3)。若 $h$ 或强代表是实非负的，所有截幅都可直接在非负部作。
