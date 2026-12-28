# 同一份上方记录下每只方孔的换荷各付一次半阶

**研究推导，待复核。** 取[一孔反射制备](glue.md#替换一孔)的实际反例窗口。$m\ge2$ 固定，所有孔都有严格余量。$W$ 为其扩大半盒外的全部正时间真角，包含各侧壁、顶盖。只需 $W$ 与所有原孔正离，各孔上方留有相应完整小盒，且按[半壳交换 (2)](switch.md#交换两组孔的一侧)分开全部孔。$K_D,H_D=\sqrt{k(D)}K_D$ 均指**没有插入时**的密度，$\nu_z=P(dw\mid z)$，$\gamma=\rho/2$。

## 全部顶点

指定任意 $\alpha_i\in\Gamma$ 满足 $\sum_i\alpha_i=0$，每只孔指定一枚由[已激活轨道](active.md)提供的非零荷 $\tau_i$。允许不同轨道，只需各自的近半阶正制备在同一单位成立。记 $\mathcal B$ 为下列取样律
$$
            P(dz)\,\nu_z(dw)
                    \prod_i P(dx_i^0\mid z)P(dx_i^1\mid z).
$$
以 $J$ 为取第二份样本的孔号集合，所得整面记为 $D_J$。存在 $c>0$ 及趋零的正数列 $\eta_n$，使以 $\mathcal B$ 概率至少 $c$ 同时成立
$$
 \boxed{\begin{gathered}
     \ell_{i,n}(x_i^0,z)=\alpha_i,\qquad
                     \ell_{i,n}(x_i^1,z)=\alpha_i+\tau_i,\\
     d^{|J|\gamma+\eta_n}\le H_{D_J}(w)
                        \le d^{|J|\gamma-\eta_n}\qquad(\forall J).
 \end{gathered}}                                                    \tag{1}
$$
允许先对任意固定的 $\eta>0$，用同一 $c$。在同一事件上，对每个 $\sum_{j\in J}\tau_j=0$ 的顶点，可要求
$$
         k(D_J)\asymp 1,\qquad
                         K_{D_J}(w)=d^{|J|\gamma+o(1)} ,           \tag{2}
$$
而 $K_{D_\varnothing}(w)\asymp1$。对单孔有
$$
              k(D_{\{i\}})=d^{\rho+o(1)},\qquad
                             K_{D_{\{i\}}}(w)=d^{o(1)} .           \tag{3}
$$
所以在偶数个孔上成对取共轭改号，首末两张整面都在磁真空块，所给 $w$ 的真实预测比却达到近 $d^{m\gamma}$。这里比较的是同一实际 $w$ 的密度，在任意有限多个固定分隔细化上也可同时取此结论，见末节。

## 在真实首面上逐个附加另一角值

从 $P(dD_\varnothing,dw)$ 出发。对每个 $i$ 取[一孔制备 (1)](glue.md#替换一孔)的 $\Lambda_i$，荷为 $\tau_i$。$B_i=(x_{-i}^0,z,w)$；给定首面和 $w$ 后，对每个 $i$ 独立按
$$
                       \Lambda_i(dx_i\mid B_i)
$$
取 $x_i^1$，暂不改其余任何读数。该条件核在零分母处任意指定。以 $\mathcal L$ 表这份取样律，令
$$
          r_i=\frac{d(\Lambda_i)_{B_i}}{dP_{B_i}},\qquad
          E=\{r_i\ge1/2\ \text{对所有 }i\}.
$$
由总变差式，$\limsup\mathcal L(E^c)\le 2m\epsilon$。首面标签为 $(\alpha_i)$ 的真质量有严格正极限，由[满支撑 (2)](polyhole.md#条件积与总荷)及有界指标的强收敛。故预先取 $\epsilon$ 充分小，把 $\mathcal L$ 限制在 $E$ 和所需首面标签上，得到质量下极限严格正的次概率 $\mathcal L'$。有
$$
                  (\mathcal L')_{D_{\{i\}},w}
                                      \le 2(\Lambda_i)_{D,w}.
                                                                    \tag{4}
$$
因此在 $\mathcal L'$ 下以损失趋零的质量，同时有 (1) 第一行和
$$
                H_{D_{\{i\}}}(w)\ge d^{\gamma+\eta}\quad(\forall i)
                                                                    \tag{5}
$$
对每个固定 $\eta>0$ 成立。第一行是因为只有一个角值改变时，总荷从零变成 $\tau_i$。

## 联合取样对条件积的一致绝对连续

有
$$
                         \mathcal L'\ll_{\rm u}\mathcal B .         \tag{6}
$$
核对密度。首面和 $w$ 的密度 $dP_{D,w}/d\mathcal Q=k(D)K_D(w)$ 在真律下上尾紧，见[完整环上的信息 (5)](glue.md#对两枚小盒同时删边)。设 $R_i=d(\Lambda_i)_{D,w}/d\mathcal Q$，并记 $P_{B_i}$ 对 $\mathcal Q$ 相应边缘的密度为 $p_i$。每个条件采样核的密度，在 $E$ 上是
$$
              \frac{R_i(D_{\{i\}},w)}{r_i(B_i)p_i(B_i)} .
$$
分子由 (4) 和上引一致绝对连续在 $\mathcal L'$ 下上尾紧。$1/p_i$ 在 $P_{B_i}$ 下上尾紧，故在 $\mathcal L'$ 下也紧，因 $B_i$ 仍为首面记录。$r_i\ge1/2$。全部密度相乘证明 (6)。只用各替换的边缘总变差小而不设 $E$，不能直接推出联合取样的此性质。

## 逐孔相乘

每个 $(D_J,w)$ 的 $\mathcal B$ 边缘恰为 $\mathcal Q$。对单孔，总荷为 $\tau_i$ 时的 $k$ 由[顶点指数 (1)](vertex.md#单个顶点)给出 (3) 第一项。另在 $\mathcal Q$ 下有 $E_{\mathcal Q} K_D=1$，故由 (6) 其上尾在各顶点的 $\mathcal L'$ 边缘下紧。合并 (5)，得单孔振幅两向指数及 (3) 第二项。首面的 $k,K$ 在 $\mathcal L'$ 下还紧离零，对 $k$ 用真边缘，对 $K$ 用条件真边缘下 $P(K_D(W)<b)\le b$。真空块上其余顶点的 $k$ 在 $\mathcal Q$ 下紧且紧离零，因[多孔坐标 (1)](polyhole.md#条件积与总荷)给该块上 $\sqrt{k}$ 的严格正强表示，在 (6) 下亦然。

用[精确的逐孔分解 (2)](switch.md#交换两组孔的一侧)得各 $H$ 的指数就是单孔指数相加。对上述固定常数截断可留 $\mathcal L'$ 总质量下极限的一半以上，再令 $\eta$ 缓慢趋零。由 (6) 所留事件的 $\mathcal B$ 质量有严格正下界，得到 (1)–(3)。在这批事件上还可要求 $\mathcal L'$ 扣除每个单孔的 $o(1)$ 误差后保留相同的固定正质量。

若另取 $W$ 的有限批子表 $W_j$，各自仍分开所有孔，则仍有同时结论。所有子表使用同一份上述取样。因 $Y$ 在被略去的上方表内也不必读取，给定 $D$ 后只用其上确界，[插入下盖 (2)](glue.md#原条件振幅的下盖)在投到每一子表后仍然成立。此处每个子表都能在给定 $z$ 后由 $W$ 读出；后选表时需另作核对。
