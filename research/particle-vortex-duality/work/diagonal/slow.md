# 任意缓慢趋大的物理质量

**研究推导，待复核。** 取[格距变化中的大质量](rising.md#结论)的 GG 处方。先取每个细层 $N$ 的周期热力学聚点，$\epsilon=d5^{-N},\ g_N=e\sqrt\epsilon$。$t_N$ 为额外的物理质量平方，$\mu_N=\epsilon\sqrt{t_N}$。提出的两种附加读数是[单侧律的零动量系数及全频下界](../current/zone.md#结论) $U_{N,t_N\pm},W_{N,t_N\pm}$ 和[所有偶周期的下界](../current/floor.md#结论) $w_N(t_N)$。

## 结论

只须
$$
                         t_N\to+\infty,\qquad \mu_N\to0 .
$$
则对任一逐层选取的周期聚点，动能单位的磁通协方差 $\Sigma_N$ 在第一基本胞满足
$$
  \boxed{\quad
  \operatorname*{ess\,sup}_{p\ne0}
        \left\|\frac{\sqrt{t_N}}{e^2}(P(p)-\Sigma_N(p))
                 -\frac{\Pi_1(|p|^2/\mu_N^2)}{|p|^2/\mu_N^2}P(p)
        \right\| \longrightarrow0 .
  \quad}                                                            \tag{1}
$$
$\Pi_1(x)=(2\pi)^{-1}\int_0^1(\sqrt{1+s(1-s)x}-1)\,ds$。在任一单侧律可用普通上确界，并有
$$
          1-U_{N,t_N\pm}\ \sim\ 1-W_{N,t_N\pm}\
                 \sim\ 1-w_N(t_N)\ \sim\ \frac{e^2}{24\pi\sqrt{t_N}} .
                                                                     \tag{2}
$$
特别是任给很慢增长的 $t_N$，在 $N$ 层先取无限长波后读出的**首项**与[先去格距](../convex/residue.md#结论)相同。尚不能把 $t_N$ 固定为一个大的有限数。

由[闭桥比较](rising.md#结论)，只须处理 $t_N\epsilon/e^2\to0$，一般序列取子列即归入两种情形之一。下文对 $t_N$ 的两份单侧律验证[相对紧性判据 (1)–(2)](symbol.md#结论)。采用键、面对偶键的中点 Fourier 约定。

## 在较粗层读取细格乘子

固定 $c>0$，令 $t_h=c^2 t_N$。给定充分大的 $B_*$，取最大 $h$ 使
$$
          B=\frac{c^2 t_N a}{2e^2}\ge B_*,\qquad
          a=d5^{-h},\quad g=e\sqrt a,\qquad
          m=\sqrt{2B}g=a\sqrt{t_h},\quad s=a/\epsilon .
$$
则 $B\in[B_*,5B_*]$，$h\to\infty$，且最终 $N>h$。固定此紧段选择同一辅助锐窗。写 $\mu'=m/s=c\mu_N$，$g^2=s g_N^2$。以下粗格测试用 $t_h$ 选尺度，先把它用于质量 $t_N$ 的单侧律。设沿一列已有
$$
                  \frac{\Gamma_N(\mu_N q)}{\mu_N}\to M(q)
                   \qquad(q\ne0)
$$
在每个离零紧集一致。如此抽取由[缩放乘子的紧性](symbol.md#缩放乘子的紧性)中 $s=1$ 的增长指数情形保证，$\Gamma_N$ 是物质流协方差。取[宽平面波](bell.md#结论)的 $v_q=D_1 w_q$ 与全部约定。有
$$
       \frac{(B_s^*v_q,(P-\Sigma_N)B_s^*v_q)}{g^2m N_\psi}
                     \longrightarrow c^{-1} b^* M(cq)b              \tag{3}
$$
也在上述紧集一致。

说明细格频率和普通范数误差。按[折回公式 (3)](projection.md#有限环面)，在粗频率 $\theta$ 处，$B_s^*v_q$ 读作所有 $p=(\theta+2\pi k)/s$ 的 $R_s(p)^*\widehat v_q(\theta)$，求和后对 $\theta$ 用归一 Lebesgue 测度积分。中点相位使 $R_s$ 多两侧对角酉因子。各分量由五个一维平均组成，主频有
$$
      R_s(\theta/s)=I+O(|\theta|),\qquad
      R_s(\theta/s)R_s(\theta/s)^*\succeq(1-C|\theta|^2)I .
$$
位置偏移至多一个粗格，模平方的误差由余弦差得出。全部折回项的 $R_s R_s^*$ 之和至多一，故旁频的普通平方范数至多 $C\|\nabla v_q\|^2\le C m^4 V$，$V=n_0^3,\ n_0=d/a$。

令 $T_q(\theta)$ 为以起点变换的 $\psi((x-z)/n_0)e^{imq\cdot(x-z)}$ 的 Fourier 表。其平方质量为 $N_\psi\asymp V$，二阶中心矩为 $O(n_0^{-2}V)$，由包络一阶差得到，距离按基本胞取。主频表可换成
$$
                       i m(q\times b)\,T_q(\theta).
$$
普通平方误差至多 $C(m^4+n_0^{-2})V=O_B(m^4 V)$。确实粗差分的主项为 $i m q$，余项是 $O(m^2)$ 和包络的一次差，起点、中点及 $R_s$ 的变换只另损失 $O(|\theta|)$ 乘原粗读数。若 $q$ 在固定离零紧集内，再把表限到 $|\theta-mq|<\delta m$，$\delta>0$ 小于该紧集至零距离的一半，付 $O_\delta(n_0^{-2}V)$。以上所有平方误差均为 $o_B(g^2m V)$。在保留的主频区
$$
       \|P(p)-\Sigma_N(p)\|\le C g_N^2/\mu'=C g^2/m ,
$$
由[物质流线性界](symbol.md#从轴到所有格点动量)。所以主项的亏损二次型为 $O(g^2m V)$，上述替换通过正型 $0\preceq P-\Sigma_N\preceq I$ 的 Cauchy–Schwarz 仍为 $o_B(g^2m V)$。

此后 $\theta/m$ 的概率窗 $|T_q|^2/N_\psi$ 集中于 $q$，因 $m n_0\to\infty$。在 $\theta=mu$ 的保留区，$p=\mu'u$，$R(p)=*d$ 的矩阵为 $i\mu'(u\times\cdot)+O((\mu')^3)$。据[精确二次式 (5)](symbol.md#从轴到所有格点动量)，
$$
     \frac m{g^2}
       (i u\times b)^*(P(p)-\Sigma_N(p))(i u\times b)
         =\frac{b^*\Gamma_N(\mu'u)b}{\mu'}+o(1)
            \longrightarrow c^{-1} b^*M(cu)b .
$$
收敛在保留区一致，$u$ 改回 $q$ 的积分误差趋零，得 (3)。这一换算允许 $s$ 远大于任意固定的 $h$ 的函数。

## 有限频带

给任一非负 $A\in C_c^\infty(\mathbb R^3\setminus\{0\})$。若 $c<1$，质量 $t_N$ 的任一单侧律在每个真实粗面读数上的方差都不小于在 $t_h$ 由共同容许环面取的聚点方差。这里粗读数只是细面的一份确定线性组合。按[固定层的两端](../current/layer.md#两端与遍历性)可先在两质量间取一个唯一点，故不必为两端选同一环面。用 (3) 和[波包平均 (1)](bell.md#结论)，得到
$$
    \int A(q)c^{-1} b^*M(cq)b\,dq
          \le\int A(q)|\Pi_T(q)b|^2\Pi_1(|q|^2)\,dq
                                      +C_{A,\psi}/B_* .
$$
若 $c>1$，则左边至少为右边积分减 $C_{A,\psi}/B_*$。先令 $B_*\to\infty$，再令 $c$ 从两侧趋一。$M$ 连续、实对称，任意 $A,b$ 给
$$
                           M(q)=\Pi_T(q)\Pi_1(|q|^2) .
$$
由此得判据 (1)，不需要 $t_h$ 的所选周期聚点本身有面对角反射。

## 格点零动量端

固定 $c<1$ 和 $0<\eta<c_0$，仍用同一 $B,h$。证明
$$
  \frac m{g^2}(1-U_{N,t_N-})
    \le \frac{\Pi_1(\eta^2)}{\eta^2}
          +C_\zeta\eta^2+\frac{C_\zeta}{B\eta^2}+o_{B_*}(1) .       \tag{4}
$$
这里的顺序与[连续留数的估计 (5)](../convex/residue.md#传给同一质量的长波下界)有一点差异。固定 $h,N$ 先送各层体积、再送探测长度 $L$，随后才让 $h,N$ 联合趋于无穷。给出有限层步骤。

取[小正频率 (1)–(2)](../convex/twist.md#线性相位和结论)的 $p=\eta m,\ r=a/L,\ V_L=r^{-3}$，$\chi_0=D(r^{-1}\zeta(r\,\cdot))$，$u$ 为压平的梯度，$F$ 在测试附近等于 $r x_j$。$k_0=e_j\times\nabla\zeta$，令 $c_\zeta=\|k_0\|^2>0$。$K_\alpha$ 是固定孔相位时对全部可动标量积分后扣掉纯角的 Hessian，$k$ 是其二次型平均。该页 (1)–(2) 本身只用有限环面上的梯度方程、带权迹和稀疏标记，误差对 $N>h$ 一致。定 $h,N$ 在热力学极限后送 $L\to\infty$，以 $D_\star=n_0$ 分窗时，把 $\chi_0(x)$ 换成中心值 $\chi_0(z)$ 每项幅度误差 $O(r n_0)$，由[固定相位的逐键尾](../convex/phase.md#固定相位的导数)按中心求和除以 $V_L$ 后消失。局部化本身的误差除以 $mV_L$ 至多 $C((mn_0)^{-2}+(mn_0)^{-4})$。

对各中心先按[额外冻结的全方差分解 (3)](../gauge/defect.md#额外冻结标量)，再用[局部 Hessian (1)–(2)](remainder.md#结论和次序)的上界。事件外及两份纯角之差按[试探上界](../convex/trial.md#固定物理盒的条件积分)处理。$N_\psi\asymp n_0^3$，且 $V_L^{-1}\sum_z|\Pi_T(e_j)\chi_0(z)|^2\to c_\zeta$，$V_L^{-1}\sum_z|\chi_0(z)|^2\le C_\zeta$。因此
$$
 \begin{aligned}
     \overline\lim\,\frac{k(\chi_0 e^{ipx_j})}{m V_L}
             &\le c_\zeta\Pi_1(\eta^2)+C/B+o_{B_*}(1),\\
     \overline\lim\,m r\,\mathbb E
         [K_\alpha(Fu,Fu)-K_\alpha(u,F^2u)]
             &\le c_\zeta\Pi_1(\eta^2)/\eta^2
                   +C\eta^2+C/(B\eta^2)+o_{B_*}(1).
 \end{aligned}
$$
上极限只指体积和 $L$ 两步。第二行代入该页正频比较 (1)，使用 $r^3V_L=1$。第一行的局部上界在 $0<\eta\le c_0$ 有共同 $C$，不需对 $\eta\downarrow0$ 一致的消失项。

最后用[真面长波的有限层试探](../current/floor.md#一层先取长波)，取原测试 $v^0=D_1(\sqrt r F\chi_0)$，分部积分方向为 $g\sqrt r F u$。所引 (4) 的帐篷合成证明同样适用于这份 $v^0$，因主项为 $r^{3/2}k_0$，逐面误差 $O(r^{5/2})$。因此在较大质量 $t_N$ 左端，按此处次序极限的真面方差恰为 $U_{N,t_N-}c_\zeta$。在 $t_h$，按[相位二次差及纯角误差](../convex/residue.md#传给同一质量的长波下界)，分子是 $c_\zeta^2+o_{\rm pow}(1)$，分母至多 $c_\zeta$ 加上第二行右端乘 $g^2/m$，另有 $O(g^4)+o_{\rm pow}(1)$。这些角变分的代价都在取连续极限前成立。按质量序比较，再用 $1-c_\zeta/(c_\zeta+x)\le x/c_\zeta$ 得 (4)。

因 $m/g^2=c\mu_N/g_N^2$，依次取 $N\to\infty,\ B_*\to\infty,\ \eta\downarrow0,\ c\uparrow1$ 得判据 (2)。右端真空的 $U$ 只会较大。由[相对紧性判据 (3)](symbol.md#结论)完成两份单侧真空的 (1)。任一该层周期聚点的二次型夹在两份单侧律之间，故也有同一本质一致估计。最后 $\Pi_1(x)/x$ 在正半轴不增，零端为 $1/(24\pi)$，且 $W_{N,t_N-}\le w_N(t_N)\le W_{N,t_N+}$，得到 (2)。
