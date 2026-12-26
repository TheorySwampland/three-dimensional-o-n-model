# 从光滑物质流探针读出磁单极的相对振幅

**研究推导，待复核。** 固定[物质流短距真空](connection.md)的参数。以下只在原来的连续联合律上用实联络特征函数
$$
                 \chi_r(b)=\mathbb E_t e^{iK(r^{-1}b(\cdot/r))}.
$$
由[全窗极限](connection.md)及[二次型估计](polarization.md#含接触项的窗比较)，对每个固定实 $\dot H^1\cap\dot H^{1/2}$ 联络有 $\chi_r(b)\to\chi(b)>0$。确实前者对横向 $\dot H^{1/2}$ 范数一致连续，故可由光滑紧支逼近。所有下式都可用物理大盒的光滑截断作读数，先在给定各参数时撤去这个普通截断。特别这些 $\chi_r$ 也由[实磁通的母函数](../diagonal/matter.md#横向场)确定。

## 结论和顺序

取互异的点 $x_i\in\mathbb R^3$、非零整数 $d_i$，满足 $\sum_i d_i=0$。令 $v$ 是不平行于任何 $x_i-x_j$ 的单位向量。对 $L>0$ 取 $y_i=x_i+Lv$。以 $\gamma_i$ 表从 $x_i$ 到 $y_i$ 的线段切向量测度乘 $d_i$，$\operatorname{div}\gamma_i=d_i(\delta_{x_i}-\delta_{y_i})$。令 $\psi_\eta$ 为光滑紧支近似单位，支在半径 $\eta$ 的球内，置
$$
       A_{i,\eta}=-2\pi\operatorname{curl}(-\Delta)^{-1}
                                      (\gamma_i*\psi_\eta).
$$
这些实势光滑、无散，远处为 $O(|x|^{-2})$。通量采用 $2\pi$ 单位。用[布朗回路有限部分](../lattice/fusion.md#布朗回路的有限部分)的 $F_{\boldsymbol d}$ 和[单荷指数](../lattice/index.md#级数) $\Delta_d$，记
$$
               c_d=F_{(d,-d)}(0,e_1),\qquad
                   \Delta_d=2 C_d .
$$
则
$$
 \boxed{\quad
 e^{-F_{\boldsymbol d}(x)}
   = e^{-\sum_i c_{d_i}/2}
     \lim_{L\to\infty}L^{-\sum_i\Delta_{d_i}}
     \lim_{\eta\downarrow0}\lim_{r\downarrow0}
        \left[
           \frac{\chi_r(\sum_i A_{i,\eta})}
                    {\prod_i\chi_r(A_{i,\eta})}
        \right]^{1/2}.
 \quad}                                                            \tag{1}
$$
取正平方根。先在固定形状和固定管宽下取连续理论的短距极限，再缩管宽，最后将反荷的相对距离送至无穷。若只比较相同荷表的两种位置，逐荷常数和 $L$ 的幂可同时相消。这给[原格中间尺度的完全去 Maxwell 振幅](../lattice/fusion.md#该有限部分对应的格点读数)同一份位置函数，两个构造的极限次序不同。

还可单独读取任意外加光滑紧支联络 $b$。此处允许原点表不满足中性。记 $Z_{\boldsymbol d,x}(\gamma)$ 为时长任意的闭桥绕原点表的[单位复相位](../lattice/holonomy.md#结论)。以 $A_\eta=\sum_i A_{i,\eta}$，则
$$
 \boxed{\quad
      \lim_{L\to\infty}\lim_{\eta\downarrow0}\lim_{r\downarrow0}
                   \frac{\chi_r(A_\eta+b)}{\chi_r(A_\eta)}
       =\chi(b)\exp\!
           \int\operatorname{Re}\big[
              (Z_{\boldsymbol d,x}-1)(e^{i\Phi_b}-1)
                                  \big]\,d\Lambda .
       \quad}                                                      \tag{2}
$$
$\Phi_b,\Lambda$ 见[实联络的回路公式](loop.md)。式 (2) 可对任意固定有限组 $b$ 的实振幅取任意固定阶导数。这些是**带相位权的相对读数**。分母不是单点重整化常数，本页没有给出局域、正概率或反射正的带磁荷场。特别，未把 (1) 等同于固定物理间隔时只除点状自能的格点极限。

## 去除细管的自项

先取 $r\downarrow0$。对 (1)，用[回路公式](loop.md#结论)写出对数比，被积函数是
$$
             \operatorname{Re}\left(
              \prod_i Z_{i,\eta}-1-\sum_i(Z_{i,\eta}-1)\right),
              \qquad Z_{i,\eta}=\exp(i\Phi_{A_{i,\eta}}).
\tag{3}
$$
其绝对值至多固定常数乘 $\sum_{i<j}|Z_{i,\eta}-1|\,|Z_{j,\eta}-1|$。对 (2) 把对数比减去 $\log\chi(b)$，只剩两份相位差的实部乘积，即 $\operatorname{Re}[(\prod_i Z_{i,\eta}-1)(e^{i\Phi_b}-1)]$。需控制这两个表达式；单条细管的回路自项无需独立收敛。

在离线段正距离的区域，$A_{i,\eta}$ 光滑收敛到
$A_i=-2\pi\operatorname{curl}(-\Delta)^{-1}\gamma_i$。有
$$
       \operatorname{curl} A_i=
         -2\pi\nabla(-\Delta)^{-1}\operatorname{div}\gamma_i
                                                    -2\pi\gamma_i.
$$
故闭曲线在避开线段时的相位，模 $2\pi$ 正是两端的单极相位。可先对多边形取横截线段且不触端点的填面，第二项的通量是 $2\pi$ 整数倍。再用局部势替换各段，按 Stratonovich 链式法则得到桥上的同一式。三维桥几乎必然避开每一条给定直线：正交投影为二维桥，在任一半程用自由布朗运动密度比较。二维布朗运动从非零点碰到半径 $\epsilon$ 小圆后再出固定大圆的相关命中概率由环域的 $\log|x|$ 调和函数控制，令 $\epsilon\downarrow0$ 即为零，再送大圆。根点在线上为零测集。在任意离管有正距离的截停下，光滑势的一阶收敛给积分依概率收敛，撤停由桥的正最小距离得到。因此 $Z_{i,\eta}$ 趋于两端的单位相位。

## 互离曲线的可积控制

先固定 $L$。记 $D_i(z)=\operatorname{dist}(z,\operatorname{supp}\gamma_i)$。由 Coulomb 核导数沿线积分及在管内的卷积尺度，
$$
          |\nabla A_{i,\eta}(z)|\le C (D_i(z)+\eta)^{-2}.
$$
例如在 $D_i\le2\eta$ 处，$-\nabla\nabla G_0*\psi_\eta$ 在距核点 $O(\eta)$ 内至多 $C\eta^{-3}$，外部至多距离的负三次，沿线得此界。对 $t\le1$ 的根点为 $z$ 的桥，
$$
      \|Z_{i,\eta}-1\|_{L^2(\mathbb P_{z,t}^{\rm br})}
                   \le C\,\frac{t}{(D_i(z)+\sqrt t)^2}.
\tag{4}
$$
确实在半径 $(D_i(z)+\eta)/4$ 内减根点常量，曲线闭合时常量总积分为零。两半分别停于出球，Itô 等距及散度零给二阶矩平方根至多 $Ct/(D_i+\eta)^2$；出球部分用相位上界二及最大位移四阶矩。再和常数界取小。平滑紧支 $b$ 的对应上界可取 $C_b t(1+|z|)^{-2}$，在其支撑附近使用一阶导数界和漂移，远处使用到达支撑的概率尾。

不同线段互离。对两条线的 (4) 作 Cauchy–Schwarz 后，根点积分至多 $C_L t^2(1+|\log t|)$。在任一线段附近另一距离有正下界，距第一线段小于 $u$ 的管体积为 $O_L(u^2)$；全体之外用 $O_L(t^2(1+|z|)^{-4})$。与光滑 $b$ 的交叉项同样有此界。乘 $t^{-5/2}$ 后在零点可积。

$t\ge1$ 时每一份 $\int dz\,\mathbb E^{\rm br}_{z,t}|Z_{i,\eta}-1|^2$ 至多 $C_L(1+t)$。将全部线段置于一固定大球内。桥碰球的根点积分用[半桥切成单位时段](loop.md#由有限格求积分)的界。其余桥的两半停于首次进球，球外 $A_{i,\eta}$ 的平方积分一致有界，根点积分后的 Itô 等距至多付 $C_L t$。平滑 $b$ 用相同的碰球界即可。乘时长权后在无穷端可积。对每个固定时长，根点趋于无穷的尾还可由 (4) 的停球证明给出 $O_t((1+|z|)^{-4})$ 的平方界。因此两个交叉表达式均可撤去 $\eta$，线段选择和光滑核不再出现。

## 远处分组及混合读数

将 (3) 的极限按[有限部分 (1)](../lattice/fusion.md#布朗回路的有限部分)积分。每份偶极均中性，紫外截断常数在差中逐点相消。得到
$$
            -F_{(\boldsymbol d,-\boldsymbol d)}(x,y)
                   +\sum_i F_{(d_i,-d_i)}(x_i,y_i).
$$
原表中性时，第一项按[两簇合并公式 (7)](../lattice/fusion.md#分组的合并律)为 $-2F_{\boldsymbol d}(x)+o(1)$。每个偶极给 $2\Delta_{d_i}\log L+c_{d_i}$。取一半并按 (1) 校正，即证第一式。

对 (2)，此时被积函数中的远端荷可以刪去。给定 $t$，单荷相位差和光滑联络相位差在根点与相对桥的乘积空间均平方可积。平移前者至无穷后，其绝对值与后者绝对值的配对趋零，由先截根点支撑可知。任一单荷的这份二阶范数是 $C_d' t^{3/4}$，由[单位桥公式](../lattice/holonomy.md#结论)缩放。光滑联络相位差的二阶范数在 $t\le1$ 时至多 $C_b t$，在 $t\ge1$ 时至多 $C_b\sqrt t$。这两个乘积按 $t^{-5/2}dt$ 可积，故可撤去所有远端荷，不用原表中性。

最后说明源微分。固定 $L,\eta$ 时，实际 $K$ 对每个光滑 $b$ 的短距读数有[全部固定阶的矩界](connection.md#放回任意物理长度)。有界相位与这些读数可联合取极限，普通势的截断误差用 $\dot H^{1/2}$ 二阶界与 Cauchy–Schwarz。对 (2) 的右边，若求导至少两阶，直接用[回路相位的高次可积性](loop.md#线性积分和高次矩)及 Hölder。若一次，短时仍用 (4) 与光滑联络的**线性**积分范数 $O_b(t)$，空间远端可用任意幂的碰球尾。长时将该光滑联络换为其无散投影，梯度不改变闭路积分。根点积分后的两半 Itô 等距给二阶范数至多 $C_b\sqrt t$。因此撤去管宽及远端时均有可积界。在固定 $t$ 的根点尾上仍可先截断再用平移。这就证明了相对混合读数，不需未归一的单极插入本身有概率极限。
