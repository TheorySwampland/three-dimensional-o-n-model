# 取根以前消去深度增长的平移差

**研究推导，待复核。** 采用[有限深度整胞递推](rectangular.md#加上一层)、[局部根的深度差](increment.md)及[换格长来源的收敛](affinesource.md)。在[正驻定谱](stationarypacket.md)的基点 $Q$ 及共同充分小的实参数域上，给定预定 $u>2$ 后，用[固定高矩收缩](packetmoment.md)，壁参数与最深层数无关。以下按标准有限群平均，$C_p$ 表减去 $p$ 均值。

## 结论

写 $F_\nu$ 为[局部左端点](rectangular.md#三个左端点)的报告预测，$B_\nu$ 如[来源 (1)](affinesource.md)。定义
$$
        H_0=C_p F_0,\qquad
        H_{\nu+1}=\mathcal P H_\nu+C_p B_\nu .
$$
有 $H_\infty$ 和 $B_\infty=\lim B_\nu$，使
$$
 \boxed{\begin{aligned}
       \partial H_\nu&=\partial F_\nu,\qquad
       H_\infty=\mathcal P H_\infty+C_p B_\infty,\\
       \|H_\nu-H_\infty\|_u
             &\le C e^{-c\nu},\qquad
       \|(1-\Pi_r)H_\nu\|_u+
           \|(1-\Pi_r)H_\infty\|_u\le C e^{-cr}.
 \end{aligned}}                                                     \tag{1}
$$
每个有限 $\nu$ 的 $F_\nu-H_\nu$ 是常数加三份整格平移差，其原函数的 $u$ 阶矩和指数空间尾的前常数至多 $C e^{C\nu}$，允许减小指数。这里的 $H_\infty$ 仍然只处理局部零场项。

## 低层有共同左逆

用有限带 $J$、$\mathcal E$ 和提升 $U$ 如[整胞谱 (1)](stationarypacket.md#结论)。在去真空的 $\mathcal E$ 上有
$$
                |z|\le C\|\partial U z\|_1 .                         \tag{2}
$$
先在 $Q$ 用[根梯度的单射](../pruning/relevant.md#结论)。对不同本征值之和，若根梯度为零，[整个梯度商](../modulus/letter.md#商上的作用)使传任意多步后仍为零。按本征值的不同幂次分离各项即得。故存在有限组有界柱作为根梯度的检测，矩阵有左逆。

直接用一份在 $Q$ 处取满秩的有限组不变柱 $f_j$，将 $J f_j$ 在整个低带作为基。其 Gram 矩阵和 $b^{3-D}$ 的矩阵在 $Q$ 连续，因在固定球缩放下的反射配对可用[真正的局部核](magnetickernel.md#真实核的收缩)的有限重启一致逼近，低带和补带之间有共同的空档，可用连续谱截断。有限群不变重数不变，也可对带内的群作用矩阵在固定有界磁测试上读值后取迹。由此右逆 $B_0$ 在这些坐标中可选固定半径，系数连续。以它作[提升级数](stationarypacket.md#结论)，每个固定次数的预测在有限柱上连续，用完整报告环及正底先截到固定大盒即可。尾项按共同的二阶层权衰减，故取根以后固定检测柱仍连续，得 (2)。这里准许三次窄带本身分裂。


## 深度差的高低层

先对每个有限 $\nu$ 考虑普通平移差。对任一可用的 $V$，
$$
   \mathcal P^k(\tau_{e_\alpha}-1)V
        =(\tau_{e_\alpha}-1)
          \sum_{\substack{e\in J_{b^k}\\e_\alpha=-(b^k-1)/2}}
                        \mathcal L^k\tau_e V .
$$
按[面上的求和](../trial/flux.md#势的分解)，一个方向望远镜即可。于是 $C_p F_\nu-H_\nu$ 是有限个此类项之和。原输入 $F_j$ 及由它作有限位移再预测的项，在 $2u$ 阶及相应指数尾至多 $C e^{C j}$，由[粗界](increment.md#固定物理网格增加最深一层)及完整报告环得出。作上式的 $k$ 次预测仅用终端一条完整环，先截局部及截幅，故在 $u$ 阶仍有同型上盖。总数 $O(\nu b^{3\nu})$ 可并入前常数。这给出了所述原函数，特别有第一条根等式。

令 $A_\nu=H_{\nu+1}-H_\nu$，$Q_{>}=\operatorname{id}-UJ$。由高低层的交换性，
$$
       Q_> A_\nu=\mathcal P^\nu Q_> A_0+
               \sum_{l=0}^{\nu-1}
                  \mathcal P^{\nu-1-l}Q_> C_p(B_{l+1}-B_l).
$$
这里 $Q_>$ 在相应高矩和指数层尾上的费用共同有界。确实 $J$ 在二阶层权上有界，$U$ 在[指定固定高矩](packetmoment.md#合成与空间尾)下有共同指数尾。先以 $4u$ 为上面每一份输入的矩阶。在 $u$ 阶输出，用该文 (1) 得
$$
                    \|Q_> A_\nu\|_u\le C e^{-c\nu}.
$$
对每个 $k$ 次预测的输出层尾，仍有粗界 $C b^{3k} e^{-c_0 r}$，因为投影以后的输入在 $4u$ 阶有共同指数尾，预测一次到终端即可。故对各个第 $r$ 层的 $Q_> A_\nu$ 可用 $C e^{C\nu-c_0 r}$ 和上式的较小者，上盖为 $C e^{-c'(\nu+r)}$。特别 $\|\partial Q_> A_\nu\|_1\le C e^{-c'\nu}$。而 $\partial A_\nu$ 自身按[局部根的指数差 (1)](increment.md#固定物理网格增加最深一层)同样指数小。由 (2) 得 $|J A_\nu|\le C e^{-c''\nu}$，故 $A_\nu$ 在 $u$ 阶各层具有同样的双指数上盖。求和及 $\|\mathcal P\|_{u\to u}\le b^3$ 给出 (1)。

(1) 用的是同一份低层和同一份右逆。尤其在完整的三次共振带上，没有除以 $1-b^{3-\lambda}$。这也是先处理 $A_\nu$ 而不先对未相减的来源解常列方程的原因。
