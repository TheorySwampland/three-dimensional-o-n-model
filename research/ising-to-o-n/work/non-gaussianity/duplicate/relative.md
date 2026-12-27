# 合并图上的相对定向与有界单位流

**研究推导，待复核。** 接[两组外腿](gate.md)与[相邻边正分部](incidence.md)。本页的单位流逐条边副本都在 $[-1,1]$ 内。其平方给真实过边次数的边缘，读位时还可以保留两份合并的振幅。两组外腿同时出现时，亏损本身是一枚相对定向的预测二阶矩。

## 有限的定向试验

有限零场四分量铁磁单位球面图，分成 $X,Y$ 两个二维块。用一对或两对外腿，每块至多一对。每对外腿采用块内点积 $P_\tau=s^\tau_{a_\tau}\cdot s^\tau_{b_\tau}$，相当于[正分部](incidence.md)中两根同块单色腿。允许非负端窗。各块共同转动不改变逐点振幅及各块的合并重数，故这两种端腿用于相应读数时确实相同。

用两份独立球面图，每对外腿可以都在第一份，也可以都在第二份。对每一对独立地将两种放法相加。保留 $\Gamma$ 即每块每条真边的合并重数及外点。每条副本单独编号，展开仍除以总阶乘。把每对外腿画成一条另加的边 $f_\tau$，不收耦合常数，不除阶乘。重合外点时保留有编号的两根半边。令
$$
     \sigma_e=\begin{cases}
       +1,&e\text{ 在第一份的 }X\text{ 块或第二份的 }Y\text{ 块},\\
       -1,&\text{其它情形}.
     \end{cases}
