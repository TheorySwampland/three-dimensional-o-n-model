# 临界档上的完整正热步与无限占据的调和余量

**研究推导，待复核。** 取[真空余量的热过度性](excess.md)及[平行面上的实际区间](../fixed/interval.md)的假设和记号。$\beta=\bar\chi$ 是极限场 $P$ 的一枚非平凡三次底荷，$W,W_A,d_A$ 及 $t\to\infty$ 如前。沿用[附加参数](excess.md#附加一个角参数)
$$
        d\nu(x,r)=dq(x)d\lambda_x(r),\qquad 0\le r\le1 .
$$
该处只用正热步的压缩 $K_s$。本页将它放到一个真半群内，供处理实际发散热时间之用。空间平移的参数记为 $z\in\mathbb R^2$，$\kappa$ 表三维单位球体积。

## 结论

有一份扩大的有序平方可积空间 $\mathcal J$，含 $L^2(\nu)$ 为子格。$L^2(\nu)$ 内的函数沿用原来的 $(x,r)$ 记号。在 $\mathcal J$ 上，原格真面热步给强连续保正自伴收缩半群 $\widetilde S_s$，压到 $L^2(\nu)$ 正是 $K_s$，在只读 $x$ 的物理空间上是 $S_s=e^{-sH}$。它约化 $r>0$ 的部分。在这部分写
$$
           U=W(1/r-1), \qquad
           U_\infty=\lim_{s\to\infty}\widetilde S_s U .
$$
对非负函数可按递增极限读取。则
$$
 \boxed{\quad
    0\le U_\infty\le\widetilde S_s U\le U,\qquad
             \widetilde S_s U_\infty=U_\infty\qquad(s>0).
       \quad}                                                       \tag{1}
$$
$U_\infty$ 也是 $U$ 下最大的非负热调和函数。若 $\mathbb M$ 为[实际区间 (4)](../fixed/interval.md#在一张面上加权后向过去读)中用 $a^2$ 加权的真角律，$[a]=W_A$，$H_u$ 表第 $u$ 张平面落入此档，则
$$
 \boxed{\qquad
    \mathbb M\left(\bigcap_{n\ge0} H_{-n}\right)
               =\int_{\{r>0\}}\frac{W_A^2r}{W}\ U_\infty .
       \qquad}                                                      \tag{2}
$$
积分对扩大后的测度。因 $W_A>0$，左侧为零等价于 $U_\infty=0$，与用哪只 $A$ 无关。

给任一严格在负侧的固定紧长方体 $A$，若
$$
       \liminf_{R\to\infty} R^{-3}\int W_{RA} W
                      \left(\int_{(0,1]}r^{-1}\,d\lambda_x(r)\right)dq(x)
                                                            =0,     \tag{3}
$$
则 (2) 的无限占据项为零。特别相应的逆振幅条件矩有共同上界便已足够。下面还给出在 $\mathcal J$ 上的非负调和分解。没有从真格输入证明 (3)。

## 闭序理想再截到有限能量

记真实整面二阶超积为 $\mathscr R$，取真实正时间转移 $\widehat S_s$，$s>0$。它在[全体有限物理能量闭包](../modular/duality.md#全部有限能量) $\mathcal K_{\rm f}$ 上为强连续正热步，在其正交补上为零。$s\downarrow0$ 时强趋到 $P_{\rm f}$。这只用固定能带之内逐个连续函数演算及正热步的统一高带尾。

在 $\mathscr R$ 中取 $\mathcal K_\beta$ 生成的闭序理想 $\mathscr B$，即满足 $|g|\le C W_A$ 的向量的闭包。它确实含 $\mathcal K_\beta$，因可在该荷的两孔角图中截幅，$W_A$ 严格正。每个 $\widehat S_s$ 保持并约化 $\mathscr B$。确实上述 $g$ 的热像的模由 $C S_s W_A$ 上盖，后者在原物理荷中。取
$$
                  \mathcal J=\mathscr B\cap\mathcal K_{\rm f}.
$$
$P_{\rm f}$ 保正，且对 $g\in\mathcal K_{\rm f}$ 有 $|g|\le P_{\rm f}|g|$，两边比较二阶范数必取等。故 $\mathcal J$ 是闭子格。取 $\widetilde S_s=\widehat S_s|_{\mathcal J}$ 即为真半群。

可以用实际面的平方范数来具体化这份子格。取 $0\le a\le t$ 代表 $W_A$，除去 $a=0$ 的部分，在 $a^2\,dp_\Pi$ 所得的有限测度超积上把向量除以 $a$。这在 $\mathscr B$ 上等距且保绝对值，因为对被常数倍 $a$ 控制的向量显然，余者按闭包。所需测度超积可直接取有界真格函数的所有有限表分布极限，按柱生成测度。$\mathcal J$ 除以 $a$ 后是含常数的闭子格，因此是某一子事件域上的整个二阶空间。事实上用截幅逼近每份函数的水平集，再以单调类即可。下文将此有限测度除以 $W_A^2$ 以恢复原来的物理坐标，积分省略这份扩大的测度符号。在此坐标中先把 $\mathcal K_\beta$ 看作只读原角 $x$ 的子格，$W_A>0$ 几乎处处，故此换元合法。

## 截幅仍有有限能量

[角参数等距](excess.md#附加一个角参数)的像全部落入 $\mathcal J$。给出所用的热时间连续性。设 $[b]$ 是 $\mathcal J$ 中一根向量，$|b|\le Ct$，$\varphi$ 是 $[0,1]$ 上有界 Lipschitz 函数。取 $m=a/t$，则
$$
                            [b\varphi(m)]\in\mathcal J .             \tag{4}
$$
它已被 $\mathscr B$ 收入。对真实的两张时间面相距 $s>0$ 的样本，差平方的期望至多
$$
      2\|\varphi\|_\infty^2 E|b_s-b_0|^2
            +2C^2\operatorname{Lip}(\varphi)^2 E|a_s-a_0|^2 .
$$
取超滤后右边随 $s\downarrow0$ 趋零，因两根向量都在 $\mathcal K_{\rm f}$。左边在这个极限恰给 $2\|(1-P_{\rm f})[b\varphi(m)]\|^2$。若原来 $|[b]|\le C W_A$，可先在原格上截在 $Ca$，不改变向量。一般的 $[b]$ 先在此界下逼近。连续 $\varphi$ 用一致逼近即可。

这就证明 $L^2(\nu)$ 是前述 $\mathcal J$ 中的子格，而且 $m$ 对应的乘子为 $r d_A(x)$。在 $\mathcal J$ 中同档投影 $Q_t$ 就是乘 $\mathbf1_{\{r>0\}}$。确实在 $|b|\le Ca$ 下，$b\mathbf1_{\{m\ge\delta\}}$ 上确界至多 $Ct$，支撑概率至多 $E a^2/(\delta t)^2$，而 $b\mathbf1_{\{m<\delta\}}$ 对同档允许代表的配对是 $O_C(\delta)$。先取分布无原子的阈值，后送 $\delta\downarrow0$ 即得。再由稠密性推广。$Q_t$ 与 $\widehat S_s$ 对易由[整面分档 (1)](../pulse/packet.md#从逐行热步到整份物理荷)的上确界和一阶收缩论证，故 $\widetilde S_s$ 不跨越这个分区。

## 完整空间上的过度性

在[两张平面之间 (4)–(5)](excess.md#给截幅留出余量)的论证中，左测试仍取 $b\varphi(m)$，此时允许 $[b]\ge0$ 在整个 $\mathcal J$ 内。右测试仍是 $a/\max(m,\delta)$。原格上非负读数的两面乘积经过中间小盒事件 $D_B$ 的误差仍趋零，由该文 (3) 正是对任意两面二阶单位测试给出的。公式 (4) 保证左端的全部向量都在 $\mathcal J$。在相同次序下让 $\delta\downarrow0$，让 $B$ 穷竭开带，得到
$$
             \widetilde S_s(W/r)\le W/r-W+ S_s W
                                      \qquad(r>0).
$$
这里 $W/r$ 在 $r=0$ 可取零，因两块不相通。对 $W$ 本身用 $W_{A'}\uparrow W$，$\widetilde S_s$ 在各次有限步上是物理 $S_s$，故 $\widetilde S_s U\le U$。这一步不能只靠在 $L^2(\nu)$ 上的压缩不等式单独推出。

由正半群律，$\widetilde S_s U$ 随 $s$ 递减，取非负极限便得 $U_\infty$。任意固定 $\sigma>0$ 的 $\widetilde S_\sigma$ 可交换此次递减极限，因它在上盖 $U$ 上给有限值，亦可对差 $U-\widetilde S_s U$ 用单调收敛。于是 $\widetilde S_\sigma U_\infty=U_\infty$。任何满足 $0\le u\le U$ 的同类调和函数都被每份 $\widetilde S_s U$ 上盖，证明最大性。对任意 $s>0$ 同时有
$$
                U=U_\infty+
                         \sum_{j=0}^\infty
                            \widetilde S_{js}(U-\widetilde S_s U)
                                  \qquad(r>0).                      \tag{5}
$$
只用非负望远镜和。特别，一次固定热时间的退出项为零只保证 $U=U_\infty$。

对[实际区间 (4)](../fixed/interval.md#在一张面上加权后向过去读)中 $H_0\cap H_{-s}$ 的质量，$K_s$ 的配对可改用 $\widetilde S_s$，因在两侧只需 $\nu$ 上的函数，非负无界处先截断。令 $s$ 沿正整数趋于无穷，按该文的区间性，事件递减到 (2) 左端。右端用
$$
      \widetilde S_s(W/r)= S_s W+\widetilde S_s U
                     \longrightarrow U_\infty\qquad(r>0)
$$
和 $W_A^2r/W$ 乘 $W/r$ 可积，即得 (2)。

## 空间平移与任意大尺度

真实的水平平移在 $\mathcal J$ 上给格酉 $U_z$，它在 $\mathcal K_\beta$ 上取物理平移，和 $\widetilde S_s$ 对易。前者由[真格平移的作用](../cofinal/family.md#一个共同的嵌入)及有限物理能量上的平移谱锥得到，$U_z$ 保持 $\mathscr B$ 因它保持 $\mathcal K_\beta$。它还固定 $W/r$ 及 $\{r>0\}$。后一项由上确界、支撑概率和 $Q_t$ 即得。给定任一非负 $h\in\mathcal K_\beta$，在 $\mathcal J$ 中有
$$
                      [h'\wedge c t]=h\wedge(c W/r),
$$
$h'$ 为非负代表。在 $r=0$ 右端解释为 $h$。确实对 $h=W_A$，两边均为 $W_A\min(1,c/m)$ 的坐标式。对 $h\le C W_A$，先按 $h/W_A$ 的简单函数以及原格真面上的相应截断计算，后取二阶逼近；一般 $h$ 再截到 $C W_A$。在原格代表上空间平移保持常数 $t$，上式对 $h,U_z h$ 一并应用，并取 $h$ 为 $W_A$ 的正整数倍，便知 $U_z(W/r)=W/r$ 于 $r>0$。又 $W$ 为[整个半空间的体积平均](../pulse/orthant.md#半空间映到球内)，亦被固定。于是 $U_\infty$ 水平平移不变。

若 $U_\infty\ne0$，令 $\psi_{(z,-a)}=(2a)^{-3}U_z L_a v_\beta$。这些物理向量严格正。由正自伴热步及上段不变性，存在常数 $c_0\in(0,\infty]$，与 $a>0,z\in\mathbb R^2$ 无关，使
$$
           \int_{\{r>0\}}\psi_{(z,-a)}U_\infty=c_0 .
$$
确实增加 $a$ 等于在点向量上加一段热步，移到另一槽后不变。若积分无界，仍可先对非负的两侧截断后单调放开。因而每只 $A$ 都有
$$
       \int_{\{r>0\}} W_{RA} (W/r)
          \ \ge\ \int_{\{r>0\}} W_{RA} U_\infty
          \ =\ c_0 R^3|A|/\kappa .                                \tag{6}
$$
若 $c_0=\infty$，最右侧对于任何 $R>0$ 都为正无穷。故 (3) 成立时必须 $U_\infty=0$。当逆振幅条件矩有共同上界时，左端至多为 $C\int W_{RA}W\le C$，因为 $W_{RA}=L_R W_A$，伸缩保持 $W$，而 $\int W_A W<\infty$ 由[单平面球内积分 (1)](../fixed/test.md#一只固定小盒检验整个物理荷的真空振幅)及[权的积分 (1)](../fixed/weight.md#积分与保测变换)在严格内集上给出。

即使 $U_\infty=0$，(5) 中的非负退出项以及 $r=0$ 块仍须另行控制。本页未预设附加参数的热变换已由 $x$ 或 $(x,r)$ 两者确定。
