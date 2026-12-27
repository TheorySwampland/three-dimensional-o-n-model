# 普通终点核的三阶矩与同根的一次时间

研究推导，待复核。取[两类起点权](measure.md#两类起点权)和[稀疏余程](sparse.md#结论)。先固定足够多的矩阶，再使稀疏余程中的 $\epsilon$ 充分小、$M$ 充分大。目标是在单表上暂有
$$
                \frac{\lambda}{U^2}\sup_{i\in A}
                                \sum_{j\in A}L_{ij}\le R,\qquad R\ge1
$$
时得到次线性估计
$$
       \boxed{\quad
            \frac{\lambda}{VU^2} E\sum_{i,j\in A} L_{ij}
                            \lesssim R^{2/3}.
        \quad}                                                      \tag{1}
$$
$A$ 是任意依表选择的 $A_0$ 子集。特别地，常数不读用哪些次序删减了起始点集。

## 两个任意起点核的配对

对普通两端的 $\phi$ 及任意支在 $F\times F$、行列和至多一的非负核 $\psi$，有
$$
      \frac{\lambda}{V m^4} E\sum_{a,b,i,j}\phi_{ab}\psi_{ij}
         \int [1+(D/T_*)^2]\,d\Omega_{ai\mid bj}
                            \lesssim R^4 .                           \tag{2}
$$
这里不需要 $\phi$ 或 $\psi$ 的额外 $D_0$。为此在 $F\times F$ 写
$$
        B_{ai}=\int [1+(D/T_*)^2]\,d\mu_{ai}.
$$
则
$$
       E\sum_{a,i}B_{ai}\lesssim (V m^2/\lambda)R,\qquad
       E\sum_{a,i}B_{ai}^2\lesssim (V m^4/\lambda) R^4 .            \tag{3}
$$
第一条两端补场后用[场路二阶 (5)](measure.md#按核心点时间取样的场路)。第二条先逐对 Cauchy，
$$
       B_{ai}^2\le 2 K_{ai}\int [1+(D/T_*)^4]\,d\mu_{ai}.
$$
在 $(\lambda/(Vm^2))E\sum_{a,i\in F}d\mu_{ai}$ 下，$K_{ai}/m^2$ 有一个严格大于一的矩。事实上取 $2+\delta'\le P_0$，由[普通单点行 (2)](support.md#点集和少量例外位置组)及 Ward 得
$$
        \frac{\lambda}{V}\sum_{a,i\in F}
                         (K_{ai}/m^2)^{2+\delta'}\lesssim1.
$$
超过固定常数处用 $G^0/m^2$ 的截断，余处只用一次幂。再用 Hölder 和[场路 (5)](measure.md#按核心点时间取样的场路)，取该处阶数至少 $4(1+\delta')/\delta'$，给 (3)。以上的 $K_{ai}$ 均保留原场，没有认为余图上的横向核会随删弱单调。

在 (2) 中，两条路的归一时间平方用两条各自的平方和乘二。先取带标记的那条，如 $a$ 至 $i$，另一条在余图的质量至多 $G_{bj}\lesssim m^2(1+D_{bj})$。常数项直接用 (3) 第一条及两个行和。余项把和写成 $B$ 与 $\phi D\psi^\top$ 的 Hilbert–Schmidt 配对，这里矩阵 $D$ 指 $(D_{bj})$。用 (3) 次条、[平方和 (2)](measure.md#两类起点权)和 $\|\phi\|_{2\to2},\|\psi\|_{2\to2}\le1$ 即得 (2)。因此即使两个端点核都由待估的横向核给出，也不必假设它们有逐点上盖。

## 普通桥的停时

对一切允许的停止及普通 $\phi$，有
$$
       \frac1{V m^2 D_0} E\sum_{a,b}\phi_{ab}
                         \int \mathscr R\,d\alpha\lesssim R^4 .    \tag{4}
$$
这里 $\mathscr R$ 见[稀疏余程 (1)](sparse.md#结论)。逐项核对如下。

* $K$ 是已停止桥的质量。$R_{\rm dir}$ 至多为完整原桥的归一时间积分，用[起始图 (3)](sparse.md#结论)和 $m_a,m_b\lesssim m$。
* $R_\psi$ 接回前缀再舍去停止限制，就是 (2) 的上盖。前缀在到达步停，余图外腿仍带当前位置振幅，所以把第二枚普通终点换成 $\psi$ 加权的新位置时，不会再用一次已经消耗的到达时间。$D$ 只会随接回增加。$\sum_t(t/s)^8$ 有界。
* $R_{\rm field}$ 接回后至多付 $\Pi_{ab}$ 上的全程读数。对两臂总时间平方，分别先读计时臂，未计时臂在余图的质量至多 $C m$，对另一原端用 $\phi$ 的行或列和。再补首端为场端，按场路二阶支付。同一臂在自己实际场端附近的局部时间平方同理，用[终点矩 (6)](measure.md#按核心点时间取样的场路)。若在另一臂的实际场端附近计时，先读出给定该场端的臂，余图对计时臂用[任意起点的局部矩 (4)](sparse.md#任意起点到一只局部盒)，上盖为 $C m$。原端都在 $F$，费用至多 $C V m^2$。

定义
$$
 F(t)=\frac1{V m^2 D_0} E\sum_{a,b}\phi_{ab}
                            \mu_{ab}\{D>tT_*\}.
$$
实际所需的结论是
$$
    \frac1{V m^2 D_0} E\sum_{a,b}\phi_{ab}
             \int [(D/T_*)+(D/T_*)^3]\,d\mu_{ab}
                              \lesssim R^{16}.                     \tag{5}
$$
先有 $F(t)\lesssim\min(1,R^{2/3}/t)$，由假设的 $D_0$ 及起始图 (3)。任取前述停时，把[余程 (2) 次行](sparse.md#结论)乘 $d\alpha$ 并按上式平均。用 $\nu/D_0$ 作为测度。由[损失 (1)](measure.md#两类起点权)和 (4)，$e^{cZ},W,\mathscr R/(K+H)$ 的积分分别至多 $C,C,C R^4$。分母为零处无质量。取 $\epsilon$ 充分小和 $M$ 充分大，Hölder 给
$$
 \frac1{V m^2 D_0} E\sum\phi_{ab}
             \int (D^+/T_*)\,d\mu_{ab}
       \lesssim R^{3/4} \left(\int d\nu/D_0\right)^{9/10} .       \tag{6}
$$
这里 $D^+$ 是停下以后的 $A$ 时间，未停时计零。例如给 $(1+Z)^2$ 的倒指数取 $1/32$，给 $(1+W)^\epsilon$ 及最后的比值小幂分别留 $\epsilon,1/M$，收回的 $R$ 幂至多 $1/2+\epsilon+4/M$。

$t\ge4$ 时取累计 $A$ 时间首次跨过 $tT_*/2$ 后的下一次到达。不预看新的停留和终止。各单次停留至多一且 $T_*\to\infty$，$D>tT_*$ 时必能停止且 $D^+>tT_*/4$。$H$ 项是相同起点的场臂在停前达到同一时间指标。对 $\Pi_{ab}$ 先取这条臂，再用 $m_b\lesssim m$ 和 $\phi$ 的行和，按场路八阶得
$$
       F(t)\lesssim t^{-1}R^{3/4}
                          [F(t/2)+C R^8 t^{-8}]^{9/10}.
$$
由一次尾开始迭代三遍，时间尾幂至少 $1+0.9+0.9^2+0.9^3>3$，所付 $R$ 幂至多十六。积分给 (5)。

## 同根桥

取 $a=b=x\in A$，在距 $x$ 为 $s$ 的首次到达停下。计时和终点选取均在给定表内进行。先证
$$
         \frac1{VU}E\sum_{x\in A}
                         \int\mathscr R\,d\alpha\lesssim R^{16}.   \tag{7}
$$
其中 $K$ 项用[同根触面 (3)](measure.md#同根触面)。$R_{\rm dir}$ 可先付原行上盖 $C R$，因为
$$
        \int D\,d\mu_{xx}=2\sum_{y\in A} B_y(x,x)
                                      \le C\sum_{y\in A} L_{xy}+1
$$
见[两处切口](../../../ising-to-o-n/work/xy-cft/pulse/path.md#与横向二荷的关系)。$\lambda/U^2\lesssim1$，同点单独支付也可。

$R_{\rm field}$ 接回后是 $\Pi_{xx}$ 上的上盖，对 $x\in A$ 平均正是[以 $A$ 时间取样](measure.md#按核心点时间取样的场路)的全场路。由该处 (7) 及 (8) 后的 $\pi$ 矩，付 $C R^2$ 足够。对 $R_\psi$，接回后两枚 $x$ 腿分别直配 $i,j$。把这两条路在 $x$ 接起来，即在普通桥 $\mu_{ij}$ 上取一次物理时间标记。求和 $x\in A$ 正给 $D$ 一次幂，原有的两条时间以全程 $D$ 上盖。因此
$$
 \begin{aligned}
  \frac1{VU} E\sum_{x\in A}\int R_\psi\,d\alpha
     &\lesssim \frac{\lambda}{V m^2 U}
                E\sum_{ij}\psi_{ij}
                   \int D[1+(D/T_*)^2]d\mu_{ij}\\
     &\lesssim (s/t)^3 R^{16}.
 \end{aligned}
$$
所用正是 (5)，$D_0$ 按[端点核的平均](measure.md#两类起点权)取。即使 $i=j$，该式仍用两端加权平均，并未预设 (1)。乘回 $(t/s)^8$ 求和即得 (7)。

按 (6) 的同一次 Hölder，换成同根的 $\nu$。现在 $W$ 的积分是 $O(1+\sqrt R)$，最后的比值积分是 $O(R^{16})$，故
$$
        \frac1{VU} E\sum_{x\in A}\int D^+/T_*\,d\mu_{xx}
                        \lesssim R^{1/2+3\epsilon/2+16/M}
                        \lesssim R^{2/3}.
$$
前段和未出盒的整程只在 $Q_s(x)$ 内，未归一的费用满足
$$
 \begin{split}
      \frac1V E\sum_{x\in A}\int T_{Q_s(x)}\,d\mu_{xx}
        &\lesssim 1+\frac1V E\sum_x\sum_{|y-x|\le s} L_{xy}\\
        &\lesssim 1+s^3 b_s^2\lesssim U T_* .
 \end{split}
$$
在第二步先用 $2L_{xy}\le C(2x-2y)$，才补满角图用[真实分离词](../enhancement/spar.md#结论)和 $2p<3$。这给同根计时的合计。最后对 $x\ne y$，在原图上
$$
             L_{xy}=4B_y(x,x)+\tfrac12\int T_x T_y\,d\mu_{hh}.
$$
这是[实色路分解](../../../ising-to-o-n/work/xy-cft/pulse/path.md#与横向二荷的关系)把各顶点时间乘回平方半径的版本。第二项在 $x,y\in A$ 求和后用[场路二阶的改进](measure.md#按核心点时间取样的场路)。同点费用除回为 $O(\lambda/U^2)$。故 (1) 成立。
