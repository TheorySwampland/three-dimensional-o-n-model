# 把真二荷远端换成两枚分开的磁腿

**研究推导，待复核。** 取[两臂记录](barycenter.md)的三维临界自由 XY 及 $x,h,s,p,Z,d\alpha$。$s$ 为一枚联合纪录，$1\le h\le c_1s$，$c_1$ 充分小。给定支持在 $cs\le|v-x|\le Cs$ 且点权至多 $Cs^{-3}$ 的概率窗 $\pi$。以 $u,w$ 记两枚在扩大环带
$$
           \mathcal A=\{a:(c/2)s\le |a-x|\le 2Cs\}
$$
内独立均匀的普通端。给定前缀事件 $E$，定义
$$
 \begin{aligned}
    I(E)&=\frac1{b_s^2}\operatorname{av}_{v\sim\pi}
                           \int_E C^p(Z-2v)\,d\alpha,\\
    J(E)&=\frac1{a_s b_s}\operatorname{av}_{u,w}
                           \int_E C^p(Z-u-w)\,d\alpha.
 \end{aligned}
$$
存在固定 $\kappa>0$ 满足
$$
                      \boxed{\quad I(E)\lesssim J(E)^\kappa .\quad} \tag{1}
$$
事件允许观察两条臂的全部已读部分，不观察配偶。$\pi$ 可以支在原环带的一个固定比例小盒。扩大环带的 $u,w$ 还可要求两者相距至少 $c_2 s$，其中 $c_2>0$ 是适当小的固定常数，此时平均只限于这些位置对。

## 弱腿只取局部均值

用有限多个小立方胞覆盖 $\pi$ 的支撑，每胞包含在一座直径为小固定倍 $s$ 的立方盒 $D\subset\mathcal A$ 的中央四分之一内。取足够小的倍数，使 $D$ 周围足够大固定倍的立方盒在余图中完整，且 $Z$ 均在以外。记
$$
 \begin{aligned}
       U(u,w)&=C^p(Z-u-w),\qquad K_v=U(v,v),\\
       A_v&=G^p(Z_1,v),\qquad A=\operatorname{av}_{v\in D} A_v,\\
       H_w(v)&=C^p(2v-Z_1-w).
 \end{aligned}
