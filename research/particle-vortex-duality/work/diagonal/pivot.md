# 移动小盒的最细面守卫与硬边值

**研究推导，待复核。** 按[紧支跳跃角](../lattice/interior.md#结论)，固定原 GG 参数，$\epsilon=a_N=d5^{-N}$，$r\downarrow0$，$\mu=\epsilon/r\downarrow0$。共同容许周期定层先取热力学极限，**不规定** $\mu$ 与 $r$ 的相对速度。取[紧支联络](../lattice/stationary.md#设置与结论) $A$ 和固定支撑倍数 $C_0$。物理质量平方增量 $\nu$ 在半径 $10Rr$ 内为零，盒外允许任意非负。以 $H_\nu(A)$ 记整数物质流特征，$\mathcal D(A)$ 为无限格无质量行列式，$\mathbb Q_A$ 为只在标量跳跃中增加 $A$ 后归一的真实正律。$R$ 是固定充分大数。

## 结论

[小盒比较](../lattice/interior.md#结论)及[同一盒的位置合并](../lattice/interface.md#结论和坐标)在上述同列成立。即
$$
 \begin{aligned}
     \limsup|\log H_\nu(A)+\mathcal D(A)| &\le C R^{-1/2},\\
      (\log H_\nu(A)+\mathcal D(A))-
      (\log H_\nu(A')+\mathcal D(A')) &\longrightarrow0 .           \tag{1}
 \end{aligned}
$$
第二式限于该处相同极限点表、同一 $\nu$、同一切口及相合的附加光滑势。允许任意相对合并速度和反号消去。$C$ 不随 $R$ 增长。

取 $P_j=r/a_j$、$g_j=e\sqrt{a_j}$、$\ell_j=-\log g_j$。取[非驻定一步](../lattice/stationary.md#设置与结论)中充分大的固定 $B$，令 $h$ 为 $P_h\ge\ell_h^B$ 的第一层，若此层不早于 $N$，就取 $h=N$。于是在 $h<N$ 时 $P_h\asymp\ell_h^B$，否则 $P_N\le C\ell_N^B$。总有 $P_h\to\infty$。

## 只让小方差余项支付配分比

先给最细层的局部估计。设某一确定跳跃角 $A$ 下
$$
                  -\log H_\nu(A)\le C\ell_N^D                    \tag{2}
$$
在充分大周期成立，$D$ 任意固定。写 $X=F_N/g_N$ 为真面，$F_N$ 闭，未加任何确定磁源。对每个面 $p$ 和固定 $\delta>0$，有
$$
         \mathbb Q_A\{|X(p)|>\delta\ell_N^2\}
                                    \le C e^{-c_\delta\ell_N^4}.    \tag{3}
$$
直接用带角权的实指数上界会付 $H_\nu(A)^{-1}$，当 $D>4$ 时不能由原方差吸收。

记 $D_1$ 为最细实键到面的外差分，$\mathcal L$ 为各面分量的普通正 Laplace。取 $J=\ell_N^{D+2}$，在周期格上用
$$
          w=D_1^*\int_0^{J^2}e^{-t\mathcal L}\delta_p\,dt,\qquad
                 z=e^{-J^2\mathcal L}\delta_p .
$$
闭性给 $X(p)=(D_1w,X)+(z,X)$，因为在闭面上 $D_1D_1^*=\mathcal L$。由 Fourier 乘子或热半群，
$$
        \|D_1w\|_2\le1,\qquad \|w\|_1\le C J^2,\qquad
                    \|z\|_2^2\le C J^{-3}.
$$
末式在周期充分大时成立，直接按主频求高斯和，包含了调和分量。由[实指数的 Poisson 上界](../lattice/maxwell.md#定理二分出-coulomb-自能)，
$E_{\mathbb Q_A} e^{(z',X)}\le H_\nu(A)^{-1}e^{\|z'\|^2/2}$
对任意实表 $z'$。确实无荷积分中的整数流展开只多模一相位。于是 $(z,X)$ 的两尾即使付 (2) 也满足 (3)。

令 $g=g_N,\ell=\ell_N$，限制
$$
          W=\sum_{l=xy}|w_l|\rho_x\rho_y\le g^{-1/2}.
$$
按[有确定跳跃角的理想标量比较](../lattice/lifted.md#通过高层的真实概率)及[真空的单站界](../guard/half.md#结论)，$\|W\|_k\le C k J^2$ 对 $1\le k\le c\ell^3$ 成立，故补集概率至多 $C e^{-c'\ell^4}$。此限制在键平移下不变。在限制内计算 $E_{\mathbb Q_A}\exp[\lambda(D_1w,X)]$ 的未归一于该事件的积分。完成 Maxwell 平方，键平移 $\lambda g w$，跨支时同时改整数余边界，保持闭性和全部周期求和。跳跃作用改变量至多 $|\lambda|g W$，因逐键余弦为一阶 Lipschitz。故
$$
   E_{\mathbb Q_A}\!\left[\mathbf1_{W\le g^{-1/2}}
                         e^{\lambda(D_1w,X)}\right]
        \le \exp\{\lambda^2/2+|\lambda|\sqrt g\}.
$$
两符号取 $|\lambda|$ 为足够小固定倍的 $\delta\ell^2$ 给 (3)。这一步无需 $A$ 的小角条件，未对 $W$ 内重新归一。

## 可插入中间层时

当 $h<N$，先在周期格应用[各层正权 (2)](../lattice/interior.md#各层正权和小盒)和[带权上界 (3)–(5)](../lattice/interior.md#带权上界和拉回守卫)。这些估计发生在归一律的最高失败层分析之前。说明此时可用的共同误差。

* $j\ge h$ 时 $P_j=5^{j-h}P_h\le C g_j^{-2}$，每层[行修正后的消元](../lattice/stationary.md#设置与结论)误差 $\ell_j^C g_j^{1/50}$ 可从 $h$ 到任意 $N$ 求和。各步几何余量总宽 $O(rP_h^{-1/10})$，各标签的粗点数至多 $C_R P_j^3$。固定 $R$ 的边缘截断、核尾及守卫并集的误差只用这些界。
* 写 $c_j=e^{-d_{>j}}/H_\nu(A)$。该处 (5) 给
  $\log c_j\le C(1+j)+C\ell_h^C P_h^2$。
  在 $j=N$ 就得到 (2)，可取任一充分大的固定 $D$。在其余高度，$J_j=\lceil\min(P_j^{9/10},g_j^{-17/18})\rceil$ 仍使 $J_j^3$ 压倒 $\ell_j^C\min(P_j^2,g_j^{-8/3})+\log^+ c_j$，取 $B$ 时如原证明先固定所需幂次。
* 以 (3) 代替原证明中固定 $r$ 下使用的 $O_r(1+N)$ 对数代价。其余[最高失败层](../convex/upper.md#拉回律的局部守卫)从 $N-1$ 到 $h$ 都使用相对的单面估计。标量理想界已在归一律成立。于是两份正终点权的好集质量仍为 $1+o(1)$。

在[终点两份密度及大块均值](../lattice/interior.md#终点的两份标量密度)中，标量盒半径 $L=RP_h$ 为固定对数幂，所用经典和非二次误差为 $g_h$ 乘固定对数幂。软钉比 $s=a_h/\epsilon$ 只须为至少五的五进幂。[外值能量和全格行列式](../lattice/harmonic.md#几何和两个作用)各估计均对 $s$ 一致，故原[比较配分](../lattice/interior.md#比较配分)给首式。对于第二式，[给定外部的能量差](../lattice/interface.md#给定外部的能量差)只需 $\mu\to0$、$P_h\to\infty$ 及 $sP_h=1/\mu$，特别其外部软钉的 $L^2$ 误差为 $O(P_h^{-2})$。由[两种概率的同一比较](../lattice/interface.md#回到两种概率)得出结论。

## 只能在最细层停下时

设 $h=N$、$P=P_N=1/\mu\le C\ell_N^B$，$L=RP$。以 $\Lambda$ 为半径 $L$ 的最细站盒。先用 Jensen 在未移真空取跳跃作用差的期望。每条变化键只付两端模长乘积的两倍，故 $-\log H_\nu(A)\le C P^3$，得 (2)。由 (3) 及理想标量比较，在两份真实概率的半径 $3L$ 盒均可以要求 $|X|+|\phi|\le C\ell_N^2$，只损失 $o(1)$。在该盒取只依赖键的小规范，径向填面给键角 $O_R(Pg_N\ell_N^2)$。取 $Z$ 为相应标量值。

给定全部键及整数和外部标量，在 $|Z|\le C'\ell_N^2$ 的放大集上，两份积分分别由普通和磁性 Dirichlet 高斯积分乘同一外部测度给出，相对误差 $1+o(1)$。带角归一律另外除 $H_\nu(A)$。确实内外邻键上的真空小角及单站势只付
$$
            C_R P^3\left(Pg_N\ell_N^6+g_N^2\ell_N^8\right)=o(1)
$$
的振幅，外加质量在此为零。在磁性高斯内保留整份 $A$，没有把 $A$ 当小量处理。真角与标量约束只需上述两种上界，放大后允许整份符合上界的内部标量。无需其中一份概率的外值在另一份概率下也有预先的下界。

将[内盒能量](../lattice/harmonic.md#几何和两个作用)取 $s=1$，把外部软钉改为固定 $Z_{\Lambda^c}=\omega$，内区无钉，$d_{>N}=0$。逐项说明需要的替换。

* 两份 $C_\sigma$ 即相应 Dirichlet 逆。由模长 Poincaré 和逐路径取模，$\|C_\sigma\|\le C L^2$，$|C_\sigma(x,y)|\le G(x-y)$。故该页 (2)–(4) 保持，差场在立方外恒零，普通调和壳估计可直接使用。[全格行列式误差 (7)](../lattice/harmonic.md#接到无质量行列式)中的返回 Green 界现在直接是全格逆与 Dirichlet 逆之差，仍给 $C/R$。
* 对五进立方 $b\le L$，按[实际标量的平均 (7)](../lattice/interior.md#由实际粗标量得到边界均值)重新取样 $\log_5 b$ 步理想平均。树相位误差仍为 $O_R(g_N\ell_N^{C_B})$，因为 $b\le RP$，所到高度至少 $N-O_R(\log\ell_N)$。比较该高度理想二阶矩得 $E|\ell_b Z|^2\le C/b$，其中期望只积原好集，$\ell_b$ 为立方平均。对 $Z-m_\sigma$ 用该页 (8) 的位移和放大集作同一估计，位移只用 $C_\sigma\ell_b^*$ 的逐点上界。故条件均值满足[大块条件 (5)](../lattice/harmonic.md#只用大块平均)。若 $P$ 极缓慢增长，不把 $\ell_N^2$ 视为 $L$ 的多项式。此时 $v_\sigma=m_\sigma$ 于内区，直接将 $b=1$ 的二阶估计在 $O(L^3)$ 个点上求和，给该节所需的粗多项式上界。于是 $E S_\sigma^2\le C/L$，常数在先送同列上极限后与 $R$ 无关。
* 依[同一比较配分](../lattice/interior.md#比较配分)，可在各自好集另限 $P S_\sigma^2\le R^{-1/2}$，丢失质量至多 $C R^{-1/2}+o(1)$。外值有 $C\ell_N^2$ 界，两份磁调和均值都由模长最大值原理满足同一上界。故放大截断下的两份高斯都恢复全积分至相对误差 $1+o(1)$。由双向能量差得到 $|-\log H_\nu(A)-D_\Lambda|\le C R^{-1/2}+o(1)$，再用全格行列式误差即得 (1) 首式。

对合并，仍用[外值能量的极限](../lattice/interface.md#给定外部的能量差)。现在差分试函数 $w$ 在 $\Lambda^c$ 必须为零，格能量就是 $\mu$ 乘内及跨界键上的磁差分平方和。外部 $L^2$ 误差为零，边界附近磁势为零给普通零迹。极限线段外的差商弱下界和避线光滑函数逼近不变。平坦均值在切口带的内估计仍由普通调和性和 $\sqrt P S_0\le M$ 得到。故该页 (2) 成立。两份真实积分及两份全格自由积分分别应用[同外部之比 (4)](../lattice/interface.md#回到两种概率)，取差即得 (1) 第二式。全程不需要 $P$ 有任何对数幂下界。
