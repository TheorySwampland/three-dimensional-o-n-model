# 用共同标签的对角投影表示磁条件期望

**条件定理，研究推导待复核。** 取[共同离散标签](label.md)的三维自由 XY、$\beta_\chi$、W、U 和同一格距超滤。以 $\mathcal K_{\rm loc}$ 表原格[真空生成空间](../modular/reset.md#真空生成的部分)，以 $p_{\rm m}$ 表到磁空间 $j\mathcal H_{\rm mag}$ 的正交投影。以下精确获得对每一有界量子窗适用的一组可数个投影。它们在**磁楔代数**内，但不要求在这个有界窗内。

## 读数与几何

令 $F$ 是坐标半面，$V$ 表反侧开半面 $F^c$ 的标准磁楔，$\mathcal N$ 表该侧的[物理代数](physical.md#两种读数)。使用[磁条件期望 (1)](residual.md#两个空间的一道半面)
$$
             E:\mathcal N\longrightarrow\iota V\subset\mathcal N,
                     \qquad E(Y)\Omega=p_{\rm m}Y\Omega .
$$
这里 $\iota$ 为保真空的磁提升，$\Omega$ 对 $\mathcal N$ 分离。上述表示只用局域实现、反侧循环性及楔对偶。

$G\Subset F^c$ 是任一正则开坐标正方形。除去薄余量后不再要求它的边长小于到 $F$ 的距离。确实在[条件乘积上的磁空间](label.md#条件乘积上的磁空间)中，固定 $G$ 的半边长为 $R$，取 $g>0$ 使 $G$ 的同心 $1+g$ 倍方片仍与 $F$ 正离。可用[穿带分隔](../transmission/notch.md#结论)中 $a=1,b=1+g$ 的版本，取 $g\le1$。报告所在环带到 $G,F$ 都有固定正余量，挖去既知真角后仍与整面有正隙。外端可再加严格在时间 $4R$ 以上的磁准备。其余各步不变，几何常数可依赖 $g$。以下物理尺寸按格步乘回格距倒数，忽略有余量的取整。

以 $Z=\Pi\setminus(F\cup G)$ 为余面，仍用 $x,y,z$ 表 $F,G,Z$ 的真实角。以 $J_A(x,z),J_B(y,z)$ 表[支撑编号 (8)](label.md#支撑按行分类)的极限标签，给定 $\mathcal C$ 时将各块按质量递减排列，编号从一开始。取两侧各自真实代表的指标投影 $A_{i,n},B_{i,n}$，使其各自逐格两两正交。可对投影取阈值并依次扣去靠前的指标。若需要将无穷多指标在每一格距合为一张有限表，可截在充分缓慢趋于无穷的编号处。只用每个固定指标的二阶极限。记超积乘子为 $A_i,B_i$。

## 保留同一编号

每个 $B_i$ 保持 $\mathcal K_{\rm loc}$，在该空间上为 $\iota V$ 中的正交投影 $P_i$，且 $\sum_iP_i=1$ 强成立。确实它在磁空间上的作用就是该事件的乘子，属于反楔，因为它与 $F$ 内全部磁生成酉的真实代表对易。它和该乘子的磁提升有相同的真空向量。对 $\mathcal K_{\rm loc}$，在 $F$ 一侧取紧支撑物理酉的制备。用[稍扩矩形上的强实现](../modular/duality.md#收缩和放大)，逐有限表、在真空和 $B_i\Omega$ 上同时测试。真实酉与 $B_{i,n}$ 对易，故 $B_i$ 在这些制备上与磁提升有相同作用。此类制备的线性包在 $\mathcal K_{\rm loc}$ 中稠密。和为一可由真空分离性看出。对 $A_i$ 只要求它是整个超积上的投影，以及 $A_i\Omega=B_i\Omega$。

下证
$$
 \boxed{\qquad
             E(Y)=\sum_i P_i Y P_i
                \qquad \big(Y\in\mathcal R(G)\big).
       \qquad}                                                       \tag{1}
$$
右侧以强算子拓扑求和。这里的 $E$ 取在较大的反侧半面，(1) 仅要求它对 $G$ 上的读数成立。

先取 $Y$ 是紧内矩形代数上的酉。可在 $G$ 内取真实酉列 $Y_n$，使 $[Y_n]\Omega=Y\Omega$ 且对每个 $P_i\Omega$ 同时强实现。若矩形代数在 $\mathcal K_{\rm loc}$ 上由正规商得到，先将酉提升到中央支撑角，在补角取恒等即可。可数个要求取对角列。由 $A_{i,n}$ 与 $Y_n$ 对易，
$$
             P_iYP_i\Omega=B_i A_i\,Y\Omega .
$$
在整个超积内取投影 $Q=\sum_i B_iA_i$，其值域包含全部磁空间，因为两份编号于真空律下相同，固定有界磁函数上可逐项相乘再放开编号上限。于是只需说明 $B_iA_i Y\Omega$ 正交于[稀有子空间](../hitting/margin.md#正交余量只能落在整面稀有事件上)。确实该子空间在 $\mathcal K_{\rm loc}$ 中的正交补恰为磁空间，而 $B_iA_iY\Omega=P_iYP_i\Omega\in\mathcal K_{\rm loc}$。这样就有 $QY\Omega=p_{\rm m}Y\Omega$。

### 同号矩形上不会逃到稀有尾

取 $p_n$ 为真面律，$q_n$ 是给定 $z$ 后 $x,y$ 条件独立的律，$k_n=dp_n/dq_n$。记 $A_{i,n}B_{i,n}$ 的事件为 $D_{i,n}$。对每份 $p_n(T_n)\to_{\mathscr U}0$，
$$
                          q_n(T_n\cap D_{i,n})\to_{\mathscr U}0 .
                                                                    \tag{2}
$$
事实上先把 $k_n\ge\eta$ 处的 $q_n$ 质量以 $p_n(T_n)/\eta$ 上盖。另一部分先沿超滤送格距，在连续点由[平方根强收敛 (3)](label.md#条件乘积上的磁空间)得 $q\{k\le\eta,J_A=J_B=i\}$。再送 $\eta\downarrow0$，由[支撑公式](label.md#支撑按行分类)得零。

写 $\xi_n=Y_n\Omega$ 在 $L^2(p_n)$ 中的波函数。对任意事件 $D_n$ 有
$$
     q_n(D_n)\to_{\mathscr U}0\quad\Longrightarrow\quad
          \int_{D_n}|\xi_n|^2\,dp_n\to_{\mathscr U}0 .                \tag{3}
$$
先看 $D_n$ 只用 $y,z$ 时。这两个变量的边缘在 $p_n,q_n$ 下相同，对应指标投影在超积中消去真空。因 $F$ 内的紧支撑物理制备可在该侧强实现，指标投影也消去这些制备，故消去 $Y\Omega$。

一般情形使用[有界乘积逼近 (3)](../hitting/product.md#两端可以只用有界函数)。在 $L^2(q_n)$ 表示中，$\xi_n\sqrt{k_n}=Y_{n,z}\sqrt{k_n}$，$Y_{n,z}$ 只作用 $y$。对任意 $\epsilon>0$ 可用
$$
             \sum_{j=1}^m u_{j,n}(x,z)(Y_{n,z}v_{j,n})(y,z)
$$
逼近该向量至二阶误差至多 $\epsilon$，其中 $m$ 和各原因子的上确界均一致有界。选 $\delta>0$，在 $p_n(D_n\mid y,z)$ 的位置改用
$$
                 t_n(y,z)=\int 1_{D_n}(x,y,z)\,p_n(dx\mid z).
$$
$t_n>\delta$ 的 $(y,z)$ 边缘概率趋零，可用上一段。在 $t_n\le\delta$ 的部分，上述乘积和在 $D_n$ 上的二阶模平方积分至多为 $C_\epsilon\delta$，先按 $x$ 积分、再用 $Y_{n,z}$ 的二阶收缩即可。依次送 $\delta,\epsilon$ 到零，证得 (3)。合并 (2)、(3) 即为所需的平方一致可积。

由此证得 (1) 在真空向量上成立。各算子都在 $\mathcal N$，故由分离性得到算子恒等式。先用酉的线性包再用正规性，得到 $\mathcal R(G)$ 内的一般算子。特别在这一局部代数上，所有 $E(Y)$ 都与每一份 $P_i$ 对易。
## 信息损失的一份上界

令 $p_i=\omega(P_i)$，将[给定余面的编号质量](label.md#支撑按行分类)写成 $w_i(c)$。因每份分布按质量递减排列，$w_i(c)\le1/i$。用 $r_i=i^{-2}/\sum_{j\ge1}j^{-2}$ 作参考，
$$
 \begin{aligned}
       H(p_i)&\le \log\sum_{i\ge1}i^{-2}+2\sum_i p_i\log i\\
          &\le \log\sum_{i\ge1}i^{-2}
                      +2\int H(w_i(c))\,dp(c) \\
          &\le C+2\lim_{\mathscr U} I_n(F:G\mid Z)<\infty .
 \end{aligned}                                                      \tag{4}
$$
这里信息取自然对数。最后一步用[标签熵 (9)](label.md#支撑按行分类)，在间隙相对较小时，穿带真角界仍可取依赖该宽度比的有限常数。

对任意 $\Phi:M_d\to\mathcal R(F),\Psi:M_e\to\mathcal R(G)$ 的有限输出，分别记用两份物理读数及两份单次磁压缩读出的联合态为 $\rho,\sigma$。有
$$
                \boxed{\qquad D(\rho\Vert\sigma)\le H(p_i).\qquad}   \tag{5}
$$
事实上对第二份读数用 $E$ 后的态就是 $\sigma$。由 (1) 及 $P_i$ 与 $\Phi$ 对易，$\sigma$ 也是用原来的两份物理读数和密度矩阵 $\sum_i|P_i\Omega\rangle\langle P_i\Omega|$ 得到的态。真空相对该密度矩阵的相对熵恰是 $H(p_i)$，用数据处理即得 (5)。该证明可以在所用的可分支撑上进行。只需第一份输出和 $P_i$ 对易，不需要两个物理读数都与它们对易。特别地，(5) 不能用一份距 $G$ 更远的半面所给的标签任意替换，除非第一份读数仍和新投影对易。

若在一份给定几何中至多有 $m$ 个编号，则在 $\mathcal R(G)$ 上还有完全正序下 $E\ge m^{-1}\mathrm{id}$。确实在每一矩阵放大上对正算子 $Y$ 和任意向量 $v$ 用
$$
       \|Y^{1/2}v\|^2\le m\sum_i\|Y^{1/2} P_i v\|^2
                     =m\langle v,E(Y)v\rangle .
$$
对这份完全正序上界不必限制第一份读数的位置。这里没有用有限的标签熵推出编号数有限。

## 磁投影在全局磁代数的中心

记 $\mathcal V_\infty$ 为物理空间上由所有磁楔提升生成的代数，可只取四个坐标方向的楔。则
$$
                     \boxed{\qquad p_{\rm m}\in Z(\mathcal V_\infty).
                               \qquad}                              \tag{6}
$$
中心性中的对易是提升的定义。需要证明投影本身属于代数。

取 $G_j$ 逐渐覆盖整面的正方形，另取 $F_j$ 为同一法向且离 $G_j$ 的距离除以其边长趋于无穷的半面。可在每一步选到正则参数。将相应第一编号的投影记为 $P^{(j)}_1$。则
$$
                            \omega(P^{(j)}_1)\longrightarrow1 .     \tag{7}
$$
设该步的距离比为 $R$，令 $f$ 是任意有限个编号之并的指标。它在磁空间属于 $\mathcal A\cap\mathcal B$。按 $\mathcal B$ 取仅依赖 $G_j,Z$ 的有界原格代表，在[固定真盒的预测 (6)](../hitting/support.md#对固定真盒的预测补读任意远端的费用)里给定 $Z$、补读 $F_j$。若先补更大的远端，再条件回 $F_j,Z$ 即可。因为按 $\mathcal A$ 的读法补入后已读出 $f$，故
$$
          E|f-E[f\mid\mathcal C]|\le C_\epsilon R^{-\Delta+\epsilon}.
$$
常数与所取的编号之并无关，几何按 $G_j$ 的边长换单位。将前 $l$ 个编号各以独立概率 $1/2$ 选入，先按选择求均值，再令 $l\to\infty$。左侧极限为
$$
                        \tfrac12\int(1-\sum_i w_i(c)^2)\,dp(c).
$$
因 $\sum_i w_i^2\le w_1$，固定 $0<\epsilon<\Delta$ 即得 (7)。

取一枚有界窗内的物理算子 $Y$。当 $j$ 充分大时，(1) 中第一项为 $P_1^{(j)}Y P_1^{(j)}$。其余项作用真空后的平方范数至多为 $\|Y\|^2(1-\omega(P_1^{(j)}))$。因此
$$
             \|P_1^{(j)}Y\Omega-p_{\rm m}Y\Omega\|
                      \le 2\|Y\|\sqrt{1-\omega(P_1^{(j)})}.
$$
局部制备张成稠密，故 $P_1^{(j)}\to p_{\rm m}$ 强成立，得 (6)。这个极限不要求各步的第一投影相互嵌套。

若有界窗内的物理算子 $Y$ 与全局提升的磁代数对易，则 (1) 给 $Y=E(Y)$，故已在磁代数中。其在磁空间上的限制为标量，因为全局磁网不可约。由包含该窗的楔上真空分离性知 $Y$ 本身也是标量。这里没有假定 $\mathcal V_\infty$ 在 $\mathcal K_{\rm loc}$ 上不可约。要将 (6) 变成两空间相同，仍须证明该中心没有区分真空和余部的投影。
