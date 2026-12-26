# 单独一簇磁荷的绝对振幅与真实磁通

**研究推导，待复核。** 取[任意远距簇](packet.md#结论)的参数和单位荷平台条件 (H)。在每个充分细的固定层，先把补偿荷送到无穷远。由此对每份有限点表，包括总荷非零的点表，都有一份正的绝对振幅及归一的真实磁通律。以下保留实际的整数总荷，不使用非整数点荷算子。

## 固定层的操作

固定层号 $N$ 取[单侧真空](../current/layer.md#结论)。记 $Y_{n,N}(x)=\mathcal Z_{n,N}e^{in\theta_x}$，$A_{n,N}$ 是其不变投影的模。由 (H) 对充分大的 $N$ 有 $A_{1,N}>0$，故该层每个整数 $n$ 都有 $A_{n,N}>0$，可由[平台子群](../match/plateau.md#每层的不变投影)或[双副本增幅 (4)](../gauge/duplicate.md#扇区与源)得到。相应不变相位记 $U_n$，$U_n U_m=U_{n+m},\ |U_n|=1$。

取任意一簇 $Q=\sum_{j=1}^m n_j\delta_{p_j}$，总荷 $l=\sum_j n_j$。置
$$
       \mathcal A_N(Q)=
            \mathbb E\Big[\prod_j Y_{n_j,N}(p_j)\,\overline U_l\Big] .
$$
这里 $U_0=1$，期望取[对偶角表示](../lattice/maxwell.md#定理一有涡线代价的-villain-权)的正概率。特别 $\mathcal A_N(n\delta_p)=A_{n,N}$，中性时 $\mathcal A_N(Q)=\widehat z_N(Q)$。设 $q_y=Q-l\delta_y$，则
$$
 \boxed{\qquad
      \mathcal A_N(Q)
              =\lim_{|y|\to\infty}\frac{\widehat z_N(q_y)}{A_{l,N}}>0.
       \qquad}                                                      \tag{1}
$$
并且按带荷配分归一后，真实单位磁通 $X=*F/(2\pi)$ 有一份极限概率 $\Pr_{N,Q,\infty}$，满足 $\partial X=Q$。该式在无限格的有限坐标上读。没有在有限周期上强令一份非中性散度。

确实，[单点反荷极限 (1)](../diagonal/outward.md#任意方向的极限)的证明给 $Y_{-l,N}(y)\rightharpoonup A_{l,N}\overline U_l$ 于角律的普通二阶空间。故在混合角期望中保留 $\prod_j Y_{n_j,N}(p_j)$ 及实际真面的有限窗特征函数即可。具体对有限支撑实或复测试 $v$，
$$
        \mathscr D(v)=\exp\{-(v,c(D\theta-2\pi k))-c(v,v)/2\},\qquad
                       c=e^2\epsilon/(4\pi^2),
$$
梯度 $D\theta$ 按[整数键的读法](../match/remote.md#把不变角色留在端上)，内积双线性。右端的 $\mathscr D(v)$ 是角端表示真面特征函数的乘子。对每份固定支撑及复参数紧集，$\mathscr D(v)$ 连同全部固定阶导数都连续映入二阶空间。因此
$$
      \lim_{|y|\to\infty}
           \frac{\widehat z_N(q_y)}{A_{l,N}}
                      \mathbb E_{q_y} e^{i(v,X)}
         =\mathbb E\left[
           \left(\prod_j Y_{n_j,N}(p_j)\right)\overline U_l \mathscr D(v)\right].
                                                                    \tag{2}
$$

说明 (1) 的正性。取固定辅助对偶点 $p_*$，把 $q_y$ 写成 $Q-l\delta_{p_*}$ 加 $l(\delta_{p_*}-\delta_y)$。对两份中性表 $p,p'$，由[双副本 (4)](../gauge/duplicate.md#扇区与源)及 $z_N(p-p')\le1$，
$$
                  z_N(p+p')\ge z_N(p)^2 z_N(p')^2 .
$$
固定层每张固定中性表有严格正裸配分比，由[有限串表达](../lattice/gap.md#矩形四点的两种分组)即知。第二份在远距有正平台，故左边也有正下极限。点乘子只需在固定层为有限正数。由 (2) 在零点的值即得 (1)。再以 (1) 归一，有限维特征函数的连续性定理与投影相容性给出所称正律。所有有限位置、所有阶的真实磁通指数矩均随之收敛，因双倍剂量有一致界。

还可以取任意固定整数 $e_1,\ldots,e_s$ 满足 $l+\sum e_i=0$，将这些补偿荷**逐个**送到无穷远。每次使用上述二阶弱收敛，已取得的不变相位是模一乘子。得到
$$
      \frac{\widehat z_N(Q+\sum_i e_i\delta_{y_i})}
                         {\prod_i A_{e_i,N}}
                \,\mathbb E_{Q+\sum_i e_i\delta_{y_i}}
                         e^{i(v,X)}
        \ \longrightarrow\
               \mathcal A_N(Q)\mathbb E_{N,Q,\infty}e^{i(v,X)} .    \tag{3}
$$
这是在各个固定层的顺次极限，用 $U_{\sum e_i}=\overline U_l$。若 $l=0$，归一律就是原中性带荷概率。

## 单簇大荷

现在 $N,L\to\infty$ 相对速度任意，取固定个数的 $n_j/L^2\to b_j\ne0$，$\epsilon p_j/L\to z_j$，各 $z_j$ 互异，允许整体平移。$\rho=\sum_j b_j\delta_{z_j}$ 的总量任意，甚至在 $\rho$ 中性时也允许 $l=o(L^2)$ 不为零。以每个固定层已取完 (1)–(2) 的 $\Pr_{N,Q,\infty}$ 读取 $V(F)=L^{-3}J_N(F(\cdot/L))$，置
$$
            \Xi_{N,Q,\infty}
                     =\mathcal A_N(Q)\operatorname{Law}_{N,Q,\infty}(V).
$$
则此有限测度满足速度 $L^3$ 的强缓增分布大偏差，费用为[单簇绝对费用](packet.md#非中性的单簇费用) $\mathcal E_{\rho,t}$。对实 Schwartz 窗 $F$，
$$
 \boxed{\quad
       \lim L^{-3}\log\int e^{L^3v(F)}\,d\Xi_{N,Q,\infty}
                =\max_v\{v(F)-\mathcal E_{\rho,t}(v)\}.
       \quad}                                                       \tag{4}
$$
特别 $\lim -L^{-3}\log\mathcal A_N(Q)=\min\mathcal E_{\rho,t}$。归一概率以该最小值平移费用，实倾斜后亦然。

**证明。** 先由[任意距离交换 (1)](../wallfield/join.md#结论)及[绝对远距常数 (5)–(7)](amplitude.md#真实平台的读法)，在 (H) 下已有
$$
             \lim_{N,|m|\to\infty}
                     -|m|^{-3/2}\log A_{m,N}=\Psi_t(1).
                                                                    \tag{5}
$$
该页的两种交换输入都由所引 (1) 给出，其中定标、质量、轴向分母完全一致。在 (3) 取两枚补偿荷
$$
      e_1=\lfloor a L^2\rfloor,\qquad e_2=-l-e_1,\qquad
                a>1+\sum_j|b_j| .
$$
两者都有非零的宏观极限，故 (5) 同时适用。取其位置序列与主簇及彼此相距除以 $L$ 都趋于无穷。按[远距簇大偏差 (1)](packet.md#结论)，先只投影到主簇。其余两份场的边缘化在费用上加上各自的最小值，而一枚点的最小值为 $\Psi_t(\lim e_i/L^2)$。由 (5) 和[单荷的精确齐次性 (1)](amplitude.md#单荷常数与壳费用)，除以两枚 $A_{e_i,N}$ 后这些最小值恰消失。所以对任意这样的有限位置列已经有 (4) 和相应的强闭集上界、开集下界。

把 (3) 的顺次极限传给这些结论。对给定 $N,L$，可以在任意有限批紧支实窗上，选足够远的两补偿点，使相应指数矩连同 (3) 的定标因子趋于目标正数，要求相对误差小于 $1/L$。这是固定层固定表的 (2) 逐点应用，先选外极限的位置，再选内极限的位置。令每个指定的距离至少为 $L^2$，仍然可行。于是 (4) 对紧支实窗成立。

对于包含目标读数的有限坐标开集 $O$，先在内部取一个闭球 $B$，使目标值严格在球内。由固定层的特征函数收敛，(3) 左侧相应有限测度在该闭球上的顺次上极限至多为右侧的球质量。故可选每个距离仍至少 $L^2$ 的对角位置，使 (3) 左侧球质量至多为右侧 $O$ 的质量加 $e^{-L^4}$。对这些位置用远距簇的球内开集下界。若目标费用有限，减去 $e^{-L^4}$ 不改变速度 $L^3$ 的对数下界。得到各有限坐标的开集下界。

对[远窗与拓扑](packet.md#远窗与拓扑)中任意平移的紧支光滑实窗上界，也可沿上述选择相对误差的对角位置传递。若在该窗族中失去一致性，逐层取违例窗后再选两补偿点，即与该页的一致上界矛盾。故有相同的强指数紧性。各层极限概率的场是缓增分布，因固定层在 (2) 除以正数 $\mathcal A_N(Q)$ 后，任一单边的实指数矩上界与边位置无关。由[实压强延拓](../failure/tail.md#拉普拉斯公式)和[有限坐标的传递](../failure/tail.md#从有限坐标到好率)完成 (4) 及两套集合界。

## 真实单极和大正质量

在只有一枚 $n/L^2\to b\ne0$ 时，按[唯一极小场](packet.md#单点的唯一极小场)，$\Pr_{N,n\delta_0,\infty}$ 下 $V$ 以速度 $L^3$ 指数集中到 $g_b(y)=by/(4\pi|y|^3)$。这给真实单极在自身大荷尺度上的确定场。若先对固定 $n$ 沿有序实现列去掉格距，再送 $|n|\to\infty$，由[平台的连续传递](../match/phase.md#点荷的有序判据)有
$$
                 \lim_{|n|\to\infty}
                     |n|^{-3/2}\log a_n(t\sigma)=-\Psi_t(1).
$$
固定荷的反荷极限真实磁通律若按这些实现列取聚点，则 (4) 和大偏差同样由对角位置法传递。这里固定荷的聚点紧性可由 (2) 的不变角色表示、[真实磁通实源界 (2)](../match/remote.md#任意位置的一致指数界)以及 $A_{n,N}\to a_n(t\sigma)>0$ 得到。具体将一枚远处反荷与本点配对，任何固定测试在送远以前已可使用该实源界，常数与端距无关。取极限后对上述局部 Fourier 测试给统一指数矩，按[局部 Fourier 展开](../failure/tail.md#角频率与强拓扑)得到紧性。

最后先固定 $t$ 取上述大荷极限，再令 $t\to+\infty$。由[径向主项 (6)](hot.md#径向有限部分)，
$$
    \lim_{|n|\to\infty}|n|^{-3/2}\log a_n(t\sigma)
       =\frac{\alpha}{2}\big(\log t+\gamma_{\rm E}-\log 2\big)
                                   +O(t^{-1/24}\log^k(2+t)).
$$
此处 $t$ 是物理质量平方增量。没有声称此式允许任意速度同时送质量与荷数。
