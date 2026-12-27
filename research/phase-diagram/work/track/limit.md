# 直臂的整轨积分和两端共形

研究推导，待复核。采用[假想带与活动磁紧流](orbit.md)、[开区和光面](light.md)及[运动管与短词](arm.md)的 L、R。再使用一项原格输入。

* **S**。真实量子整面有原单元[固定角的局部输运 (1)–(2)](../../../ising-to-o-n/work/xy-cft/secant/local.md#结论)。这里只需在两个标签均为零的平滑试验取一份 $\varphi\ge0$，紧支、总质量一。

以下得到[两端条件 (T)](../enhancement/estuary.md)，从而与假想带冲突。为免先要求某个具体磁场收敛，直臂下界、角势输运和轨道取等分别使用。

## 总量

写
$$
     h(P)=\lim_{v\downarrow0} q_v(P)-z(P),\qquad
               E=\{P:h(S_tP)=0\text{ 对所有 }t\in\mathbb R\}.
$$
$q_v(P)=e_P(v)/v$。R 保证固定 $v>0$ 时 $q_v,z$ 连续，可用各场的充分晚实现作对角选择。由凹性及[短词 (1)](arm.md)知 $h$ 非负下半连续，可为正无穷。

原格写 $F_v(t)=E_{e^t}(v e^t)/v,\ X(t)=e^t i(2e^t)$。用[两标签记号](../../../ising-to-o-n/work/xy-cft/selection/transport.md#读数)，$M(t,b)=[H_b]_t$ 是由开角平均、幂平均再作平滑的势。S 在舍去另两项非负工作量后给
$$
 \begin{aligned}
  |M(t,b)|&\le C_b,\quad \partial_{\log b} M\ge0,\\
   (\partial_t-c\partial_{\log b})M(t,b)
       &\ge \pi\int\varphi(x-t)[F_v(x)-X(x)]\,dx-C b^{1/32}
                  \qquad (b^{1/16}\le v\le1).
 \end{aligned}                                                     \tag{1}
$$
取 $v_k=e^{-k},\ b_k=\eta e^{-16k}$，$\eta$ 充分小，$k\ge k_0$。沿时间长 $D>16/c$ 将角从 $b_k$ 对数线性降到 $b_{k+1}$，导数由 (1) 从下控制，取 $v=v_k$。由[短词的全尾下界](arm.md#等末端和四步词)，每段在送时间至无穷后至多损 $CD(v_k^\gamma+\sqrt{v_k})$。对每个固定 $j$ 从 $t-D(j-k_0)$ 出发，先送 $t\to\infty$。初值有共同下界，沿途损失可和，另一方面上界由开角单调，
$$
                  \sup_{j\ge k_0}\limsup_{t\to\infty}|M(t,b_j)|<\infty .
$$
不需在一列原格点上同时压低所有开角。

取 $s_i\to\infty$ 实现 $P$，在 $s_i+I$ 上积分 (1)，$I$ 为任意紧区间，固定 $b=b_j$ 且 $v\ge b_j^{1/16}$。先送 $i$，R 给 $F_v(s_i+t)-X(s_i+t)\to q_v(S_tP)-z(S_tP)$ 在紧区间一致，因移动格距也适用。由上式，平滑后在 $I$ 的积分至多 $C+C|I|b_j^{1/32}$。送 $j$，再送 $v\downarrow0$，用单调收敛，最后将 $I$ 放大到整轴，有
$$
               \boxed{\quad \int_\mathbb R h(S_tP)\,dt\le C .\quad}   \tag{2}
$$
这是[总增量第一行](../../../ising-to-o-n/work/xy-cft/secant/flow.md#总量与径向极限)的两标签重合版。每条轨道在任一端的每个聚点必在 $E$。否则在该聚点的某固定时间移后有严格正的下界，下半连续性给反复出现的固定正宽时段，与 (2) 冲突。$E$ 本身闭且伸缩不变。

## 在零缺额的整个轨道上取角上界

固定 $P\in E$ 及实现。每个物理半径 $R$ 的缺额 $h(S_{\log R}P)/R$ 都为零。在**同一份网**上有下列两项。

1. 对 $k=(1-\epsilon)/R$ 的两根恒速开臂，各长 $L$，在原盘上的条件信息至多 $C L\sqrt\epsilon/R$。用[重复同向词](../../../ising-to-o-n/work/xy-cft/screening/repeat.md)和[末端试验 (3)](../../../ising-to-o-n/work/xy-cft/screening/gap.md#同一份网的末端试验)，所需运动表已在[短词](arm.md)同一构造中取得。先固定严格速度，用步长趋零的脉冲逼近，紧内的有限矩阵逐个测试，按信息差的下极限传到恒速臂。再按[圆盘四角 (7)–(8)](../../../ising-to-o-n/work/xy-cft/armmotion/end.md#四个模群)取两翼，临界速度时先截翼。图传播、两侧共同循环开盒、开区内矩阵和厚环分裂由[光面](light.md)和[精确盘对偶](arm.md#三份物理输入)给出。故同文两种几何极限与四模关系在物理网成立。放开截断只取开片的递增并，给出所有半径和所有指定左右改动的四角等式。
2. 对[射线记号](../../../ising-to-o-n/work/xy-cft/surplus/ray.md#射线与半径)有 $\mathcal F(T(d,a,b))=\mathcal F(C(d,a))$，一切 $a,b>0$。用同一运动表的[单点试验](../../../ising-to-o-n/work/xy-cft/surplus/trial.md)，仍只需实际开臂和单侧费用。该页的平移剖面为紧支改动，故[次二次剖面](light.md#直边开口)足够。射线证明要求一列 $R\downarrow0$ 还满足 $T(0,2R,2R)$ 从较大参数取交不变。由[内矩阵的可分性](../../../ising-to-o-n/work/xy-cft/screening/matrix.md#结论)，递增代数的这项右跳至多可数。选取余下半径，所用强极限和半侧模群证明只读该处的代数输入。

由此可用[有界逆剖面](../../../ising-to-o-n/work/xy-cft/fixed/ceiling.md)、[两块抛物线换盘](../../../ising-to-o-n/work/xy-cft/fixed/height.md)及[实际楔角平均](../../../ising-to-o-n/work/xy-cft/surplus/rigid.md#一条角上界)。纯二次切口的对偶和截锥一阶矩用[正二次首项](light.md#正二次首项)。对内部实测试，剖面取交并时模读数可加，贴到双锥时先取高度截断再按换盘式去掉。外楔的模酉保持磁空间，角平均消去推进生成元，只余时间能量。因此对光滑实磁窗及实的迹场时间导数窗均有[轴上界 (1)](axis.md#角上界所需的向量)，可以取任意 $a,Y$ 大于时间支撑半径。实空间包含用[连通单次压缩 (3)](light.md#连通开区的磁压缩)。磁窗还可将模对数换成全磁词或一次轴窗实闭空间的形式，由实图投影单调性及空间窗缩点的下半连续性得到。

## 两次使用轴窗

先用一次磁窗。从[二点轴判据 (2)](../../../ising-to-o-n/work/xy-cft/fixed/axis.md#只读时间轴的试验)取同一枚 Fourier 变换严格正的实偶光滑窗。对每次伸缩后的窗，令 $c=(a+Y)/(a+b)$ 按反正弦分布，平均 $ab/(a+b)$ 距 $(a+Y)/2$ 仅 $Y^2/(2(a+Y))$。故角上界给出该判据。其[连续标量](../../../ising-to-o-n/work/xy-cft/fixed/axis.md#连续的标量) $D$ 在 $E$ 的每条轨道上不减，任一正步取等则为纯幂二点或纯白噪声。此处谱的累计界和二点位移测度的上下估计由[活动磁幂](orbit.md#聚点与磁核)给出，排除后者，且纯幂维数 $1/2<\Delta<3/4$。对纯幂二点的场，全磁词实空间仍有上界，[单窗传全词](../../../ising-to-o-n/work/xy-cft/fixed/word.md#结论)使用的整向量、Gevrey 强局域及配对无接触均在[连续磁场](orbit.md#对角反射至全部空间旋转)适用，故这些取等场共形。

对 $P\in E$，$D(S_sP)$ 在 $s\to+\infty$ 有有限极限。由紧性，取其任一场律聚点 $Q$，则 $D(S_tQ)$ 对所有 $t$ 取该值。所以轨道闭包中至少有一枚共形场。最后在原来的 $P$ 上用[迹的时间导数](axis.md#四次权的解析曲线)，该场本身也共形。由 (2)，任一 $P$ 的两端聚点都具此性质，正是 (T)。这里没有假定 $\mathcal D_N$ 连通、指定磁场全列收敛或整个物理空间由磁场生成。