$$
这同样定义在外边上。各点给定两份 $X$ 平方振幅的无序对，排序号 $\epsilon_i=+1$ 表示第一份较大。各半边 $h$ 乘的半径因子为 $c_h+s_h\epsilon_i\sigma_e$，$c_h,s_h$ 如[逐点积分](incidence.md#半边选择与逐点独立积分)。以如下非负分解引入各点的激活半边集 $L_i$，
$$
                c_h+s_h\epsilon_i\sigma_e
                      =(c_h-s_h)+2s_h\,\mathbf1_{\epsilon_i=\sigma_e}.
                                                                    \tag{1}
$$
取后一项即激活，一枚外腿也可激活。

给各块合并图的全部副本包括外边任选参考定向。以 $u_e=\pm1$ 给出相对参考方向的实际定向。令 $\mathcal E$ 为两块分别在每一点入度等于出度的所有定向。给定 $L$，只记录同一点任何两枚激活半边所属边的 $u_eu_g$，包括两块之间的乘积。写 $o=o_L(u)$，$\mathcal E_o=\{u\in\mathcal E:o_L(u)=o\}$。有下列抽样法。

* 给定 $\Gamma$、无序对及 $L$ 后，取 $o$ 的概率正比于 $|\mathcal E_o|^2$。
* 在同一 $\mathcal E_o$ 内独立等概抽取 $u,v$，置 $\sigma_e=u_ev_e$。每个非空 $L_i$ 上，$\epsilon_i$ 等于其中任一边的 $\sigma_e$。没有激活半边的点另抽独立公平号。
* 若只给定 $\Gamma,L,o$，则各点无序对相互独立，在两份独立均匀振幅平方的无序对上乘本点各半边在 (1) 选择的 $c_h-s_h$ 或 $2s_h$ 再归一。

确实每条边的角差余弦按两种定向展开，各付 $1/2$，角积分要求每一份图在每块分别守恒。这等价于 $u$ 及 $v=u\sigma$ 都在 $\mathcal E$，因为同一点的两份散度为合并散度与乘上 $\sigma$ 后散度的半和、半差。平均 $\epsilon_i$ 时每个非空 $L_i$ 要求相应 $\sigma_e$ 全相等，另付 $1/2$。这恰要求 $o_L(u)=o_L(v)$。故各定向对等重，证得上述三条。这一步与[两套方向](../schur/dual.md)的变元相同，多保留了 (1) 产生的本点资料。

称 $\Gamma,L,o$ 和无序对为资料 $\mathcal C$。在 $\mathcal E_o$ 上的等概平均记为 $[\,\cdot\,]_o$，则任意边表 $J$ 都有
$$
          \boxed{\quad
           \mathbb E[\prod_{e\in J}\sigma_e\mid\mathcal C]
                                  =[\prod_{e\in J}u_e]_o^2 .
          \quad}                                                     \tag{2}
$$
奇次为零，因为全体定向一起反转不改记录。此处没有给出单独一条边的实际定向。

## 一个标记

先仅在块 $\tau$ 放一对外腿，端点规范使 $\langle P_\tau\rangle=1$。上面交换两种放法后的总质量为二，除以二，称所得期望为 $\mathbb E_*$。对所有边副本令
$$
                j^\tau_e=[u_{f_\tau} u_e]_o .
$$
$|j^\tau_e|\le1$。含外边在内逐点守恒，且 $j^\tau_{f_\tau}=1$。故在取外边由末端指向首端的参考定向时，去掉外边后它在该块是首端到末端的单位流，在另一块是无源流。每点已激活的全部半边上的 $|j^\tau_e|$ 相同，记为 $b_i^\tau$，空时记零。

写 $D_i=2|X_i|^2-1,\ U_i=D_i+D'_i,\ t_i=|D_i-D'_i|$。在[边与点标记](incidence.md#两种标记和两类边)中，以下 $F$ 可读全部无序对及 $\Gamma$，
$$
   \boxed{\begin{aligned}
      \lambda^\tau_{E\kappa}(F)
          &=\mathbb E_*\!\left[F\!
                     \sum_{e\text{ 在真键 }E\text{ 的 }\kappa\text{ 块}}
                                                   (j^\tau_e)^2\right],\\
      \nu^\tau_i(F)&=\mathbb E_*[F\, t_i (b_i^\tau)^2] .
   \end{aligned}}                                                    \tag{3}
$$
这里 $\tau,\kappa$ 用块名标出，$X,Y$ 分别为正负。首式将 $\Delta n$ 写成逐个副本的号，因端腿放在第一份，按所属块的号规定要乘 $\sigma_{f_\tau}$。全体副本对换使两份端腿放法的该乘积相同。次式同理，$\Delta D_i=\epsilon_i t_i$，若 $L_i$ 为空则 $\epsilon_i$ 的均值为零。用 (2) 即得。

特别在第一行忘去分块后，两块上的流平方合计按[真实过边公式](incidence.md#忘掉分面后的共同边缘)给出普通磁桥的平均过边次数。第二行还给一个逐点一次测试的简化。写 $m_j=\mathbb E_*[U_j\mid\Gamma,L,o]$，$r_i$ 逐点一次且不读 $i$ 时，
$$
                 \nu^\tau_i(r_i(U))
                      =\mathbb E_*[t_i(b_i^\tau)^2 r_i(m)] .          \tag{4}
$$
这只用上述逐点独立积分，不要求把真实汇总表给判别。若 $I$ 远离端腿，更只需 $\Gamma,L$ 在 $I$ 内给出的半边类型和激活数来计算 $m|_I$。这是不同于[半边净数](halfedge.md)的另一份表示。

## 两个标记

现在 $P=P_X,\ Q=P_Y$ 都出现，记 $A_\Gamma,B_\Gamma,D_\Gamma$ 如[奇偶公式](gate.md#分开与同图)。把四种端腿放法相加后再除以二，记所得未归一测度为 $\Omega$，故
$$
        \Omega(\Gamma)=A_\Gamma+B_\Gamma,\qquad
        \Omega(1)=\langle P\rangle\langle Q\rangle+\langle PQ\rangle .
$$
记 $j^X_e,j^Y_e$ 如上，并令 $c=[u_{f_X}u_{f_Y}]_o$。则
$$
         \boxed{\quad \int_{\Gamma} c^2\,d\Omega=D_\Gamma .\quad}       \tag{5}
$$
因为两份分开时 $\sigma_{f_X}\sigma_{f_Y}=+1$，两份在一起时为负。对在两张分面合并表上选择的任意两个边副本 $e,g$ 还总有
$$
           (j^X_e)^2+(j^Y_e)^2\le1+|c|,\qquad
           |j^X_e|+|j^Y_g|\le 1+|c|
           \quad\text{若 }u_eu_g\text{ 已由 }o\text{ 确定}.           \tag{6}
$$
首式是两个单位向量 $u_{f_X},u_{f_Y}$ 的 Gram 上界。次式因为 $u_g=\pm u_e$，同时调整两端号后，左边至多 $[|u_{f_X}\pm u_{f_Y}|]_o$。它适用于任何由一串激活半边关系连接起来的两边。因此即使根据 $\mathcal C$ 选取这样一对，超过一的量的平方积分仍至多总亏损。

对 $\tau=X,Y$ 以 $\bar\tau$ 表另一块，定义
$$
 \begin{aligned}
    N_i^\tau(F)&=\tau\langle P_\tau(P_{\bar\tau}+P'_{\bar\tau})
                                                 \Delta D_i\,F\rangle,\\
    L_{E\kappa}^\tau(F)&=\tau\kappa\,\langle P_\tau(P_{\bar\tau}
                       +P'_{\bar\tau})\Delta n_{E\kappa}\,F\rangle ,
 \end{aligned}
$$
其中 $\tau,\kappa$ 在系数处仍取正负号。对真边和各点有
$$
   \boxed{\begin{aligned}
    N_i^\tau(F)&=\int F\,t_i(b_i^\tau)^2\,d\Omega,\\
    L_{E\kappa}^\tau(F)&=\int F\!
                  \sum_{e\text{ 在真键 }E\text{ 的 }\kappa\text{ 块}}
                                     (j_e^\tau)^2\,d\Omega .
   \end{aligned}}                                                    \tag{7}
$$
证明仍是 (2)，因为另一块的两种放法都已相加。特别两组平方使用同一份 $\Omega$。若 $\langle P\rangle=\langle Q\rangle=1$，则
$$
        N_i^X(1)+N_i^Y(1)=h_i^X+h_i^Y,\qquad
          h_i^\tau=\tau\langle P_\tau D_i\rangle.                   \tag{8}
$$
两组都在同一份的项抵消。更一般地，对仅使用合并无色边表及外点的 $F$，将 (7) 的两个 $N$ 相加，恰得分开时的两条独立真实桥总时间乘 $F$ 的积分。两组 $L$ 对所有块求和亦给出分开时两条桥的总过边次数。确实只余 $P Q'$ 下的差，按[两份真实过边](incidence.md#忘掉分面后的共同边缘)逐圈求色即可。

(2)、(5)、(7) 在每块只有一轴时也有相应的形式。在一维块上拿所有逐点偶度的图，只须建立 $\sigma$ 的偶校验。可令 $\mathcal E$ 在这一块改为各点所有关联边号乘积为一的全体边号表。则给定合乎要求的 $\sigma$，$u$ 与 $v=u\sigma$ 同时满足校验的选择数与 $\sigma$ 无关。角权本来为一，除以这份固定选择数即可。若两块维数不等，无序对的先验改为相应的 Beta 分布，(8) 中的 $D_i$ 换成 $D_i-\langle D_i\rangle$。在一维块上只获得有界的二元边号相关，没有声称它满足实散度方程。
