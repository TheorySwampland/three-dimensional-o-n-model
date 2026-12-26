# 点组与热场磁通相位的同板合并

**研究推导，待复核。** 接[有号荷盒乘积](array.md)和[带荷热场恢复](recover.md)。本页的困难是盒壁权任意。不能先把无边界权的带荷一阶矩误差放进每个盒，再使用条件独立性。以下在保留外壁权时比较**成功历史上的积分**，只把失效部分按多盒递推支付。

## 有号乘积的相位版

沿用[有号乘积 (1)](array.md#结论)，在每个盒 $i$ 的积分内另乘
$$
          F_i^{\rm obs}=\exp i\big(T_N(f_i)+J_N(v_i)\big),
$$
用[真实加法中心与单位磁通](coalescence.md#结论)，$f_i$ 为实 Lipschitz，$v_i$ 为实 $C^2$，两者支撑留本盒内固定正余量，与点组及彼此可重叠。两份位置使用同一对测试。令 $L$ 是全部 $\|f_i\|_{\rm Lip}+\|v_i\|_{C^2}$ 的共同上界。结论是
$$
 \boxed{\quad
    \text{该有号和的模}
       \le C^m\big((1+L)\lambda^\zeta\big)^{|S|} e^{\|v\|^2/2},
                           \qquad \zeta=1/768 ,
    \quad}                                                         \tag{1}
$$
其中 $v$ 是原来的盒外实面源，系数差假设相应取 $C_0\lambda^\zeta$。$C$ 不依赖 $L$。这里指数可从 $1/1024$ 稍作提高，由于[原误差](holder.md#密度的逐点比较)至多 $C\ell_h^C(\lambda^{1/512}+\lambda^{1/320})$。稍后的[实指数版本](tilt.md)再用这份余量。若用任一固定有限组光滑读数的复值有界 Lipschitz 函数代替相位，函数模至多一，(1) 仍成立，只须将相应测试界乘函数的 Lipschitz 常数后求和。

## 从较早处检查真面

保留[同一终点](holder.md#使用同一正标记) $a_h\asymp\lambda^{1/32}$，改从 $h_0$ 起查[失效事件](array.md#各盒的失败事件)，其中 $a_{h_0}\asymp a_h^{1/4}$。预先留足扩大后的余量。在这些指定盒的[同时失效界 (2)](array.md#各盒的失败事件)中只把 $\ell_h$ 换成 $\ell_{h_0}$，所得每盒代价仍小于 $\lambda$ 的任意固定幂。这里把两份确定辅助树规范从一开始都做到 $h_0$，失效与成功始终检查同一拉回配置。在 $h$ 处停止时，每个 $h$ 块比只调到 $h$ 时多一份块常相位 $W_h$，对 $d_{>h}$ 无影响，在 $K_{h,A}$ 处是 $W_h$ 的酉共轭，终点键是相应的站旋转。对 $h_0<j\le h$，同一测距集合上的每枚未重选键，其两份相位差至多 $C\lambda/a_j$，见[短弦与树相位 (4)](motion.md#短弦与树相位)。求几何和有 $\|\Delta W_h\|_\infty\le C\lambda/a_h$，故[终点逐点比较](holder.md#密度的逐点比较)和[热读数的管外差估计](coalescence.md#终点耦合)保持原界。调整后共同紧支外扩至多 $C a_{h_0}$，在预留余地内。

单盒略去下标 $i$。设 $G$ 为从 $h_0$ 起成功的事件。在 $G$ 上，第 $k\ge h$ 层拉回真空具有一份**整个内盒**的共同小势
$$
                     |B_k|\le C g_k\ell_k^2.                       \tag{2}
$$
确实在 $h_0$ 上先由径向面和取 $|B_{h_0}|\le C a_{h_0}^{-1}g_{h_0}\ell_{h_0}^2$，它可很大。由[细层延拓 (3)](lifting.md#逐层的应用)，
$$
      \|B_k\|_\infty
          \le C a_k a_{h_0}^{-3/2}\ell_{h_0}^2+
                    C\sum_{r=h_0+1}^k5^{r-k}g_r\ell_r^2
          \le C'g_k\ell_k^2.
$$
所损物理边带 $O(a_{h_0})$ 足够小。这里没有在任意壁条件下假设一个共同小规范的概率估计。

## 保留任意非负壁权

记 $\varphi^\sigma,b^\sigma$ 为[条件差 (5)](array.md#先在各盒内相减)所用的局部密度和失败部分，此处失败从 $h_0$ 起算。取任意有界非负壁权 $Y$，设
$$
 I_\sigma(P)=\mathbb E_0[Y\varphi^\sigma P],\qquad
                  U_\sigma=I_\sigma(1),\qquad B_\sigma=I_\sigma(\mathbf1_{G^c}).
$$
$P$ 读到原带荷数据时须加回确定键及整数面。下文所有估计对 $Y$ 一致。在 $G$ 上有
$$
 \begin{aligned}
    I_\sigma\big(\mathbf1_G
       |T_N(f)-c_{h,N}(f)-S_h^{A_\sigma}(f)|\big)
                              &\le C L a_h^{1/10} U_\sigma ,\\
    I_\sigma\big(\mathbf1_G
       |J_N(v_i)-b_\sigma(v_i)-J_h^*(v_i)|\big)
                              &\le C L a_h^{1/2}\ell_h^2 U_\sigma .
 \end{aligned}                                                      \tag{3}
$$
第一行用[带荷恢复](recover.md)。逐层说明它在此处的量词。对 $j\ge h$，$G$ 给出所需的全好事件，且由 (2) 有共同小实势。故该页的管内绝对值和管外确定性抵消逐表成立。管外条件涨落式 (6) 的证明只在正标记中逐次舍去正限制；保留 $Y$ 后，在退到 $j+1$ 以前固定父子两层读数，实际一步及其外区平移未改。末端总质量用同一壁权的反向保留历史压到 $C U_\sigma$。故每层的误差是原界乘 $U_\sigma$，不出现 $Y$ 的上确界。求和时只取 $G$ 内的误差，最细截断在 $G$ 内无作用。

第二行用[逐级闭面读数 (2)](../convex/source.md#闭面上的逐级读数)，乘单位换算 $c_e$；$b_\sigma$ 读本盒确定面，$J_h^*$ 按该页的平移采样点读取终点真面。在最细层若用对偶键的线平均，相对面心采样只差 $C L\epsilon^2$ 的测试，乘真面绝对值在 $G$ 内至多给 $CL\epsilon^{1/2}\ell_N^2$，确定面另用[真面点界](../convex/pole.md#紧支的确定场)。由此得 (3)。

在第 $h$ 层取[同一正标记](holder.md#使用同一正标记)的终点测度 $\Psi_\sigma(Y)$，以 $Y$ 作壁权。令 $\mu_\sigma$ 为 $I_\sigma$ 限制在 $G$ 后的同一终点边缘。则以正测度序有
$$
     \mu_\sigma\le e^{C\eta_h}\Psi_\sigma(Y),\qquad
     \Psi_\sigma(Y)(1)\le e^{C\eta_h}U_\sigma,\qquad
     \mu_\sigma(1)=U_\sigma-B_\sigma .
$$
第一式只舍去成功历史中的限制，第二式用正标记下界，不要求反向保留的历史也在 $G$。因而总变差
$$
        \|\mu_\sigma-\Psi_\sigma(Y)\|_{\rm TV}
                        \le C\eta_h U_\sigma+B_\sigma .              \tag{4}
$$
例如先把二者都与第一式右侧相减，正差只看质量。这样可以在两侧留下任意模至多一的终点读数。

## 条件相位差

将 $I_\sigma(F_i^{\rm obs})$ 换成 $\Psi_\sigma(Y)$ 上以 (3) 两个终点读数构成的相位。由 (3)–(4) 误差至多
$$
            C(\eta_h+L a_h^{1/10})U_\sigma+C B_\sigma.
$$
两份 $\Psi_\sigma(Y)$ 的对数密度差和原[条件差](array.md#先在各盒内相减)相同到开头说明的精度。在同一份好终点数据上，两个相位的差至多
$$
        C L\left[
           \ell_h^C(a_h^{1/2}+a_h^{-2}\lambda/a_h)
                                 +\lambda(1+|\log\lambda|)\right].
$$
热读数用[同一数据上的管内外估计 (5)](coalescence.md#终点耦合)，只需 $G_h(C)$ 的曲率及标量界；(2) 的共同实势仅在 (3) 的验证中需要。磁通读数只差确定项。代入 $a_h\asymp\lambda^{1/32}$，所得差不超过 $C L\lambda^\zeta$。

合并并对任意非负 $Y$ 取壁条件，实虚部分别取符号，给出
$$
   \left|
    \overline{\varphi^1 F_{i,1}^{\rm obs}}
             -\overline{\varphi^2 F_{i,2}^{\rm obs}}\right|
       \le C(1+L)\lambda^\zeta
               (\overline{\varphi^1}+\overline{\varphi^2})
                    +C(\overline{b^1}+\overline{b^2}) .
$$
此处相位已在拉回表达中加回各自确定场。现在按[有号乘积末段](array.md#先在各盒内相减)作盒内条件积分及绝对值展开。未作差的盒直接用相位模一。指定失效盒按 (2) 型多盒界每枚支付 $e^{-c\ell_{h_0}^3}$，得 (1)。
