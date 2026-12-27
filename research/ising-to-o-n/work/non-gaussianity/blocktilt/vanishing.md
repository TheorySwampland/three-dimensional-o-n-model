# 两层二荷比趋零时的真实三荷

**研究推导，待复核。** 取[真实三荷跨尺度下界](transport.md#结论)的三维最近邻零场单位球面，固定有限 $N\ge3$，在偶周期磁化率端点先取原温度的周期热力学极限，设 W。保留内核向外正则性、$r\ll s$ 两端宽二荷纪录及光滑外窗 $H$。用 $W=g_r H,\ e(W)=1$，$\lambda_j$ 本页指格点量 $\pi[z_H^j\bar z_{u_r}^{\,j}]/j!$，$u_r$ 为内概率窗。

## 结论

若
$$
                  \theta=d_s/d_r\to0,\qquad
                       \lambda_3/\theta^2\to\beta>0 ,
$$
则
$$
       \boxed{\qquad
          \liminf\frac{\pi[z_H^3\bar z_0^3]}
                            {6\lambda_3 m_3(r)}\ge c_*>0 .
                 \qquad}                                          \tag{1}
$$
仍不要求内端 $m_3(r)/d_r^2$ 有正底。这里对 $\lambda_3=o(\theta^2)$ 的情形尚未给出相对误差，也仍只对光滑的外窗应用。证明在单根一侧使用实际响应，在另一侧使用二荷比的幂。

## 在共同背景上抽取普通负腿

完全沿用[两根标签](transport.md#两根标签及已知表)的 $X=-\mathrm i S(W), Y=-\mathrm i\bar S_0,\ A(f)=\pi[\bar S_0^3 S(f)^3]/6$ 及[报告与对偶测试](transport.md#报告及两列对偶测试)。令
$$
      \delta_j=\theta^{(j-1)_+},\quad
      A_j(P)=A(W^j,P^{3-j}),\quad
              M(P)=\sum_{j=0}^3 A_j(P)/\delta_j .
$$
取熵极小时把 $\log A(W+P)$ 改成 $\sum_{j=0}^2\log A_j(P)$，负对数惩罚系数取 $12$。各项严格正，由固定格点的路径正性。因为三个齐次次数之和是六，仍有原来的壳归一化及高度上界，且在每个 $A_j$ 上对 $P$ 的一枚位置边缘都有
$$
                 nP_i\,\partial_{P_i}\log A_j(P)\le C_m .
$$
$u_i,\omega_i,F,J,D$ 及两根测试向量保持原公式。

令 $d=d_r/\sqrt2$。所需已知表改为 $X^jY^2/(d\delta_j)$，$0\le j\le3$，其各阶强逼近仍为[相反均值 (1)](invert.md#设定)，系数依次是 $1,1,1,\beta$。这是[同时退化的两层传递](../duplicate/boundary.md#回到微观根)及其所引[两枚对两枚的强逼近](../duplicate/doubleweak.md#两枚对两枚)。由典型位置移到原点仍用光滑外窗平移，差窗拆出 $o(1)$ 后，低阶方向值改用[两个小量的提取 (4)](../duplicate/doubleweak.md#两个小量可以同时提取)及后面的同号对数凹。所需其它表包括 $X^j/\delta_j,\ X^jY/\delta_j$，也可在同一次典型位置选取中使用。

未知表取 $X^jY^3/(\delta_j M(P))$。只须验证有限阶的非负方向值。$j=0$ 按[单边缘估计](adaptive.md#两种窗列)。设 $j\ge1$。磁列仍在两轴都乘 $nP_i$，新增正负普通窗分别写 $f,g$，即 $f_i=\sqrt n P_i t_i$ 等，$t$ 的二阶范数至多一。用
$$
                Z=S(W),\qquad B_0=\bar S_0,\qquad
                          \pi[Z B_0]=1 .
$$
对中性表 $Z^j B_0^3 S(f)^l \bar S(g)^k$，与 $Z B_0$ 作[共同交换 (1)](../../xy-cft/endpoint/groups.md#共同交换)，把这两枚也在原表中冻结为公共背景。指定移出全部 $k$ 枚普通负腿。因此每一项为两份中性矩之积：

* 留下的三枚正腿接真根，其中 $a\ge1$ 枚是 $W$，其余为 $f$。由 $A_a(P)$ 的边缘乘积上界及熵方程，至多 $C_m A_a(P)\le C_m\delta_a M(P)$。这里边缘积只需把 $W^a B_0^3$ 当作固定背景，用同一份标签在两张表上交换。
* 移出表自己有一枚 $W$ 和一枚真根作背景，故共有 $j-a+1$ 枚 $W$。先与真空交换抽去其中的普通正腿，只付 $K(f,g)$ 或 $e(f)$，均有界。剩下这些 $W$ 与同数的普通负腿或一枚真根相接，至多 $C_m\theta^{j-a}$。确实在反号窗 $\delta_0+g$ 下有一次行有界且有正底，二次不超过 $C_m\theta$，由[两个小量 (4)](../duplicate/doubleweak.md#两个小量可以同时提取)所用两团上界及对数凹即可。

因为 $\delta_a\theta^{j-a}=\delta_j$，没有损失二荷比。相同论证可逐一处理额外标签各不相同的情形。

## 两次实特化

以 $M=M(P)$，记
$$
         R_j(w)=\frac{\pi[X^jY^3 E_0(w)]}{\delta_j M}.
$$
用[消去相反均值](invert.md#确定的算子)的测试及确定算子，另允许加 $zw_z$，$w_z^\top U=\mathrm i S(P-mF)$。仍以 $\widetilde R_j$ 表确定算子作用后的极限。已知表记作
$$
        Q_j=\ell_j\mathcal W_D[(x+Z_X)^j(y+Z_Y)^2],
          \qquad (\ell_0,\ell_1,\ell_2,\ell_3)=(1,1,1,\beta).
$$
对下列两组多项式对都成立 $\operatorname{Im}(R\bar Q)\ge0$，参数 $s_0$ 在上半平面：
$$
 \begin{aligned}
   (R,Q)&= s_0(\widetilde R_0,Q_0)+(\widetilde R_1,Q_1),\\
   (R,Q)&=3s_0^2(\widetilde R_1,Q_1)
                     +3s_0(\widetilde R_2,Q_2)+(\widetilde R_3,Q_3).
 \end{aligned}                                                     \tag{2}
$$
第一组用 $s_0+X$，第二组用 $(\theta s_0+X)^3/\theta^2$，相同实平移与正缩放保留符号。第二组的常规展开中零次 $X$ 项另乘 $\theta$，故趋零。未知表的低阶界和已知表的强逼近均已按各项自己的单位取得，故有限步回拉的证明不变。

逐份固定 $m$，有
$$
                            M(P)\lesssim_m M(F).                   \tag{3}
$$
反设 $M(F)/M(P)\to0$。由 $A_0(P)$ 自己的熵方程，仍可用[小剂量比较](transport.md#先得到逐份配置中的相对界)得到 $A_0(P)=o(M(P))$。故 $\widetilde R_0=0$。由 (2) 第一组得 $(y^2-D)\widetilde R_1\le0$。同该文，$\widetilde R_1$ 是 $y^2-D$ 的常数倍，$z=0$ 下 $A_1(F)$ 的消失使它为零。

由第二组的最高 $s_0$ 次数比较，
$$
            \big[x(y^2-D)-2(1-D)y\big]\widetilde R_2\le0 .
$$
在 $y^2\ne D$ 时，作为 $x$ 的多项式，$\widetilde R_2$ 的次数至多二，二次项由两端的符号必为零。作用确定算子前，$R_2$ 的 $x^2$ 项因而也为零，因对 $y$ 的负热算子在多项式上可逆。这样 $x$ 的一次系数为 $y,z$ 的二次以下多项式，乘 $y^2-D$ 后非正，只能是 $y^2-D$ 的非正常数倍。该倍数仍为零，因为在 $z=0$ 时，$R_2$ 的 $x y^2$ 系数为 $O_m(M(F)/M(P))$。这最后的界用前节的共同背景交换，普通正窗用 $F$，负窗用 $J$，此时留下的表直接由 $A_a(F)$ 控制，毋须熵估计。于是 $\widetilde R_2$ 与 $x$ 无关，刚才的不等式又使它为零。(2) 第二组的商即为 $O(|s_0|^{-2})$，故 $\widetilde R_3=0$。反演各项与 $M(P)$ 的定义矛盾，证明 (3)。

## 极限分母少一次

改取 $M=M(F)$，$z=0$。按[前文 (6)–(7)](transport.md#一条余下的正留数)记 $c_{jl},b_{jl},C=c_{00}$，仅须将 $c_{jj}$ 改成
$$
                   c_{jj}=\frac{(-1)^j6 A_j(F)}{(3-j)!\delta_j M}.
$$
各系数极限对 $m$ 一致有界。确实用同样的共同背景交换，普通配对只读 $K(J,F)$ 或 $e(F)$。移出表的 $W$ 幂与 $J$ 及至多一枚真根的读数除以所需 $\theta$ 幂后，先固定 $m$ 用本页第一节的 $X^k/\delta_k$ 与 $X^kY/\delta_k$ 强逼近，$J$ 虽可变但在每份固定配置中有界二阶密度，最后参考量只用 $K(J,W)=1$。故常数对 $m$ 一致。

送 $m\to\infty$，$D\to1$，记 $P_2(y)=y^2-1$。在 $y=\pm1$ 处，(2) 第一组给
$\widetilde R_1=C x H_3(y)$，并给出
$\widetilde R_1=C x H_3(y)-q_1 P_2(y)$ 于所有 $y$，其中 $q_1\ge0$。这里 $H_j$ 为标准概率 Hermite 多项式。于是 (2) 第二组的分母为
$$
                Q=P_2(y)\Phi,\qquad
       \Phi=3x s_0^2+3 H_2(x)s_0+\beta H_3(x).
$$
对一般 $x\ne0$，跨过 $y=\pm1$ 后该组 $R/\Phi$ 为实常数，最高项已由第一组定出，故在这两个 $y$ 上 $R=C H_3(y)\Phi$。比较 Hermite 系数，同前文即有 $b_{j0}=C\ell_j,\ b_{j1}=-q_j,\ b_{jl}=0$ 于 $l\ge2$。取 $s_0=x t$ 后送 $x\to+\infty$，给出
$$
                    \operatorname{Im}
                \frac{3q_1t^2+3q_2t+q_3}{3t^2+3t+\beta}\le0
                                  \quad(\operatorname{Im}t>0).
$$
由[倒根无重复抽样](../duplicate/interpolate.md#同一对窗的无碰撞概率)有 $\beta\le3/4$，故分母两根均实且严格负。此商是非负常数 $q_1$ 加非负留数的部分分式。特别 $q_j\ge0$，且 $q_3=0$ 迫使三者均为零。反演如前文 (9) 得
$$
                      \lim A_3(F)/(\theta^2 M)
                                     =\beta C+q_3/3>0 ,
$$
严格性因 $C=q_3=0$ 会使归一化的所有项趋零。因 $A_3(F)=A(W)$ 且 $C=\lim A(F)/M$，有
$\liminf_m\liminf_r A(W)/(\theta^2 A(F))\ge\beta$。还原[内壳最低响应](transport.md#还原内壳最低响应)即得 (1)。
