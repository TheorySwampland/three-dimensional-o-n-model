# 用一对近标记读取弱桥的共同误差

**研究推导，待复核。** 采用[分量数这一阶](rankword.md#一条主路及其余圈)的三维最近邻零场球面、$N=3,4$、偶周期磁化率端点及同温周期热力学极限、W、$3/2<\rho<2$ 宽二荷纪录、向外幂及合格初表 $q$。也可用[完整盒](../fock/hall.md#结论)的条件。归一弱桥 $W\to f$ 可以有任意非负弱端。保持真实终点 $z$。在此先取格距极限的联合聚点，再取小壳。以下不把真二荷在全对角的方差视为有界量。

## 一对标记和另外至多 $N-1$ 枚

写 $\nu$ 为弱桥和末图真实真空圈的联合律，$L$ 是弱桥的时间位置测度，$L_\gamma$ 是各枚圈的。时间都除过 $m=s^3 b_s$。在不同位置读
$$
    S(dx,du)=\sum_\gamma L_\gamma(dx)L_\gamma(du),\qquad
    S^0(dx,du)=\tfrac N2 U(x-u)^2\,dx\,du,\qquad U=\alpha G .
$$
这里 $S^0$ 是确定测度。[可见圈的恢复 (1)](../fock/wake.md#结论)保证 $S$ 是格点跨区二访的整个极限。格上给定弱桥，$S$ 的条件均值密度是 $N K_p^{(2)}(x,u)/4$，$p$ 为扣完弱桥的末表，$K_p^{(2)}$ 是含实际半径的平面二荷二点除以 $b_s^2$。

取另 $n<N$ 枚标记，位置记作 $\mathbf y$。依[指定路由](detector.md#每种路由的正测度) $\Gamma=(\pi,\mathcal C)$ 在同一张样本上读出随机测度 $\mathcal R_\Gamma(d\mathbf y,dz)$，总是同时读真实终点。记
$$
   k=|\pi|,\qquad
   c_\Gamma=\prod_{c\in\mathcal C}(-2a_c),\qquad
   a_c=\begin{cases}N/2& |c|=2,\\N& |c|\ge3 .\end{cases}
$$
$\mathcal R_\Gamma$ 中真空圈的编号互异。在乘 $S$ 时允许重复用到其中一枚。由[真实时钟的联合极限](../fock/clockmap.md#结论)和[等高排除](../fock/height.md#同时控制每枚圈)，
$\mathbb E_\nu\mathcal R_\Gamma=M_\Gamma=Q_\Gamma$，末一步用 $n<N$。这些实际乘积在各位置互离的紧盒上均可按任意固定阶取矩。具体可先保留有限个圈编号，用各路时间坐标无原子传递全部次序，再放开编号。某一圈的两处读数留在分开的两盒，编号尾的质量在一次均值趋零由 $S$ 的恢复给出，其余时间因子用[跨区二访的高矩](../fock/stock.md#结论)和[各路时间高矩](../fock/height.md#非负标记表)截断即可。

记 $\Gamma[g:x]$ 为在主路的第 $g$ 个空档加入 $x$，$0\le g\le k$，包含两端。另记 $Q_\Gamma^\circ(x)$ 为将 $x$ 插入任一已有圈以后，所有所得无向路由的参考测度之和。每种新路由只计一次，因此在长度二的圈上只有一种，系数由 $N/2$ 变为 $N$。$\mathcal C$ 为空时该和为零。限制 $x,\mathbf y,z$ 在 $D\Subset\{f>0\}$ 内固定的互离紧盒，先让第一坐标区间也互离。取[归一内壳](../fock/wake.md#归一化的内壳)
$$
 \varphi_r(t)=r^{-3}\varphi(t/r),\qquad
 I_r=\int\varphi_r U,\qquad k_r=\varphi_r/I_r,\qquad
 \bar k_l=\frac1l\sum_{j=1}^l k_{r_j}.
$$
$\varphi$ 是支于 $1<|t|<2$ 的光滑非负概率密度，取合格半径 $r_{j+1}\le r_j/8$，第一壳足够小。定义有号测度
$$
   A_l(dx)=\int\bar k_l(u-x)\,(S-S^0)(dx,du).
$$

则在这些盒积上，以下收敛都按测度全变差成立，
$$
 \boxed{\qquad
    \mathbb E_\nu[\mathcal R_\Gamma (A_l+2L)]
           \longrightarrow 2 Q_\Gamma^\circ(x)+ 2\sum_{g=0}^k Q_{\Gamma[g:x]} .
      \qquad}                                                       \tag{1}
$$
因此
$$
 \boxed{\qquad
    \lim_l\left(\mathbb E_\nu[\mathcal R_\Gamma A_l]-2 Q_\Gamma^\circ(x)\right)=
      \begin{cases}
            0,&n<N-1,\\
            -2(k+1)c_\Gamma\,\delta,&n=N-1.
      \end{cases}
    \qquad}                                                         \tag{2}
$$
$\delta$ 是 $N$ 枚标记 $x,\mathbf y$ 和终点 $z$ 上的[同一份有号测度](rankword.md#一条主路及其余圈)。式 (1) 只对所示的联合均值作断言，没有给 $A_l$ 本身的紧性。

## 固定壳以前的测度估计

令
$$
      Y(dx,du)=S(dx,du)+L(dx)L(du).
$$
把 $x,u$ 作为两个独立的带号标签。以 $\mathfrak A_\Gamma$ 表在主路同一空档插入连续的 $xu$ 或 $ux$，以及在任一已有圈中连续插入 $x,u$ 的全部路由。圈仍按无向循环次序计，每种只列一次。则在上面的区域和充分小的 $0<|x-u|<r_*$ 上，有逐测度估计
$$
 \begin{aligned}
   &\left|\mathbb E_\nu[\mathcal R_\Gamma Y]
         -Q_\Gamma S^0
         -\sum_{\Gamma'\in\mathfrak A_\Gamma} Q_{\Gamma'}\right|\\
   &\hspace{12mm}\le C\Big(1+\sum_{v\in\{x,u,z,\mathbf y\}}h(v)\Big)
                                \,dx\,du\,d\mathbf y\,dz .
 \end{aligned}                                                      \tag{3}
$$
这里 $h(z) f(z)$ 是弱端的终点密度。

先对任一**不含 $xu$ 边**的路由给出 (3) 右侧上界。其中也包括 $x,u$ 分属不同编号的情形。对 $x,u$ 取相同的实单位向量 $w$，对每个 $y_i$ 取互异并都不同于 $w$ 的实单位向量 $w_i$，全部正交于 $e_1$。取
$$
       v_i=e_1+\mathrm i w_i,\qquad
        T_i=v_i v_i^\top,\qquad a=b=e_1 ,
$$
对 $x,u$ 用 $w$。这些矩阵都对称无迹。由 $v_i^\top v_j=1-w_i\cdot w_j$，在[物理恒等式 (1)](detector.md#每种路由的正测度)中，系数非负，在且仅在路由含 $xu$ 边时为零。故不含这条边的全部真实读数都有相应参考和乘固定常数的上界。这样的参考项每条边都跨正间隙，即得所需估计。

现固定 $\mathbf y$ 上任意无迹对称矩阵及任意两个端色，仍用 $d_\Gamma$ 表其系数。对 $x,u$ 同时给矩阵
$$
  D_i=\sqrt{\frac{N}{N-1}}(E_{ii}-I_N/N),\qquad i=1,\ldots,N,
$$
并将这 $N$ 份物理式相加。因 $\sum_i D_i^2=I_N$ 及 $\sum_i N^{-1}\operatorname{tr}D_i^2=1$，凡含 $xu$ 边的路由，其总系数正好为删去两点后的 $d_\Gamma$。若 $x,u$ 独占一圈，整圈一起去掉。其它位置原来不能独占一圈，因此含 $xu$ 的三圈删完会留下一枚独占标记，此时总系数是零。其余路由删完仍在原来的清单里。

对每个 $\Gamma$，重添两点时独占一圈或依 $\mathfrak A_\Gamma$ 插入，恰好得到 $\mathcal R_\Gamma Y$ 中的全部含 $xu$ 边的部分。举例说，添在已有二圈上，要保留 $x,u$ 相邻的两个无向四圈。若交替出现便不在此列。取期望以后，余项都由不含 $xu$ 边的估计控制。等式右边独占一圈正给 $Q_\Gamma S^0$。所以 (3) 左侧去绝对值后的差，按任意 $d_\Gamma$ 求和后都满足所述估计，常数可依赖检验矩阵。

$n<N$ 时 $d_\Gamma$ 作为检验张成全坐标空间，由[无对角 Gram 阵](rankword.md#零方向的无对角-gram-阵)的线性无关性证明即可。取有限组固定检验再作线性组合，即得逐份 (3)。上述计数都只在各处高度互离的开集进行。固定 $x,u$ 的正间隙后，可用[跨区二访](../fock/bicolor.md#两枚来自不同的跨区圈)及[各编号的无等高](../fock/clockmap.md#两处近点之间没有第三份远时间)去掉高度等式集，再穷竭 $|x-u|>0$。对涉及终点的限制可先按固定的互离盒处理。

## 取壳平均

(3) 右侧乘 $k_r(u-x)$ 积掉 $u$ 后，总质量为 $O(1/I_r)$，因为 $h$ 在紧区一次可积，$h(u)$ 那一项先平移即可。这在 $r_j$ 上可和。

每份 $\mathfrak A_\Gamma$ 的参考密度含一根 $U(x-u)$。该边乘 $k_r$ 后是总质量一的近似恒等核，其它核在固定互离区一致连续。首枚位置若为 $u$，又用 $h$ 的局部一次平移连续性。因此积掉 $u$ 后，在全变差中得到把 $xu$ 或 $ux$ 合成 $x$ 的参考测度。主路的每个空档均出现两次。旧圈的每个合成后路由也都出现两次，原来长度二的情形由前述两种无向四圈合成同一个三圈。四圈和三圈的 $a_c$ 相同。故 (3) 左侧的参考和在壳平均后给出 (1) 右侧。

另一方面，[开路内壳的二阶界 (2)](../fock/clockmap.md#开路的两个方向)给出
$$
   \mathbb E_\nu\int\chi(x)
       \left|\int\bar k_l(u-x)L(du)-2\right|^2 L(dx)\le C_\chi/l ,
$$
$\chi$ 在所选的 $x$ 盒上取一。乘 $\mathcal R_\Gamma$ 并用 Cauchy，仅多付
$\mathbb E_\nu[L(\chi)\|\mathcal R_\Gamma\|^2]$ 的平方根，有固定上界。故 $Y$ 中的 $L(dx)L(du)$ 在所需均值中可换成 $2L(dx)$，得到 (1)。

最后 $\mathbb E_\nu[\mathcal R_\Gamma L(dx)]$ 是将 $x$ 逐空档插入主路所得的真值之和。在 $n=N-1$ 时每个空档相对参考多 $c_\Gamma\delta$，在 $n<N-1$ 时没有误差，由此得 (2)。

## 只需检查一条纯主路

取 $\mathcal C=\varnothing$，$n=N-1$，固定任一顺序 $\tau$。条件于弱桥把圈积分掉，(2) 成为
$$
  \boxed{\quad
   \lim_{l\to\infty}\lim_s
      \mathbb E_\nu\!\left[
         \mathcal R_\tau(d\mathbf y,dz)
            \int\bar k_l(u-x)
               \big(K_p^{(2)}(x,u)-K_q^{(2)}(x,u)\big)
                     \,d\mu(u)\,d\mu(x)\right]=-8\,\delta .
        \quad}                                                      \tag{4}
$$
这里内极限指共同聚点上的弱极限，$\mu$ 为格胞体积。对固定壳先用有限个跨区小盒覆盖。末表项按 $N/4$ 的二访系数回到 $S$，初表项用分离真空二荷极限 $2U^2$，故在 (2) 中乘回 $4/N$ 就是 (4)。$k+1=N$，所以常数不依赖分量数。固定壳取格距极限时没有声称原子测度按全变差收敛。

因而要证 $\delta=0$，只须在上述互离盒积上，对纯主路一份顺序证明 (4) 左侧消失。由[误差的密度界](rankword.md#所余密度的上界)，这些盒积可穷竭全测度集。例如每个壳用 $\varphi_r$ 代替 $k_r$ 的有号均值在相同测试下若为 $o(I_r)$ 即够。初表二荷本身为 $I_r^2$ 量级，单有相对 $o(1)$ 仍未给出这个界。
