# 一份联合势可接到所有晚期访问的两类内点

**原格研究推导，待复核。** C200 取 [C137](hull.md#时间权) 的整段 $J$、实参照和两种峰，$m_i$ 为格距及段端的较小余量，$w_i$ 为全轴速度包络，$s_i$ 只计段端。假定 W 失败。先固定 $\eta>0$ 的速度余量及 $N<\beta<\rho$，$\rho=2\gamma$。把 C137 的小代数时间幂写为 $\delta_0$，可在本页的几何余量以后取足够小。

## 结论

有一列共同的实数 $E_i$，某固定 $\delta>0,\ \theta>0$，使对任意小的预定 $\epsilon>0$，在足够小固定邻域内全部晚期访问满足
$$
 \boxed{\begin{aligned}
 &\text{第一种内点}\qquad
       \Delta E_i\ge c w_i^2-C_\epsilon r_i^{2\rho-\epsilon},\quad
       |E_i|+|E_{i+1}|\le C_\epsilon(w_i+r_i^{\rho-\epsilon})^{1+\theta},\\
 &\text{第二种内点}\qquad
       \Delta E_i\ge c w_i^2-C a_i^{2+\delta}w_i-\mathrm{tail}_i,\quad
       |E_i|+|E_{i+1}|\le C(w_i+a_i^2)^{1+\theta}.
 \end{aligned}}                                                     \tag{1}
$$
$a_i=|e_i|=r_i^{\gamma+o(1)}$ 在第二种内点。实际取 $\epsilon$ 在 $\rho-\beta$ 以后足够小，固定 $\delta,\theta$，最后才取 $\delta_0$。非内点的两端满足 $|E_i|+|E_{i+1}|\le C r_i^{c_1}$，$c_1>0$ 可与 $\delta_0$ 无关。

## 定义势与第二种内点的两种速度

凡 $m_j\ge(C_0/2)r_j^{-\delta_0}$，先用共同的基准势
$$
             E_j^0=\ell^{-1}U_\ell(x_j^\sharp)
                    -\tfrac12\langle\bar e_j,D_j\bar e_j\rangle
                     -\tfrac13\mathcal T_j(\bar e_j,\bar e_j,\bar e_j).
$$
$U_\ell$ 为 [C197](tilt.md#原函数用相同步长的配对) 的原函数，$\bar e$ 为 [C141](smooth.md#结论) 的真实插值。其余点置 $E_j^0=0$。在**每个第二种内点及其右邻**用 [C198](relative.md#结论) 的 $\mathcal E_j^+$ 定义 $E_j$，其余仍为 $E_j^0$。$\mathcal E^+$ 的定义只用 $\bar e$、实际表及其固定的连续函数，重叠选择相同。确保 [C195](constant.md#结论) 的读数始终用同一批固定解析运算和按 $h$ 决定的同一截断。它与用于验证其精度的某一次实际起层分开。

在一列第二种内点取 $d=r_i$。先考虑 $w_i=o(a_i^2)$。若还沿每一对数段一致低速，则 (1) 由 C198。实际上只需在中心的上述小量，说明较远处可能只有 $w_j\le C d^{\gamma+\eta}$ 时需要补的各处。

* [C199](every.md#结论) 给 $h$ 的位置、导数及非中性表的全部所需估计，已包括有界时移的非低速列。C184、C196 最后取真实一步以及 C197 的步内微分均只需该步速度，按包络的邻步可比。$D_i e_i=O(a_i^2)$ 仍由 C135、C168。
* 用 C179 延长该中心的 $e_i$，沿对数段的真实矩阵变化至多 $C\mathscr L d^{\gamma+\eta}$，$\mathscr L=\log(\mathrm e/d)$。其对 $e_i$ 的作用只多 $O(d^{2\gamma+\eta-o(1)})$。故 [C179 (1)](particular.md#一份可向两端延长的三次输入) 保留。C180–181 所有在固定样本处的冻结只用邻步速度。长接触链的冻结时，误差另乘一份 $a_i$，故较远的速度上界亦已足够。由此 C193 的异荷步骤在该中心仍成立。C191 的保留时刻误差改为 $C e^{C m} d^{\gamma+\eta}$，将保留长度 $m$ 的对数比例先取小，尾仍可用 C199。C195 的固定聚合公式都只要求正幂冻结，(2) 的对数段输入用刚证的 C179。
* [C190](window.md#结论) 的两端比较及 [C192](match.md#结论) 只须分别保留一个固定正幂。具体地，C190 (2) 原样成立。其 (4) 中对称磁层第二槽在相邻报告间的差，使用 [C151](magnetic.md#同一字母的远处配对) 同一组外测，(2) 中相邻字母律的上盖改为 $(1+R)^C d^{\gamma+\eta/2}$，由 E211 及实际柱步上盖即可。外测影像和无限端统一比较中的实际表速度均用 $C d^{\gamma+\eta}$。取辅助尺度幂 $\alpha_0$ 足够小，所需层 $h\le H$，最终损失 $d^{-(H+C)\alpha_0}$ 后仍有一个固定正幂。其余层及交叉换算只用 Ac14、Ac15。故 C190 (1)–(2a) 保留。若只要 [C197 (3)](tilt.md#求一次导数相容式) 及 C192 末节的交织，直接将 [C188 (1)](twopoint.md#结论) 的实零次式
  $K_z(0)D R_z(0)=e^{-\ell D_F(z)}K_z(0)$
  代入 C190 (1)，即得相应精度。因为 $\widetilde F$ 有二阶连续上盖且 $x^\sharp-z=O(d^{1-o(1)})$。对 C192 的相邻 $J_s F$ 同样用上面的正幂版本。如此不必对远处的 C153 求近二次精度。

因此 C198 在这种中心仍给 (1) 第二行，$|E_i|+|E_{i+1}|\lesssim a_i^{2+\delta'}$，$\delta'>0$。可取 $2\theta<\delta'$。

若 $w_i\gtrsim a_i^2$，只用 [C136 (7)](joint.md#按实际幅度归一)、C141 和 C199。记 $a=a_i,\ w=w_i$，$Y_{\rm m}$ 按 [C196](second.md#零步的作用) 的**定义**取值。C199、[C195 的系数上盖](constant.md#费用和余项)及 $\|A_{\rm x}\|\le C a$ 给
$$
        |Y_{\rm m}|\le C_\epsilon a^{2-\epsilon},\qquad
        |Y_{\rm m}'|\le C_\epsilon a^{1-\epsilon}w+\mathrm{tail}_i .
$$
此处的第一式可加强为 $C a^2$。事实上 C195 (1) 需要的 $m=O(a^2)$ 来自 C131 的零步，已在本窗口成立。$e_i$ 对数延长到 $s$ 至多变 $O(d^{\gamma+\eta-o(1)}+a^{2-o(1)})$，由 C135 及准确换算，故 C195 (2) 仍有某个严格超一次的 $\sigma$。两批常数的冻结原已允许此速度。C191 的精度如上。用 [C196 (2)–(4)](second.md#滤波时保持全部三次递推) 的零步即可得 $\mu(t_i)=m+O_\star$，这里只需 C196 (2) 的固定步递推，误差 $O(w a)$ 仍严格高于二次。**不需要**在此情形对整个磁力使用 C193。

于是 $\widehat x-x^\sharp=O(a^2)$，$\Delta(\widehat x-x^\sharp)=o(w)+\mathrm{tail}_i$。$D\widetilde F=o(1)$，故在步内 $\widetilde F(\widehat x)=f(x_i^\sharp)+o(w)$。$\mathcal G_\ell\to\mathcal J^{-\mathsf T}\mathcal J^{-1}$，由[原函数积分估计](curl.md#结论)，
$$
     \ell^{-1}\Delta U_\ell(\widehat x)=
       \ell\left\langle V_{\rm m}-\tfrac12\mathcal T_{\rm m}(e_i,e_i),
                                                     V_{\rm m}\right\rangle
                                             +o(w^2)+\mathrm{tail}_i .
$$
这里 $\mathcal T_{\rm m}=P_{\rm m}\mathcal T_i$，用了 $a^2=O(w)$。对非磁势按 [C184](energy.md#用速度项补偿所有未控的输出幂) 的同一证明，改为 $D e_i=O(w)$，壳输出幂的两个输入误差为 $O(a w)$，$\Delta V=o(w)$。$D h=O(w+a^{2-\epsilon})$，击中 $D h$ 的 Codazzi 余项至多 $C a(w+a^{2-\epsilon}) w=o(w^2)$，其余误差亦可按 $o(w^2)$。因此二次耦合仍相消，增量为 $\ell|V_i|^2+o(w^2)+\mathrm{tail}_i$。非磁势的高度至多 $C_\epsilon(a w+a^{3-\epsilon})$，磁势用原函数上盖。得 (1) 所需的高度。两种速度的结论用最坏子列合并，如相对 $a_i^2$ 既无固定正下界亦非小量，可以先取其一子列。

## 跨过两类内点

基准势在第一种内点满足 (1) 首行。直接重复 [C136 的粗计算](joint.md#先用上盖)，因 $\mathcal G_\ell$ 的零次取同一值且 $\widetilde F=f+o(|f|)$，原函数误差只需 $o(|f|)$。$\bar e_i$ 的两端近似按 C141 的位置精度足够，三点张量有界且导数 $O(w_i)$，故仅另加 $O_\epsilon(r_i^{2\rho-\epsilon})+o(w_i^2)$。高度用 $|U_\ell|\le C|f|^{1+\delta'}$ 以及 $|\bar e|\le C_\epsilon r_i^{\gamma-\epsilon}$。

对任一端点 $j$ 被换成 $\mathcal E_j^+$ 的位置，用相邻第二种点及 C199，取 $a\asymp |e_j|$，有
$$
   |E_j-E_j^0|\le C_{\epsilon'}\big(
          a^{2-\epsilon'}w_j+a^{4-2\epsilon'}\big)
                                +|\mathrm{tail}_j| .
$$
确实磁位置移动 $O(a^2)$，沿短线段 $|\widetilde F|\le C(w_j+a^2)$，用一形式上盖即可。非磁位置移动 $|h-\bar e|\le C_{\epsilon'}a^{2-\epsilon'}$，先与 $D\bar e=O(w_j+a^2)$ 配一次，再付移量平方。倾斜项同阶。相邻时间权 $r$ 可比且 $a=r^{\gamma+o(1)}$，固定 $\epsilon'$ 充分小，Young 不等式可将此总费用压到任意指定小倍 $w_i^2$ 加 $C_\epsilon r_i^{2\rho-\epsilon}$。故第一种增量保留正下盖，边界项无需单独求和。非内点若遇到定义势的门槛，用 $w_i\le r_i^{\gamma+\eta}$ 和相邻 $r$ 可比即给所述绝对值上盖。
