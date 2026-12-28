# 一枚非磁三次槽的真实数值在取磁商后有确定首项

**原格研究推导，待复核。** 取 [Ga19](inversion.md) 的窗口、$s,t_0=t(s)$ 和 $A_{t,F}$。$E=E_{\rm m}\oplus E_{\rm x}$，$u\in E_{\rm x}$ 可以含非磁三次激发。扫过 $s$ 及后文所用的任意固定倍数 $L=\log(\mathrm e/d)$ 时，完整速度有[严格高于半阶的上界](../activation/slow.md)。$F$ 是任意有限互离磁首层点词，避开原点。$v_*=\lim f/a$ 是同一份[单枚活动](../sixshell/octave.md)的三次方向，$a=d^{\gamma+o(1)}$。按[有磁三层的单槽变分](../extended/modulo.md#结论)，取能分离磁三次层的固定一组磁词 $\mathcal B$，置
$$
 \begin{aligned}
   L_F(\beta)&=[\phi_\beta(0)F]_Q,\qquad
                       c(F)=L_F L_{\mathcal B}^{-1},\\
   c_t(F)&= A_{t,F}|_{E_{\rm m}}
              \left(A_{t,\mathcal B}|_{E_{\rm m}}\right)^{-1},
                 \qquad Z_{t,F}=A_{t,F}-c_t(F)A_{t,\mathcal B},\\
   I_F(u)&=\operatorname{Fp}\int_{\mathbb R^3}
                 [\phi_u(0) F\,\Phi_*(z)]_Q\,d^3 z .
 \end{aligned}
$$
有限部在原点删欧氏小球，$L_F$ 的自变量 $\beta\in E_{\rm m}$。磁层为空时省去对应矩阵。

## 结论

对所用的 $t$，有
$$
    \boxed{\qquad
             Z_{t,F}(u)=a\{I_F(u)-c(F)I_{\mathcal B}(u)\}
                                  +o(a)|u| .
             \qquad}                                               \tag{1}
$$
这是每份读数的值，原来[单槽 (3)](../extended/modulo.md#结论)控制的是相邻步的差。特别，若某条三次非磁正底轨道的分量在 $v_*$ 中不出现，则本轨道及每个三次非磁激发在 (1) 中的各读数都为 $o(a)$。由[单槽的商检测](../witness/injective.md)可选有限多项同时检测整个 $v_*$。

## 选与模板图正交的代表

仍取 [Ga16](matrix.md#由磁输入取一份图) 的 $D_s$ 和 $I_s\beta=(\beta,D_s\beta)$。令 $u_s=u+m_s$，$m_s\in E_{\rm m}$，使
$$
                         H_{t_0}(u_s,I_s\beta)=0
                                  \qquad(\beta\in E_{\rm m}).
$$
由于单位距的 [Gram](centre.md#结论) 趋于一，$m_s$ 存在唯一且
$$
                          |m_s|\le C_\epsilon d^{\gamma-\epsilon}|u|
$$
对所需的任意预定小 $\epsilon>0$ 成立。这用 (1) 的图高度估计以及[一枚非磁点的上盖](../activation/row.md#结论)对 Gram 交叉块的估计。

用 [Ga19 (1)](inversion.md#结论) 于 $u_s$，磁误差有固定正幂，$\epsilon$ 取得充分小以后有
$$
             A_{t_2,F}(u_s)= H_{t_0}(u_s,P_E\lambda_{3,s}F_B^\#)
                                             +o(a)|u| .
$$
$F_B^\#$ 的支撑在固定有界盒内，趋于 $F^\#$，即 $x\mapsto J_e x/|x|^2$，标号 $r\mapsto r/|x|^2$。在右边减去 $I_s P_{\rm m}\lambda_{3,s}F_B^\#$，由正交不改数值。于是[固定大支撑的准确三次行](general.md#固定大支撑仍用原单位)给
$$
   \lim a^{-1} A_{t_2,F}(u_s)
      =\left\langle u,\
          \mathscr I(F^\#)-\mathscr I\big(G_0(P_{\rm m}\lambda_3^0F^\#)\big)
          \right\rangle .                                         \tag{2}
$$
这里完全不须把 $F_B^\#$ 换成 $F^\#$ 的位置误差做到 $o(a)$，只须在投影后的同一个商中使用收敛几何。按[一份表上的速度](../extended/identity.md#大图与各片的求和)，同一标签在 $t_2$ 换成所问的 $t$ 时左端未除 $a$ 的误差是 $O(Ld^{\gamma+\eta})|u|=o(a)|u|$，可将 $u_s$ 的系数保持不变。

## 在物理表上反演一次

球面与平面[正点换图](../copy/euclidean.md)把原点与无穷远交换。对实对称三次点和带标号磁点，
$$
     \langle\beta,\lambda_3^0 F^\#\rangle=L_F(\beta),\qquad
                    \langle u,\mathscr I(F^\#)\rangle=I_F(u).
$$
第一式 $E_{\rm m}$ 中的标量初级可直接在无穷远读取，因为它与一切其它初级的后裔正交。第二式中若 $u$ 是三次激发，积荷不可能由 $v_*$ 与磁词补成真空，两边都是零。否则用同一归一的三次点，体积与 $\Phi_*$ 的尺度因子完全抵消。直径换算采用单位反演，故半径 $D$ 恰对应 $1/D$，没有留下对数常数。有限反射对称保持轨道和。各磁点只用普通可积性。

对 $\mathcal B$ 也用 (2)，由 $c_t(F)\to c(F)$，右侧所有 $G_0$ 项相消。左边在减去 $c_t(F)$ 倍对应值后于磁分量上逐格为零，故 $u_s$ 换回 $u$ 不付误差。这就得到 (1)。同一论证适用于任意有限族，也允许把 $t$ 移到上述窗口中用途所需的另一处。几何在固定的分离紧集变动时，用收敛子列作同样检验即可。