$$
所有这些量都在同一份 $p$ 上读。$A=0$ 时 $K_v=0$，以下略去。由[完整小盒的平均值下界 (2)](../../non-gaussianity/interior/trial.md#一条相反方向的平均值不等式)及[弱腿的格胞相对矩 (1)](../../non-gaussianity/interiorbox/envelope.md#任意阶相对矩的全尺度平滑版)，有
$$
           \min_{v\in D} A_v\gtrsim A,\qquad
           \operatorname{av}_{v,w\in D} H_w(v)\lesssim b_s A .      \tag{2}
$$
第一式只用 $G^p(v,w)\gtrsim G(v,w)$ 于 $D$ 内及同盒行和界。第二式用该处首行的 $p=1$ 矩，求和时 $w$ 是普通桥的终点，$v$ 是时间标点；$Z_1$ 上的外腿因子两侧相同。因 $D$ 的边长为固定比例 $s$，所有二荷包络的费用可由 $b_s$ 控制。

给定 $L\ge2$，在 $D$ 中放弃
$$
         A_v>L A\quad\text{或}\quad
                 \sum_{w\in D} H_w(v)>L|D| b_s A
$$
的位置。这样的 $v$ 至多 $C s^3/L$，允许依赖整份前缀。由[前缀后自选稀疏集 (1)](shade.md)，其在 $I(E)$ 的总贡献至多 $C L^{-\eta}$。

## 保留前缀的换腿

现固定一枚未放弃的中央位置 $v$。在 $D$ 内取一座固定小比例盒抽 $u$，其位置统一远离中央四分之一。先设 $s\ge C_3 L$，$C_3$ 固定充分大。另取
$$
          \mathcal W_v=\{w:\epsilon s/(2L)\le|w-v|\le\epsilon s/L\}
                                \subset D
$$
其中 $\epsilon>0$ 足够小且固定。对 $w\in\mathcal W_v$，$|u-w|\gtrsim s$。由[带锚点的裂腿三角](../pole/split.md#裂腿三角和短段)或[普通双流交换](../../large-charge/dipole.md#输入和交换)
$$
 \begin{aligned}
 C^p(Z_1+w-u-v)
   &\ge A_u G^p(w,v)-A_vG^p(w,u)\\
   &\ge 2A_vG^p(w,u)+c L A a_s .
 \end{aligned}
$$
这里 $G^p(w,v)\gtrsim (L/\epsilon)a_s$ 由完整盒及[轴向比较](../../continuity/prediction.md#逐点的尺度比较)取得，$\epsilon$ 先选再定 $C_3$。

令 $\mu^p_{Z;u,w}$ 为给定余图上两臂的测度，质量 $U(u,w)$，$T_v$ 是两条路合计的实际时间。由[两团近标 (4)](../exact.md#直接标记通往指定负腿的一条路)的同一次切口及差向交换，
$$
 \begin{aligned}
 K_v C^p(Z_1+w-u-v)
   &\le A_v C^p(Z+w-u-2v)+H_w(v) U(u,v),\\
 C^p(Z+w-u-2v)&\le K_v G^p(w,u)
                        +C\int T_v\,d\mu^p_{Z;u,w}.
 \end{aligned}
$$
第二行对 $w$ 的配偶分类，若接到 $u$ 用真实分组，否则将两条接在 $v$ 的路拼合。按实际时间，连接的两份停留恰对应一枚标记；$v$ 处点振幅为一，故无需改变任何弱端因子。合并有
$$
    K_v\lesssim a_s^{-1}\int T_v\,d\mu^p_{Z;u,w}
                       +\frac{H_w(v)}{L A a_s}U(u,v).              \tag{3}
$$
若 $s<C_3 L$，不必取 $w$，直接用[同一三角](../pole/split.md#裂腿三角和短段)得 $K_v A_u\le 2 A_v U(u,v)$，故 $K_v\lesssim L U(u,v)$。因 $a_s/b_s\lesssim s\lesssim L$，此项给 $I(E)$ 的费用至多 $C L^2 J(E)$。若 $s$ 小到上述小盒无法选取，可直接按[有限格步换位](../../embedding/energy.md#有界电荷的局部换位)在未动的扩大环带内移动一腿，常数统一。

## 先求和再去掉事件

对 (3) 按 $w\in\mathcal W_v$ 平均，$|\mathcal W_v|\gtrsim s^3 L^{-3}$。第二项按未放弃条件至多 $C L^3 (b_s/a_s)U(u,v)$。对 $u,v$ 的规定范围及 $d\alpha$ 的 $E$ 部分求平均即可。所以目前
$$
 I(E)\lesssim L^{-\eta}+L^3 J(E)
       +\frac{L^3}{a_s b_s^2 s^3}
                \operatorname{av}_{u,w}
                   \int_E\!\int T_{\mathcal A}\,d\mu^p_{Z;u,w}\,d\alpha .
                                                                    \tag{4}
$$
末项已将 $u,w$ 的范围扩大到整个所需的分离区域，再撤去 $v$ 的所有限制。只需在这部分保留 $|u-w|\ge c_2 s$。

写 $\Gamma_s=s^3 b_s$。有
$$
        \operatorname{av}_{u,w}\int\!\!\int
                  T_{\mathcal A}^2\,d\mu^p_{Z;u,w}\,d\alpha
                                \lesssim a_s b_s\Gamma_s^2 .       \tag{5}
$$
实际上恢复前缀，得到从 $x$ 到 $u,w$ 的同图两臂，即把 $u\to w$ 的普通桥在 $x$ 处作一枚真时间标记。总质量至多 $C a_s b_s$。按[标记附近的格胞分割](../axis/inner.md#内部标记迟返仅支付小半径的二荷包络)再取充分大的偶数 $n$ 枚标记。

当这 $n$ 枚与两外端彼此均相隔至少 $l$，$l$ 不超过小固定倍 $s$，它们又均距 $x$ 至少 $cs/2$。全桥切开 $n+1$ 次，$x$ 在切口序列中的次序任意。按[不同距离的局部荷表 (3)](../axis/cell.md#不同距离的局部荷表)，代价至多
$$
        C_n b_s a_l B_l^n
             \lesssim_n a_s b_s^{n+1}(s/l)^{3+n\rho}.
$$
[分格递推](../drift/visits.md#从格胞返回磁矩)中把两端作为额外固定点，取 $n(3-\rho)>6$，得 $n$ 次矩至多 $C_n a_s b_s\Gamma_s^n$。末端的固定点在整个放大环带内，底层时间各至多一。与总质量插值得 (5)。

末项先用 Cauchy，由 (5) 及 $J(E)$ 的定义得
$$
               I(E)\lesssim L^{-\eta}
                          +L^3\big(J(E)+\sqrt{J(E)}\big) .
$$
取 $L=\max(2,J(E)^{-1/12})$，$J(E)=0$ 时送 $L\to\infty$。$J(E)\lesssim1$ 由前缀恢复，故得 (1)。

结合[真中介混合 (1)](barycenter.md)，对任意前缀事件有
$$
                  \frac{\mu_R(E)}{M_R}
                         \lesssim\left(\sum_s\lambda_s J_s(E)\right)^\kappa
                                                +\mathcal D ,
$$
其中 $J_s$ 为本页的 $J$。即使中介本身是同点双荷，右边的两枚磁端可以分开放在同一宏观环带上。
