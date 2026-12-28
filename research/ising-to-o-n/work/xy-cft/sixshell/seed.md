# 只读低权指标即得纯三次点和

**原格研究推导，待复核。** 取[同档真壁](unit.md)、[同一局部项](../closure/width.md#将-ga1-的局部项取成同一份)及[活跃荷的真实平面](../gas/plane.md)。写
$$
     R\asymp d^{-\alpha},\quad
     f=f_R(|z_0|),\qquad a=|f|=d^{\gamma+o(1)},\quad U=a^{-1},
     \qquad \lim f/a=v=\sum_\chi c_\chi v_\chi .
$$
沿用 $P$ 为全格真律，含本层报告和选位私有数。$Q$ 为伸缩不动的磁聚点。对称性给 $c_\chi=c_{\bar\chi}$。采用[低权分量](../closure/floor.md#结论)的
$$
       E_j=\{1+z_j\le d^{J_*}\},\qquad J_*>1+\rho .
$$
以下一个格胞对应一只中心，以各格胞中心代替原点时可平移相同的位置零点。

## 一枚的系数

令 $g$ 为[完整活动分解 (1)](cubic.md#结论)用于 $\mathbf1_{E_0}$ 的非磁三次系数。存在 $\lambda>0$ 使对任一固定 $c>0$，
$$
 \boxed{\begin{aligned}
      g/a&\longrightarrow v,\\
      m_{cR}\left(\mathbf1_{E_0}-
                   R^{-3} W_3(t(R))g\right)
                            &\le C_c R^{-3}d^{\gamma+\lambda}.
 \end{aligned}}                                                       \tag{1}
$$
可先确定所需的有限组 $c$。在 $R$ 单位下，$\mathbf1_{E_0}$ 的幅度收敛直接在自由壁一阶成立，故在互离的多个位置可取乘积。尤其真空及其它磁项均已计入右端的幂余量。

先证第二行。设 $\kappa'$ 为 Z86 的余量，取 $\lambda=\kappa'/2$。在本壁给分解配[磁外测 (1)–(2)](../activation/split.md#外测给一份有界投影)。取 $c=1$ 即可，所得系数没有 $c$ 依赖。高截止可在 Z86 的 $h_0$ 以上，只用至 $h_0$ 的磁列和有界左逆。对任一磁外行 $G$，
$$
 \begin{aligned}
    |P[G\mathbf1_{E_0}]|&\le C d^{\rho-\varepsilon},\\
    |P[G W_3(t(R))g]|&\le C d^{\gamma-\varepsilon}|g|,
           & |g|&\le d^{\gamma-\kappa'/4}.
 \end{aligned}
$$
第一行用[单个位置的真实概率](../closure/monomer.md#单个位置的真实概率)，先定小 $\varepsilon>0$，再取 $4\rho\xi<\varepsilon/2$。第二行用[实际分块 (4)](../activation/block.md#对真实列和换算的结论)，非磁单位列以 $P$ 真一阶至多 $d^{\gamma-\varepsilon}$ 的函数代替，$m$ 误差同阶。因 $\rho=2\gamma$，$3\alpha+\kappa'+\varepsilon<\gamma$，故磁系数和至多 $C R^{-3}d^{\gamma+\kappa'}$。已得 (1) 第二行。

若 $|g|/a$ 无界，取子列使之趋于无穷且 $g/|g|$ 收敛。任一非零极限分量由[截幅 (1)–(2)](activity.md#在单个时刻取高度)给其内端中位数 $O(1/|g|)=o(U)$，与[两向低尾 (1)–(2)](unit.md#结论)矛盾。同理 $g/a$ 的任一非零极限只在 $c_\chi>0$ 的荷有支撑。在每个这样的荷上，[所有固定盒的近满盒集中 (1)](fullwall.md#结论)给 $T_\chi=(8a c_\chi)^{-1}$。因 $T_\chi |g|$ 有界，[三种读数的校准 (3)](../closure/calibrate.md#假设与结论)给 $T_\chi\langle v_\chi,g\rangle\to1/8$。故 (1) 的第一行成立。

## 先给同一份末壁行

取任意 $\ell\to\infty,\ \ell=o(L)$，$L=\log(\mathrm e/d)$。可用 $s$ 代替 $R$，其中 $|\log(s/R)|\le\ell+C$。在这个区间一致有
$$
 \begin{aligned}
       m_{cs}\left(\mathbf1_{E_0}-s^{-3}W_3(t(s))g_s\right)
                           &\le C_c s^{-3}d^{\gamma+\lambda/2},\\
       g_s&=P_{\rm x} T_3(t(R),\log(s/R))g
                           +O(d^{\gamma+\lambda/2}).
 \end{aligned}                                                        \tag{2}
$$
这里 $M_3,T_3$ 依[连续实际定标 (1)–(2)](../extended/moving.md#结论)选择。为证取 Z86 的[共同末壁行 (3)](cubic.md#三只计费壁和同一份高带)。在 $R$ 壁及其一个固定大倍率均有 (1) 第二行。用[有界末端行 (1)](../extended/terminal.md#一张固定的远壁)逐阶提取至该证明的高截止 $D$，除三次项 $R^{-3}g$ 外各阶都是 $O(R^{-3}d^{\gamma+\lambda})$。这一点也可在 (3) 上直接配完整有限外行。由 (3) 中各层准确换算到 $s$，$D$ 固定，每一误差至多多付 $\exp(O_D(\ell))=d^{-o(1)}$。该处原先留下的高带余项仍至多 $d^{2\gamma+2}$，因为起算它的小壁在 $s$ 以前还有正比例对数间距。三次主项传到磁块只付 $d^{\gamma-\varepsilon}|g|$，用[实际交叉块](../activation/block.md#对真实列和换算的结论)逐步望远镜即可。这给 (2)。

特别当
$$
                \ell\,\|M_3(t(R))\|\longrightarrow0              \tag{3}
$$
时，$g_s/a\to v$ 一致。确实一切有界步的矩阵变化以[慢速窗口 (1)](../activation/slow.md#结论)为上盖，至多 $O(L)$ 步后累计的换算误差趋零。满足 (3) 的 $\ell\to\infty$ 总能选定。对 $M_3$ 的本征值并未预设任何趋零速度。
