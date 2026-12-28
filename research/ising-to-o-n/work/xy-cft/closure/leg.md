# 精确首磁标记及很近的一枚剩余权

**原格推导，待复核。** C126 在 [Ca6 (2)](../calibration/chart.md#对任意主尺度的匹配) 取实际起层、$y^-$ 及预定的一组有限磁构形，腿数上界 $N_0$ 固定。用 [C122](residue.md#结论) 在这个参数作一次整盒读取，取 $D\asymp d^{-\beta}$，$\rho=2\gamma$。以下 $P$ 是实际联合律，$A_v,r_v$ 取 [C123](remnant.md#指定位置的壁费用) 的同一份权，$s$ 指最初字母层的格数，$t(s)$ 为原格对数时刻。$W_h(s),\lambda_{h,s}$ 分别简记实际列和准确行，$T_h(s,l)$ 简记 $T_h(t(s),l)$。取
$$
    b^k=R\asymp d^{-\alpha},\quad \ell=\log b,\quad S=R b^n,\quad
       R_\pm=R b^{\pm K},\qquad K=\lfloor\lambda\log_b(1/d)\rfloor .
$$
$n$ 只取任意预定的有界整数。$R_-,R_+$ 同时供这些读数使用，**不随 $n$ 变**。

## 参数和两种余量

取 $\eta>0$ 使在所有用到的固定倍数 $L$ 内 [真实速度上盖](../activation/slow.md#结论) 为 $C d^{\gamma+\eta}$。取 $0<\delta<1/100$，使非真空的正隙、奇层的首磁 $\Delta$ 以上正隙、所有三次到其余能量的正隙均大于 $20\delta$。可按以下次序取参数。
* 先固定实际构形，在 C122 取目标误差 $H_0>100(\gamma+10)$，C121 至少用 $2H_0$，形式次数可取 $N>\max(30(H_0+1),2n_0,\rho+2)$，$n_0$ 如 [Ca7](../calibration/common.md#固定坐标)。按本次次数从头选该处坐标。再定 $\beta$，取到 [C122](residue.md#结论) 的 $C\beta<1/100$、$100\beta<\min(\eta,1/100,s_*,\tau)$，$s_*,\tau$ 用 [Ga1](../gas/collar.md#固定常数和两个方向) 的常数，且满足 C123 的要求。
* 定 $\alpha>0$ 充分小，使 $10^4(N_0+10)\alpha<\beta\delta$，同时满足 [Ca6](../calibration/chart.md#对任意主尺度的匹配)、[Z98](../sixshell/octave.md#共同参数) 的要求。取 $\kappa<\alpha\delta/100$，主截止 $H>100(\gamma+2)/\alpha$ 在共同谱隙中。可再缩小 $\kappa$ 以用 C123 的 (3)。
* 取 $\lambda>0$ 充分小，$C_{H,N_0}\lambda<\kappa/100$。这里 $C_{H,N_0}$ 可超过任意以下只用主截止、点数及固定阶差分的幂。若在 [C125](potential.md#结论) 仍需更小的幂，可先将这里的 $\lambda$ 取到该处范围的一半以内。另取边缘用的截止 $H'>100(\gamma+2)/\lambda$。它不用于主区间的位置差分。最后将所有真一阶、自由一阶的允许损失 $\epsilon$ 取得远小于 $\lambda\delta$，再取选位半径幂 $\xi$。C122 的外部误差可先取固定较粗损失，内部估计另取任小损失，见 [C123 的参数](remnant.md)。可提前把 $H'$ 所需各行并至同一终点，低带换末壁只差任意高幂。

下文 $O_\star$ 表 $O(d^{2\gamma+c})$，其中 $c>0$ 可逐次减少。按[整带余项 (2)](../extended/small.md#一组真一阶很小的初端制备)，从半宽 $u$ 至 $v\ge C_0u$，已扣真空的读数在 $m_v$ 至多付 $C(u/v)^{8\delta}m_u$，奇读数已扣第一层时为 $C(u/v)^{\Delta+8\delta}m_u$。$m$ 为真预测在四倍自由盒下的一阶。常数列可直接按 $P$ 扣。确实先保留一个高截止，在远于所用尺度任意预定倍数 $L$ 的壁取真均值，所有正能量都按严格幂衰减，故 $\lambda_0=P$ 在这些读数上只差任意预定高幂。同理 $P W_h$ 在 $h>0$ 时可忽略到任意预定高幂。下文在原点外读同一列时按中心平移全套壁。

## 一份固定有限柱

可在有限多个取值固定的有界字母柱中组成一份两色等变的奇柱 $m$，系数有界且趋定。取最初字母层为单位时，可令
$$
   P_{\rm m}\lambda_{h,1}m=\mathbf1_{\{h=\Delta\}}1
                                    \qquad(h\le H).
$$
确实 [Ca1 的有限柱右逆](../calibration/stationary.md#共同谱尾) 在基点给至 $H$ 的全部磁层满秩，取相应实群平均即可。实际磁行趋于这些行，论证同[基点柱的识别](../extended/pole.md#磁输入只用固定报告柱作初值)。具体在固定外部倍率以磁点词配该柱，联合律由细报告求积及固定重启收敛，非磁行由 [Ac15](../activation/row.md#结论) 消失。对已取好的磁层用有界磁外测满秩表，在倍率趋大时完整高带尾比最高保留项多一份严格隙。先固定倍率取极限，再让倍率趋大得同时识别。最后在实际磁行作固定维数逆。支撑大于一时先取固定大壁再按准确换算回一。等变只用两色同时翻号、各色翻号及交换，故 $\lambda_{\Delta,1}m$ 是同一标量乘单位阵。该柱可以用于 [Ca5](../calibration/actual.md#结论) 的两份读数。

记
$$
  M_s=s^\Delta T_\Delta(1,\log s)^{-1}m,\qquad
                 a_s^\circ=a\,\max(s/R,R/s)^{\delta/10}.
$$
其中 $a=d^{\gamma+o(1)}$ 和 $v_*$ 如 C123。对 $R b^{-2K}\le s\le R b^{2K}$ 的任意固定倍数，有
$$
 \boxed{\begin{aligned}
   m_{cs}(M_s-W_\Delta(s))&\le C_c d^{\gamma+4\kappa},\\
   m_{cs}(s^3|A_0|)+m_{cs}(s^3|r_0|)&\le C_c a_s^\circ ,\\
   m_{cs}\left(s^3 A_0-W_3(s)f_A(s)\right)&\le C_c d^{\gamma+4\kappa},
              \qquad f_A(s)=\lambda_{3,s}(s^3 A_0) .
 \end{aligned}}                                                       \tag{1}
$$
$c>0$ 固定。首式在每个非首磁层只有来自起点非磁的标签，模至多 $C d^{\gamma-\epsilon}s^{\Delta-h+o(1)}$。非磁底严格高于二，见[荷下界](../pairball/charge.md#结论)。总高带尾至多 $Cs^{\Delta-H}$。另两式由 [C123 (3)](remnant.md#同方向) 及其证明，必要时只用 $|f_A(R)|=O(a)$ 与 $T_3$ 在整段逐步近一。对任意 $c s$ 的壁取模时，负部由 C123 的单点证明给带严格幂的误差。$f_A(s)$ 在此包含磁块，后面同理取全部三次实对称层。对更大的 $R_+\le s\le CD$，只需
$$
                        m_{cs}(s^3|A_0|)\le C d^{\gamma-\epsilon}.
                                                                    \tag{2}
$$
按 [C115 (2)](shell.md#单枚的整份系数) 证明，对所有这些半宽用同一个初壁和截止。三以上的幂足够，三以下的磁块用真一阶及分块，至多 $s^3d^{2\gamma-2\epsilon}$，非磁块用[低层磁图](../extended/lowgraph.md#结论)。三次本身用 $T_3$ 的 $d^{-o(1)}$ 界。负部取绝对值时也可直接对 $|A_0|$ 从头应用同一证明。

## 第一层的单次相碰

对任意确定的系数 $|u_v|\le1$，$|v|\le C s$，设
$$
                   Y_s=\sum_v u_v M_s A_v .
$$
两枚输入可共用原来的私有数，先保留原位置再取条件平均。$s$ 在 (1) 的区间内。在严格包住所问球的一张固定比例外壁有
$$
     \boxed{\qquad m(Y_s)\le C d^{\gamma-\epsilon},\qquad
                  |\lambda_{\Delta,s}Y_s|\le d^{2\gamma-20\alpha}.
            \qquad}                                                 \tag{3}
$$
若 $c s\le|v|\le C s$，第一式可改为 $C_c a_s^\circ$。$A_v$ 换成 $r_v$ 或 $|A_v|$ 也成立。

先证第一式。对固定距离用 (1) 及同时切盒。其余按 $u\asymp |v|/s$ 的二进圈求和，直至 $u_0=C_1d^{-2\xi}/s$，其中 $C_1$ 充分大。对 $u>u_0$，把 $M_s$ 预测在半宽 $c u s$ 的壁上。任给固定 $p_1$，在所用外壁四倍自由参考下，该预测有
$$
                          \|\widehat M_s\|_{p_1}\le C_{p_1} u^{-1}.
$$
确实原柱私有平均后只读固定个格胞的角且奇，使用 [完整外部预测 (3)](../aperture/kernel.md#完整外部预测) 和固定余量切盒。按[首层的真实选择](../extended/dual.md#真格对称和首层的选择)，乘上 $s^\Delta T_\Delta^{-1}$ 后留下首层由 $us$ 到 $s$ 的增长，至多 $C u^{-\Delta-\delta}$。内核的固定倍支撑只改常数。原 $A_v$ 不读这张小壁以内，故可先作该预测，然后取模。在同一自由参考下 $E|A_v|\le C s^{-3} a_s^\circ$，由 (1) 取单点的壁。Hölder 给每点
$$
             C_{p_1} u^{-1}(C s^{-3} a_s^\circ)^{1-1/p_1}.
$$
$p_1$ 可在 $\epsilon$ 以后选，使失去的幂小于 $\epsilon/4$。此处若 $a_s^\circ/a$ 不能按 $\epsilon$ 吸收，直接将 (1) 的第二式另按 (2) 的证明改成 $C d^{\gamma-\epsilon/4}$。最内组对 $M_s$ 直接用 $C s^{\Delta+\delta}\le C u_0^{-1}$ 的模界。每段计数至多 $C (us)^3$，求和得第一式。特别未假定任意有界有限柱的奇预测都有一份逐值幂。

再按真概率及 $M_s$ 的粗模界，有 $P|Y_s|\le d^{2\gamma-8\alpha}$。把此列送到再远 $d^{-\alpha/8}$ 倍的一张壁，在全带分解中高余项为 $O(d^{3\gamma})$。由 (3) 首式，所有传到的标签至多 $C d^{\gamma-2\epsilon}$。按[有界磁外测](../activation/split.md#外测给一份有界投影)读全部磁块，仅付上述真概率及非磁标签乘 $C d^{\gamma-\epsilon}$，见 [Ac14 (4)](../activation/block.md#对真实列和换算的结论)。将仅含磁态的 $\Delta$ 层换回，得 (3) 第二式。这个证明亦用于固定位置再求和取各项范数，或逐项给一份有限符号。
