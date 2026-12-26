# 点荷合并时真实热场和磁通的联合幂次界

**研究推导，待复核。** 使用[同一停止层的位置界](holder.md)、[带荷热插入](recover.md)和[任意外荷的实源](../guard/source.md#结论)。荷序、量词、物理质量及 $\lambda$ 同[两张位置表](holder.md#结论)，内盒及标记余地一次取足。以下磁通均为**未扣 Coulomb 部分的实际单位磁通**。不对原单极点关联的指数奇性作接触延拓。

## 结论

写 $\theta=1/1024$。对固定物理盒内实 Lipschitz 紧支测试 $f,v$，取
$$
  T_N(f)=e\epsilon^2\sum f(\epsilon x)(\rho_x^2-m_{N,0}),\qquad
  J_N(v)=c_e\epsilon^{3/2}\sum_p v_{\perp p}(y_p)\sigma_p
                                           \mathfrak f_p,\qquad c_e=e/(2\pi),
$$
$\mathfrak f=(db+2\pi m)/g_N$，$\sigma_p$ 是星号的定向。$y_p$ 为面心，亦可取对偶键线平均。测试范数用上确界加 Lipschitz 常数。第 $\sigma$ 份实际带荷概率的期望记为 $E_\sigma$。有以下结论。

1. 两份概率可在同一有限周期耦合，对**所有**上述实测试共用一份耦合，满足
   $$
       \limsup_n E_{\rm cpl}\left[
              |\Delta T_N(f)|+|\Delta J_N(v)|\right]
                 \le C\lambda^{3/2048}
                            (\|f\|_{\rm Lip}+\|v\|_{\rm Lip}).       \tag{1}
   $$
   表达式 $\Delta$ 是同一测试在两份真实配置之差。常数只用固定的物理盒及参数。此式对层 $N$ 一致。
2. 给有限个上述测试，取固定复参数紧集上的复线性组合，记
   $$
       \mathcal C_{\sigma,N}(f,v)=E_\sigma e^{T_N(f)+iJ_N(v)},\qquad
       \mathcal B_{\sigma,N}(f,v)=
                 \mathcal R_{\nu,N}(q_\sigma)\mathcal C_{\sigma,N}(f,v).
   $$
   对每个固定阶的参数偏导 $\partial^\alpha$，包括零阶，有
   $$
       \boxed{\quad
        \limsup_n
        \big(|\partial^\alpha\Delta\mathcal C_N(f,v)|
                +|\partial^\alpha\Delta\mathcal B_N(f,v)|\big)
                         \le C_\alpha\lambda^\theta .
       \quad}                                                       \tag{2}
   $$
   在实指数基点处，除以任一份基点值的相对响应及对数导数也有同样的界。这可用于任意固定实 Lipschitz 紧支的共同质量改权及磁通倾斜。所有测试之间、它们与移动荷点之间都可重叠。

特别，若每一簇的半径至多 $\lambda$，令 $q'$ 把每簇的荷都放到相应中心，重合处合并，零荷删去。则
$$
 \begin{aligned}
   H_\nu(q)\,E_q e^{T_N(f)+iJ_N(v)}
      &= e^{-\mathcal D(q)}\big[
            e^{\mathcal D(q')} H_\nu(q')
                    E_{q'}e^{T_N(f)+iJ_N(v)} + O(\lambda^\theta)
                           \big] .                                  \tag{3}
 \end{aligned}
$$
该式同样可逐阶微分，格点中心可向最近格点取整，半径相应加 $O(\epsilon)$。所有簇各自中性时，方括号里的首项是同列真空响应。部分带净荷时，组心之间仍可任意接近。这里始终保留完整格 $\mathcal D(q)$。

## 终点耦合

只需考虑很小的 $\lambda>0$。用[共同核心](motion.md#两张位置表)，同一标记，选 $a=a_h\asymp\lambda^{1/32}$，$r=\lambda/a$。先将两份归一拉回概率的内盒终点边缘作最大耦合，再各自按终点的条件概率补全配置和辅助噪声。可直接按边缘相对于其和的两个密度取较小者作相同部分。给定这份部分上的终点，各边的条件律存在，因为固定有限周期只有有限维连续变量和可数整数。最后分别恢复真实确定背景。按[终点比较 (6)–(7)](holder.md#密度的逐点比较)，保留吸收对数幂之前的界，终点不相同的概率满足
$$
        \limsup_n P(\text{不相同})
           \le C\ell_h^C(\lambda^{1/512}+\lambda^{1/320}).          \tag{4}
$$
此处终点含 $Z_h,U_h$ 及拉回真面平均 $X_h$。可再丢掉任一份在高度 $h$ 不满足[恢复所需守卫 (2)](recover.md#输入的统一性)的事件，代价 $C e^{-c\ell_h^3}$。以下称剩余部分为 $E$。这一构造与测试无关。

**热场。** 取范数至多一。由[恢复式 (1)](recover.md#读数)，在 $E$ 上将两份热场换成各自的 $c_{h,N}(f)+S_h^A(f)$，总一阶矩代价 $C a^{1/10}$。确定常数严格相同。对终点使用两份弦的并取[宽度 $a^{-1/4}$ 的管](recover.md#管内用绝对值)。里面两份 $S_h^A$ 分别至多 $C a^{1/2}\ell_h^C$，由该页 (3) 求和。管外折叠径向角在两端都小，按[确定键差 (4)](motion.md#短弦与树相位)，同一路径的站相位和局部键相位差至多 $C\ell_h^C r$。标量表相同，径向站旋转后只多该相位差。用[插入导数 (3)](../diagonal/insertion.md#定义与场界)，每根差至多 $C a\ell_h^C r$。根数至多 $C a^{-3}$。于是
$$
       \limsup_n E_{\rm cpl}\mathbf1_E |\Delta T_N(f)|
                 \le C[a^{1/10}+\ell_h^C(a^{1/2}+a^{-2}r)] .        \tag{5}
$$

**磁通。** 记两份紧支确定面为 $F_\sigma$。其对 $J_N(v)$ 的贡献
$b_\sigma(v)=\epsilon\sum v_{\perp p}\sigma_p F_{\sigma,p}/(2\pi)$
满足
$$
             |\Delta b(v)|\le C\lambda(1+|\log\lambda|).            \tag{6}
$$
确实各标记的 $C\lambda$ 球内用[真面点界](../convex/pole.md#紧支的确定场)，即格距单位的 $C(1+D)^{-2}$，合计只付 $C\lambda$。余处用[短弦差分 (2)](motion.md#短弦与树相位)，面差至多 $C\epsilon^2\lambda/d^3$，$d$ 为最近标记的物理距离。每壳贡献 $C\lambda$。

把拉回真面在高度 $h$ 的归一读数写为
$$
     J_h^*(v)=c_e a^{3/2}\sum_{p_h} v_{\perp p_h}(y_{p_h})
                                                   \sigma_{p_h} X_{h,p_h}.
$$
按[真面平均](../guard/half.md#实面提升与角字符)，$X_h=s^{-1/2}\mathcal Q_2^{(s)}(\mathfrak f-F_\sigma/g_N)$。展开到细格，测试值换成附近粗面值的凸组合。确实 $\mathcal Q_2^{(s)}$ 的列和为 $1/s$，乘 $a^{3/2}s^{-1/2}$ 后是所需的 $\epsilon^{3/2}$，且全部粗面距细面至多 $C a$。故它与原细格测试相差至多 $C a$，支撑仅多固定余量。由[实际面源的一阶矩界](../guard/source.md#结论)及确定面绝对值求和有界，
$$
       \limsup_n E_\sigma|J_N(v)-b_\sigma(v)-J_h^*(v)|\le C a .
$$
这里 $J_h^*$ 照原拉回增广律读取。它在 $E$ 上两份相同，故结合 (6) 控制 $E$ 上的磁通差。

最后在 $E^c$ 选八阶矩，用[全段联合源界](../guard/source.md#结论)得两份真实场的绝对一阶矩贡献至多 $C P(E^c)^{7/8}$，按先送周期的上极限理解。式 (4)–(6) 合并给 (1)，因为 $7/(8\cdot512)>3/2048$，且 $a^{1/10}\asymp\lambda^{1/320}$。全不移动可用恒等耦合，$\lambda$ 不小时直接用任意耦合。

## 联合指数和局部律

置 $z_\sigma=T_N(f)+iJ_N(v)$。在复系数紧段上用 (1) 的实测试分解及
$$
     |e^{z_1}-e^{z_2}|\le
        \min(2,|z_1-z_2|)\,(e^{\operatorname{Re}z_1}
                                   +e^{\operatorname{Re}z_2}).
$$
右侧用 $4/3,4$ 的 Hölder 不等式及[联合指数上界](../guard/source.md#局部改权与理想读数)，得到 $O(\lambda^{9/8192})$，强于 (2)。再乘 $\mathcal R$，用[对数位置界 (1)](holder.md#结论)及两面界，得无导数的 (2)。在稍大复紧集作 Cauchy 积分即得所有导数。实指数的均值由 Jensen 及一阶矩有一致正下界，故也给改权和实点对数导数。齐次时，同样的固定层传递给[单侧真空](../current/layer.md#结论)。粗糙测试若只按 $\mathcal A$ 范数逼近而无统一 Lipschitz 界，则由源界仍有连续性，未要求保持同一幂次。

另由 (1)，在任一固定物理盒中乘一枚紧支光滑截断，把测试盒嵌入较大的周期立方，则
$$
 \limsup_n E_{\rm cpl}
        \big(\|\Delta T_N\|_{H^{-s}}+\|\Delta J_N\|_{H^{-s}}\big)
                            \le C_s\lambda^{3/2048},\qquad s>4 .
$$
这里场指按测试配对定义的带截断格分布。用 Fourier 级数的加权绝对和控制平方和根，频率 $k$ 的 Lipschitz 范数至多 $C(1+|k|)$，所涉求和可由热场磁通的一致矩界截尾。严格地，在固定 $N$ 可先沿周期选取有限盒局部联合弱极限，按每一测试的连续性和一致可积性传 (1)，再求和。对原周期上极限，固定 $N$ 的格分布总变差有与充分大周期无关的有限期望界，由有限个单点读数的矩界相加即得，因此同一截尾可行。由此在任何已有的共同连续子列上，点表到带荷局部概率的映射对该负 Sobolev 范数的一阶 Wasserstein 距离也满足上述界。两边的紧性可用较小的 $s'>3/2$ 的二阶矩及紧嵌入得到，联合耦合再取弱聚点即可。

在两张表先以有符号整数测度表示时，可对差表的每一对正负单位移位各添或删同点抵消对。这使两表化为相同的标签列表，最大位移不超过一份最优整运输中的最大距离。因两边荷数有界，(1)–(3) 的常数仍可选成一致的。
