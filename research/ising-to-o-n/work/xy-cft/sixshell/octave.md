# 同一份标记在正比例对数区间的体积归一不变

**原格研究推导，待复核。** 接[纯三次系数 (1)](seed.md#一枚的系数)及[固定磁网格的积分 (1)](../gas/probe.md#结论)，后者只用 $G=1$。沿用同一层、同一份低权指标 $E_p$ 和 $Z_p=|z_p|$，$R\asymp d^{-\alpha}$ 仍为原来选定的宽度。各个 $s$ 仍在这同一份字母格上计长。令
$$
 f_s=f_s(Z_0),\qquad a_s=|f_s|,\qquad
 g_s=f_s(\mathbf1_{E_0}),\qquad a=a_R,\quad v=\lim f_R/a ,
$$
两组 [Z86](cubic.md#结论) 的系数均用共同的末壁行定标。

## 结论

可取某个 $\sigma>0$，使
$$
 \boxed{\quad
     \sup_{|\log(s/R)|\le\sigma L}
           (|f_s/a-v|+|g_s/a-v|)\longrightarrow0 .
         \quad}                                                     \tag{1}
$$
在此段上一致有
$$
 \begin{aligned}
       m_{cs}\left(s^3U\mathbf1_{E_0}-W_3(t(s))g_s/a\right)
                                     &\le C_c d^{\lambda_0},\\
       \left|g_s/a-T_3(t(r),\log(s/r))g_r/a\right|
                                     &\le C d^{\lambda_0}.
 \end{aligned}                                                       \tag{2}
$$
这里 $\lambda_0>0$，$r$ 在同一段，$c$ 可预定任意固定有限名单。可在 $f_s$ 上用相同的第二行。用了[同一反例峰的慢速窗口](../activation/slow.md#结论)，没有用 $L\|M_3\|$ 的上盖。

## 共同参数

在 [Ga7](../gas/filter.md) 把其外圈幂 $s$ 暂写作 $s_*$，以免同本页的宽度混淆。先给足 [Ga8](../gas/source.md#结论) 和 [C111](../closure/calibrate.md#假设与结论) 所需的 $H,J_*$。选 $\alpha$ 使
$$
 \alpha_-=\alpha/2,\quad
 \alpha_+=3\alpha/2<\min(s_*/40,1/200).
$$
轴上应见正底的时刻按 [C110](../closure/floor.md#结论) 留出余量。设 $\Delta$ 为 Z86 所用能隙，预取
$$
    \kappa_-=\alpha_-\Delta/100,\qquad
    0<y<\min(\alpha_-/20,\kappa_-/1000),\qquad
                  0<\sigma<y/100 .
$$
以后只用 $\alpha'=\log s/\log(1/d)\in[\alpha-2\sigma,\alpha+2\sigma]$。Z86 的 $h_0$ 按 $\alpha_-$ 取，末壁行截止 $D$、起始两只小壁的幂、各项幂精度均按 $\kappa_-$ 共同选取，$6\alpha_+ +10\kappa_-+\varepsilon<1/9$。若使用 Z86 的再外放，末壁的幂对每份 $\alpha'$ 取 $2\alpha'$ 即可。最远读数仍是同一张表，起壁到该处的总长度始终只需固定倍数 $L$。

在[两处镜像的统一范围](../gas/mirror.md#结论)取
$$
 \alpha_0=\alpha+3y/2+2\sigma,\quad
 \alpha_1=\alpha+19y/10-2\sigma,\quad
 \alpha_2=\alpha+11y/5+2\sigma .
$$
于是 $\alpha_0<\alpha_1<\alpha_2<s_*/3$，涵盖所有 $\alpha'$ 在 Ga7 中的内支撑和乘权范围。$\omega$ 按该间隙及 $y/5$ 取小，活动的 $\xi$ 最后按以上各式、[实际一枚的概率](../closure/monomer.md#单个位置的真实概率)及 Z86 共同取小。对每个三次正底轨道取同一份满足[对称正环要求](apex.md#同一份反演对称几何)的 $K,F$，每轨道自行固定，不随 $\alpha'$ 改变。$F$ 的真空期望按上述共同 $y,H$ 取小，含所加的正下界。允许按固定精度另选网格，低权指标本身不读该选择。

因此这段中任一列 $s$ 都可直接使用 Ga7–8 及 Z86–87。原证明中的整数步数按 $y$ 给定，起壁余量和尾和中的严格幂有共同正下界。高带、定标和终点行均保持不动。由[同一行的准确换算](cubic.md#三只计费壁和同一份高带)和整段磁交叉块的上盖 $d^{\gamma-o(1)}$，在从 $r$ 到 $s$ 的换算中，忽略磁输入的代价至多 $C r^3d^{1/9}d^{\gamma-o(1)}/a$，因三次层的尺度幂已消掉。故 (2) 第二行与 $f$ 的同式成立。第一行照 [Z94](seed.md#一枚的系数)的磁项消去证明即可。可取 $\lambda_0=\kappa_-/4$。

## 在同一层移动整组环带

按[正向坐标 (3)](reflect.md#对数段内的两个分母)，
$$
                 r_O^+(t(s))=r_O^+(t(R))+o(a)
$$
对每轨道均成立。在 $R$ 处选一条 $P_Ov\ne0$ 的轨道，Ga8 (3) 给其右边至少为正定数乘 $a$。在 $s$ 用 Ga8 (1) 得 $a_s\gtrsim a$。若 $a_s/a$ 无界，取子列使其趋于无穷，$f_s/a_s\to v'$。用 [Z87](activity.md#在单个时刻取高度)，有一条 $P_{O'}v'\ne0$。Ga8 (3) 于 $s$ 和 (1) 于 $R$ 矛盾。因此 $a_s\asymp a$，对两端都能用 Ga8 的分量界 (2)。结合 (3)，每条轨道在 $v'$ 上消失当且仅当在 $v$ 上消失。

任取收敛子列使 $a_s/a\to b$ 并保留 $v'$。对两侧都出现的每一轨道，记 $e_O$ 为单位轨道和，以 [Ga11](../gas/probe.md#结论) 的 $G=1$ 写 $I_O=\int P_1(y)\,d^3y$。该积分是固定磁聚点、固定环带网格的数，严格正由 Ga8 (3) 保证。将移动前后的等式相减得
$$
        \langle e_O,v\rangle I_O=b\langle e_O,v'\rangle I_O .
$$
这里在 $s$ 也能使用本阶轨道的全部输入。其所需的 $a_s=d^{\gamma+o(1)}$ 已证，近满盒和实际高度按[同档真壁的起步条件](unit.md)重新用在该列上即可，无需先断言不同 $s$ 的极限高度相同。
因 $v,v'$ 均为非负单位轨道和的组合，有 $b=1$ 且 $v=v'$。最后 [Z94](seed.md#一枚的系数) 在这同一列上给 $g_s/a_s\to v'$。任取最坏列均成立，得到 (1)。

后文用[有限群不变的局部项](../gas/collar.md#固定常数和两个方向)和[私有选位](../gas/component.md#各位置的权)，在 $\Gamma$ 不变部 $S$ 取 $g_s$。若中心在半格，取最近的原格顶点定标。对每个真格群元作对称以后，$E_0$ 的位置校正至多原格常数步。可在移动后的点用 (2) 第一行再移回，点列的位移误差在固定外壁按[一次格差](../extended/band.md#结论)是原格单位的 $O(e^{-t(s)})$。这是任意固定 $d$ 幂的小量。故把 $g_s$ 作群平均仍有 (2)，因为实际整带换算与 $\Gamma$ 对易，$v$ 也属于 $S$。
