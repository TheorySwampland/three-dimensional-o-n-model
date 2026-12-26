# 盒外固定时的内层热插入

**研究推导，待复核。** 沿用[早停压强](pressure.md)的参数，这里把停止高度记为 $H$，物理格距 $a_j=d5^{-j}$，$g_j=e\sqrt{a_j}$，$\ell_j=-\log g_j$，$r_j$ 为几何半径。$\epsilon=a_N$，$N>H$。固定两实质量平方位移 $a,b$，$s=b-a$，$\mu_u=\mu_*+u\epsilon/(2e^2)$。本页 $a$ 表质量参数，单独的格距始终带下标。$H$ 足够大使两条截断轨道和其间小邻域均满足[细层稳定界](pressure.md#选一个共同的停止高度)。

## 常数与结论

记 $v_j(u)$ 为[无移除区真空步常数](pressure.md#活动积分的商)的共同站值。令 $V_H^u(q,y)$ 为[高度 $H$ 的局部有效密度](../diagonal/cut.md#有效密度)，即折叠后的经典能量加 $\mathrm{wLh}$。置
$$
 B_H(a,b)=-(\mu_b-\mu_a)\epsilon^2/\epsilon^3
       -\sum_{j=H}^{N-1} a_j^{-3}[v_j(b)-v_j(a)]
                         +\frac{s\,m_{N,0}}{2\epsilon}.             \tag{1}
$$
$m_{N,0}$ 为[共同热场中心](thermal.md)。这些常数允许依赖环面和格距，此处不单独令其取极限。

设 $Q$ 为边长 $L\ge d$ 的半开物理立方盒，沿高度 $H$ 的格胞切分，$Q_j$ 为它在高度 $j\ge H$ 的站集。考虑[给定外部和高度 $H$ 数据的正活动积分](boundary.md)，其更细层的保留集到 $Q$ 均有至少一个固定物理长度的余地。$\mathbb E^{\rm act}_{a,y}$ 在质量 $a$ 对真实活动变量按该积分归一。$y$ 在 $Q$ 及其固定扩大盒内具有整盒的实小规范，$|z_H|\le C\ell_H^2$，键角至多 $C g_H\ell_H^2$。同时满足[真实窗口所用的可容许性和小参考场](../diagonal/history.md#全部窗口内的小参考场)。则
$$
 \boxed{\quad
  -\frac{s}{2e}\mathbb E^{\rm act}_{a,y}T_N(\mathbf1_Q)
     = |Q|B_H(a,b)
       -\sum_{q\in Q_H}\big[V_H^b(q,y)-V_H^a(q,y)\big]
             +O_{a,b}\big(|Q|\delta_H+C_H L^2\big) .
 \quad}                                                            \tag{2}
$$
可取 $\delta_H\to0$，$C_H\le C_{a,b}a_H^{-6}$，常数允许依赖固定的 $\kappa,d,e$，与 $N$、大环面、外部数据及 $L$ 无关。盒差实际仅改变质量，不改变经典项。

以下证明是对**固定历史内部的条件均值**作计算，不对盒外的稀有条件先作概率上界。末端用 Jensen，避免对固定边界的有符号剩余和作对数。

## 从细格读到高度 H

以 $\mu_a+u\epsilon/e$ 中 $u=0$ 的导数记点号，即 $\dot W=2e\,\partial_a W$。用[未重排热插入 $C_j$](../diagonal/insertion.md#定义与场界)及[一步平均 $P_j$ 和局部版本](../diagonal/localize.md#定义)，测试在各高度取 $\mathbf1_{Q_j}$。因为盒子按 $H$ 级格胞切分，各子块内此值相同。置 $S_j^\flat=\sum_{q\in Q_j}C_j^\flat(q;1)$。在最细高度，$\operatorname{div}$ 约束不改站点模长，且所有读点远离深区，由[窗口上实际模长界](../diagonal/history.md#全部窗口内的小参考场)，
$$
       g_N|z_N|\le C(\epsilon+\sqrt{g_N}\ell_N^9)< g_N^{2/5}.
$$
故 $S_N^\flat=e\epsilon^2\sum_{x\in Q_N}\rho_x^2$，不需截断尾估计。

给定直到高度 $j$ 的活动数据，每个 $q\in Q_j$ 都是[一步条件比较](../diagonal/localize.md#一个球内的条件密度)中的内部站。所有所需邻域物理宽度的总和为 $O(a_H(1+\ell_H))$。由该比较及[球心读数](../diagonal/localize.md#球心的读数)，
$$
   \left|\mathbb E^{\rm act}
      \left[\sum_{x\in B(q)} C_{j+1}^\flat(x;1)
                       \,\middle|\,\text{至高度 }j\right]
                     - P_j^\flat(q;1)\right|
                \le C e^{-cK\ell_{j+1}} .                          \tag{3}
$$
这里 $B(q)$ 是 $125$ 枚子站。该条件估计只用带区域步积分及远离保留集的条件，不用最粗层气体。实核估计和插入界都允许当前基线 $a$，因为只在 $j\ge H$ 处用同一小场类和质量微分界。

对每个允许的后续活动步列，[小角延拓](lifting.md#逐层的应用)给 $Q$ 的固定扩大盒上的实角表，逐层模长及角度归一数据均至多 $C a_j^{1/5}$，标量无截断。外部填零得到全环面小实数据 $U$，其各局部折叠读数按[规范比较](../diagonal/localize.md#球心的读数)可换成同一份 $U$ 上的读数，逐站代价至多 $C e^{-cK\ell_j}$。对
$$
         D_j(q,U)=P_j(q,U;1)-P_j(q,0;1)-C_j(q,U;1)
$$
有 $\sum_q D_j(q,U)=0$，见[齐次抵消 (5)](../diagonal/kernel.md#齐次抵消与平滑测试)。且
$$
                |\partial_{U_z}D_j(q,U)|
                    \le C a_j^{2-1/12} e^{-c d_T(q,z)}
$$
由[一步修正 (4)](../diagonal/kernel.md#单步修正)和[步密度导数 (4)](../diagonal/insertion.md#单步密度的平方小量)。沿 $0$ 至 $U$ 积分，将每个数据导数前的指示系数改为 $\mathbf1_{Q_j}(q)-\mathbf1_{Q_j}(z)$。由于
$$
       \sum_{z,q}|\mathbf1_{Q_j}(q)-\mathbf1_{Q_j}(z)|
                   e^{-c d_T(q,z)}\le C(L/a_j)^2 ,
$$
只损失
$C L^2 a_j^{1/5-1/12}$。这一步特意按边界计费，不在尖盒指示上使用逐点微分。

另有 $P_j(q,0;1)=\dot{\mathrm{SS}}_j(q,0)$，右端的零表示临界数据为零。确实对[带窗实核](../diagonal/kernel.md#齐次抵消与平滑测试)在零背景求一步负对数积分的导数，结果为 $\mathbb E\sum_x(\dot W_{j+1}(x,F_{j+1})-\dot W_{j+1}(x,0))$，由[插入总和等式 (2)](../diagonal/insertion.md#定义与场界)等于 $\sum_q P_j(q,0;1)$。另一方面同一导数等于 $\sum_q\dot{\mathrm{SS}}_j(q,0)$，两边平移不变故逐站相等。

将这些式子和 (3) 合并，沿各高度对条件期望作塔式求和，得
$$
 \mathbb E^{\rm act}_{a,y} S_N^\flat
    =S_H^\flat+\sum_{j=H}^{N-1}|Q_j|\dot{\mathrm{SS}}_j(0)
                     +O\big(L^2 a_H^{1/10}+|Q|\delta_H\big).
\tag{4}
$$
这里及以下允许增大 $\delta_H\to0$，选数中固定的 $K$ 足以令 $\sum_{j\ge H}a_j^{-3}e^{-cK\ell_j}\to0$。

## 无重排插入换回重排作用

在高度 $H$，依同一份全表 $U$ 读小数据。由[插入恒等式](../diagonal/insertion.md#定义与场界)，
$$
  \sum_q[C_H(q,U;1)-\dot W_H(q,F_H(U))+\dot W_H(q,0)]=0 .
$$
每一项在 $U=0$ 为零，固定输入偏导至多 $C a_H e^{-c d_T(q,z)}$，由[插入导数](../diagonal/insertion.md#定义与场界)和[质量一差](../diagonal/stability.md#线性部分和余项的传递)。仍按前节的指示系数差，换回 $Q_H$ 内的折叠读数，得
$$
          S_H^\flat=\sum_{q\in Q_H}
                 [\dot{\mathrm{wLh}}_H(q,y)-\dot W_H(0)]
                            +O(C a_H^{-1}L^2+|Q|\delta_H).
\tag{5}
$$
[总和递推](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L126-L130)在全零数据给
$$
 \sum_{q\in Q_H} W_H(q,0)=
    -\mu_a\epsilon^2 |Q_N|
      +\sum_{j=H}^{N-1}|Q_j|\big(\mathrm{SS}_j(0)-v_j(a)\big).
$$
这里用全环面等式按体积比例取值，因每个高度零数据上逐站同值。求点号导数，代入 (4)–(5)，再减去 $e\epsilon^2m_{N,0}|Q_N|$，得到 (2) 中 $V_H^b-V_H^a$ 和 $B_H(a,b)$ 都改为关于 $s=0$ 的线性部分的式子。

## 有限质量差的余项

[内部步的二阶压强估计 (3)](quadratic.md#二次压强)在基线 $\mu_a$ 依旧成立，证明只用高层的共同轨道界。故 (1) 中实际真空差与线性部分相差至多 $C_{a,b} a_H^{1/2}(1+\ell_H)^{24}$ 每物理体积。对 $\mathrm{wLh}$，由[轨道二差](../diagonal/stability.md#变量和局部界)，每次物理质量二阶导的局部范数至多 $C a_H^2 g_H^2(1+\ell_H)^{16}$。将此界读到本层的小数据，零点没有一次项，真空数据 $(a_H,0)$ 上为零，故另有因子 $C(a_H^2+\|U\|_\infty^2)$。此处折叠表的模长至多 $C g_H\ell_H^2$，径向键角至多 $C g_H(1+\ell_H)^4$。于是逐站的二阶误差至多 $C_{a,b} a_H^4(1+\ell_H)^{24}$，按体积求和仍为 $o_H(1)|Q|$。这给 (2) 所写的实际两份作用差。这里没有对固定 $H$ 的边界条件下的真实总压强求二阶导数。
