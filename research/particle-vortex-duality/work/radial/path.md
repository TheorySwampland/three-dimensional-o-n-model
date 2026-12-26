# 用两条分离的实磁通管检验单极点对

**研究推导，待复核。** 本页把物理尺度的问题化成分离正配分的归一化比较。采用[原 GG 联合极限](../current/unique.md)和[正 Poisson 角场](../lattice/phase.md)。固定普通有隙配平点。记 $c_e=e/(2\pi)$，$G=(-\Delta)^{-1}$，$u_q=-\nabla Gq$，$\Pi$ 为无散投影，均取三维欧氏变量。记 $\vartheta$ 为时间零的反射。

## 同一条路的两种读法

取互异的 $X,Y$，$q=\delta_X-\delta_Y$，由 $X$ 向 $Y$ 的有向直线段记为 $\Gamma$。按起点减终点取散度。选一份非负径向 $C_c^\infty$ 单位积分密度 $\eta$，支在单位球内，$\eta_\rho(x)=\rho^{-3}\eta(x/\rho)$。取
$$
                s_\rho=\eta_\rho*\Gamma,\qquad
                q_\rho=\operatorname{div}s_\rho=\eta_\rho*q,\qquad
                v_\rho=-s_\rho/c_e^2 .                              \tag{1}
$$
$\Gamma$ 按向量值弧长测度使用。允许只取 $\rho=d5^{-l}$。

令 $M(q)$ 为[真实乘法定标的点对](../current/unique.md#结论)，$S(q)>0$ 表其真空值。当线段完全位于正时间半空间，定义两份由真实反射空间读取的正侧向量
$$
          \Psi(q)=\frac{[M(q)]}{S(q)},\qquad
          \Phi_\rho(q)=\frac{[e^{J(v_\rho)}]}
                                     {\mathbb E_0 e^{J(v_\rho)}} . \tag{2}
$$
实指数按开板读取，$\Phi_\rho(q)$ 属于磁通真空空间 $\mathcal V$。确实固定 $\rho$ 后测试二阶可积，先用热磁联合基本词再用[真空空间相等](wick.md#真空和楔)。对不在开时间板中的中性表也可按正积分取真空值。

令 $r$ 为第二份中性点对，使用另一条直线段；两条线段有严格正的距离。第一条可取精确点对或 (1) 的实管，第二条亦然。用 $\sigma,\sigma'$ 表两种选择，各自为 $\mathrm p$ 或 $\rho$。定义
$$
 \begin{aligned}
       W_{\mathrm p}(q)&=V(X)\overline{V(Y)},&
       W_\rho(q)&=e^{\,i B(s_\rho/c_e^2)},\\
       C_{\sigma,\sigma'}(q,r)&=
            \frac{\mathbb E_{\rm vor}\, W_\sigma(q) W_{\sigma'}(r)}
                 {\mathbb E_{\rm vor}\,W_\sigma(q)
                               \ \mathbb E_{\rm vor}\, W_{\sigma'}(r)} .
 \end{aligned}                                                       \tag{3}
$$
点符号按核位置取值，即用[联合公式 (1)](../lattice/phase.md#结论)而非未涂抹的普通随机变量。所有量严格正，点对各自的位置常数在比中消去。取 $q_{\mathrm p}=q$，则两份真实读数的相应比为
$$
          \boxed{\quad
          \exp[-c_e^{-2}\langle q_\sigma,G r_{\sigma'}\rangle]\,
                                     C_{\sigma,\sigma'}(q,r).
          \quad}                                                     \tag{4}
$$
确实两条点对时是[逐点律](../current/unique.md#结论)。一条为实管时，用[两侧换算 (7)](boundary.md#两侧恰好配方)，新增项为 $(u_q,v_\rho)=-c_e^{-2}\langle q,G r_\rho\rangle$。两条均为实管时，$c_e^2(v_\rho,\Pi v'_\rho)=-c_e^{-2}\langle q_\rho,G r_\rho\rangle$，用两支撑互离及 $\Pi=1+\nabla G\operatorname{div}$。指数均有确定的同一极限。

## 配分比的判据

考虑以下两种检验，只有直线段，允许 $\rho$ 序列依赖固定几何。

* 两条线段取同一长度、相向平行，第二条由第一条反向后沿垂直方向平移一个正距离。要求
  $$
            C_{\rho,\rho}(q,r)\longrightarrow C_{\mathrm p,\mathrm p}(q,r).
                                                                    \tag{5}
  $$
  对同一配置及其转动，要有共同的趋零列。
* 一条线段位于严格正时间，另一条为镜像并取反号。即 $r=-\vartheta_* q$。在正测度的 $(X,Y)$ 上要求
  $$
           C_{\rho,\rho}(q,r),\ C_{\rho,\mathrm p}(q,r)
                              \longrightarrow C_{\mathrm p,\mathrm p}(q,r).
                                                                    \tag{6}
  $$

这两项足以推出全部整数点荷的分离旋转，以及与热磁源的联合旋转，含接触和其它齐次质量。以下证明化归。

先看 (5)。无荷磁通及 $B$ 已有全旋转，(1) 随之精确转动，故 $C_{\mathrm p,\mathrm p}$ 对所有这些配置共同旋转不变。写 $\mathscr H(q)=\mathbb E_{\rm vor}W_{\mathrm p}(q)>0$，$p=\Delta_1$，$c_*=\exp(-F_{(1,-1)}(0,e_1))$。取与线段垂直的单位方向 $n$，按[分组合并 (7)](../lattice/fusion.md#分组的合并律)及[余因子在抵消处的连续性](../current/unique.md#结论)，有
$$
       \lim_{\delta\downarrow0}
          \delta^{4p} C_{\mathrm p,\mathrm p}
                              (q,-\tau_{\delta n} q)
                    =c_*^2/\mathscr H(q)^2 .                       \tag{7}
$$
分子在两个中心分别为一对抵消点，外表为空。分母两项由平移与反荷为相同的正实数。故 $\mathscr H(q)$ 全旋转，补回 Coulomb 项即得真实 $S(q)$ 全旋转。这里须先取固定 $\delta>0$ 再送管宽，没有要求趋零速率或单管归一化的旋转极限。

再看 (6)。由 (4) 即有 $\Phi_\rho(q)\to\Psi(q)$ 于真实反射范数。这是展开差的反射平方，磁通在真实侧按轴向量反射，故反号恰如所写。于是[中性点对的投影条件](sector.md#一对中性点的投影条件)给 $\mathcal H_0=\mathcal V$。用同页的[零荷到一荷](sector.md#结论)和[同阶探针与质量传递](decoration.md#结论)即得全部所述旋转。

还可只证明 (5) 的一般分离版本，允许任意有限条互离线段并各自除去真空均值。这时逐对加入 (7) 确定的分母即可得到任意中性单位点表的旋转。一般位置可以按任意指定的正负配对连成互离线段，例外位置由连续性恢复。此路不要求混合的 (6)，单独并未给出中性空间的等式。
