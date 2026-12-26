# 给定振幅后全部符号 FK 事件的共同改键界

研究推导，待复核。任意有界度有限简单铁磁图，$N\ge2$，真实边强 $J_e\in[b_0,b_1]\subset(0,\infty)$，零场。取一根实轴，记其振幅 $r_i$，记录律 $\lambda$。给定振幅取边强 $J_e r_ir_j$ 的 Ising 和 Edwards–Sokal 联合律 $P_r$，以 $\sigma_i$ 表号，$\omega_e\in\{0,1\}$ 表开闭。写
$$
            u_e(r)=\log\big(e^{2J_er_i r_j}-1\big).
$$
几乎处处 $r_i>0$。在同一张表上将 $u_e$ 改为 $u_e+\Delta_e$，所得联合律记为 $P_{r,\Delta}$。即在开边的赔率上乘 $e^{\Delta_e}$。允许每一边的改动任意依赖整张记录。

## 条件结论

固定一张非负确定表 $b$，$\sum b_e^2=1$。有记录函数 $Z_b\ge1$，$\lambda e^{c Z_b}\le C$，使几乎处处下列结论同时对任意 $d\ge0,\ |\Delta_e|\le d b_e$ 及任意条件事件 $E$ 成立，
$$
 \boxed{\quad
  \left|\sqrt{-\log P_{r,\Delta}(E)}
          -\sqrt{-\log P_r(E)}\right|
                                  \le C d\sqrt{Z_b(r)} .
         \quad}                                                      \tag{1}
$$
只需考虑原概率为正的事件。允许 $E$ 另读独立的随机量，例如后续的独立喷洒，只要给定原始变量后附加的核两边相同。联合抽样时记
$P=\lambda(dr)P_r,\ P_\Delta=\lambda(dr)P_{r,\Delta(r)}$，对概率为正的任意事件另有
$$
 \boxed{\quad
   \left|\sqrt{-\log P_\Delta(E)}-\sqrt{-\log P(E)}\right|
                                                   \le C d .
          \quad}                                                     \tag{2}
$$
这两式均不要求 $E$ 单调。如果只把原普通边强 $J_e$ 换成 $A_e(r)\in[0,b_2]$，且 $|\log(A_e(r)/J_e)|\le d b_e$，仍有同型界。事实上 $z\mapsto\log(e^{2e^z r_i r_j}-1)$ 的导数在该范围内有统一上界。

## 裸号和开闭

先注意[真实符号能量](noise.md#任意多枚边的差)的指数矩也适用于不乘振幅的 $\sigma_i\sigma_j$。具体地，给定 $r$ 另取独立号 $\sigma'$，有
$$
       M_r(t)=\mathbb E\left[\exp\left(t\sum_e b_e
                     (\sigma_i\sigma_j-\sigma_i'\sigma_j')\right)
                                                       \middle|r\right],
       \qquad \lambda M_r(t)\le e^{C t^2}.                          \tag{3}
$$
在所引证明的 (4) 中把 $m$ 枚插入改用裸号差。非负展开和边强的奇偶比较不变。将这些端点的平方换到 $[1/4,1/2]$ 后再补回所有振幅因子及每边选定的一个 $1-r_i^2$，也只付 $C^m$。于是该文 (5) 左边可用裸号差，右边仍用原带振幅的量，余下逐阶比较即得 (3)。

对任意实表 $w$ 满足 $|w_e|\le b_e$，令 $U=\sum w_e\omega_e$。给定号，开闭独立，且均值是
$(1-e^{-2J_er_i r_j})(1+\sigma_i\sigma_j)/2$。分别处理给定号后的中心化及余下的号均值，后者先用条件 Jensen 换成两份号差，再用差矩非负。因此
$$
                  P_r e^{t(U-P_r U)}\le e^{Ct^2} M_r(t).
                                                                    \tag{4}
$$
右边对全部表 $w$ 相同。又由 (3)，对 $V=\sum b_e(\sigma_i\sigma_j-\sigma_i'\sigma_j')$ 可取固定 $C_0$ 使 $\lambda\mathbb E[e^{V^2/C_0}\mid r]\le2$。置 $Z_b=1+\log\mathbb E[e^{V^2/C_0}\mid r]$。由[条件平方指数矩的换算](window.md#同一份记录上的全部场)，(4) 的右侧至多 $e^{C t^2 Z_b}$，而它按 $\lambda$ 的均值至多 $e^{C't^2}$。

## 似然的两个方向

在 Edwards–Sokal 联合律中，每条边除去公共因子只留下 $e^{u_e\omega_e}$ 及开边要求两端同号的指示。取 $d>0$，$w=\Delta/d$，$W=U-P_rU$。似然为
$$
              L=\frac{dP_{r,\Delta}}{dP_r}
                  =\frac{e^{d W}}{P_r e^{d W}} .
$$
对 $p\ge1$，无论 $w$ 怎样依赖 $r$，都有
$$
     \max\{P L^p,\,P_\Delta L^{-p}\}\le e^{C p^2 d^2}.
$$
第一项去掉不小于一的分母。第二项为 $P L^{1-p}$，使用 $P_r e^{-(p-1)d W}$ 和 $(P_r e^{d W})^{p-1}$。前者平方后用 Jensen，后者用 $2(p-1)\le2p$ 再作 Jensen，按 (4) 取均值后 Cauchy 即得。条件版本同样成立，在右侧的指数里另乘 $Z_b(r)$。对事件用 Hölder，
$$
          -\log P_\Delta(E)
             \ge (1-1/p)(-\log P(E))-C p d^2 .
$$
取 $p=\max(1,\sqrt{-\log P(E)}/d)$，再交换两边，得到 (2)。同样推 (1)。

## 真格子上一组有限簇

三维取真实 $\beta$ 满足 $m_*=0$ 的平移不变参考态，先按其半径抽零场自由符号 FK。取 $B=Q_R$，标出其中有限多个点。令 $E$ 只指定这些点所在的全部簇，要求所指定簇整个留在 $B$，允许取这类要求的任意并，及按记录决定要求。以 $P_\gamma$ 表示同一原记录上在全格冻结逆温 $\gamma$ 的自由 FK，$P_\beta(E)>0$。若 $\beta/2\le\gamma\le\beta$，则
$$
 \boxed{\quad
      \sqrt{-\log P_\gamma(E)}
                \le \sqrt{-\log P_\beta(E)}+C(\beta-\gamma)R^{3/2}.
       \quad}                                                        \tag{5}
$$
先只改变接触 $B$ 的边，对这部分由 (2) 得到右边。这里全格上只对固定有限边表改权。具体地，在大偶周期上用 (3)，在原半径记录及条件两份号的局部极限中，给定半径的两号为独立自由极限，按[条件核识别](../resample/mass.md#无磁化发散点)及[双份条件核的极限](../doubling/screen.md#只留下平方)。因此 (3) 保留，(4) 和似然推导直接在该记录上使用，不要求事件或改边规则是连续函数。

余下边的强度再降低只会增加所指定的整簇事件概率。确实，固定记录，在有限自由图中先指定整簇顶点集及其内部开闭。记所取顶点并为 $D$，则概率中涉及未动边的因子只是 $D$ 的补图与全图的 FK 配分比。它对未动边的对数赔率导数是补图开率减去全图开率，按自由增图非正。要求的不同完整结果互斥，故取并仍成立。最后取冻结自由图的递增体积极限，有限改边与极限可交换，因只乘一个有界正的有限边似然。这证明 (5)。

例如原温度下某类留盒根簇的概率至少为 $R^{-A}$，则在 $0\le\beta-\gamma\le c R^{-3/2}$ 时仍至少为原概率乘 $\exp(-C_A\sqrt{\log R})$。若差距再除以 $\sqrt{\log R}$，则保留固定比例。这里只传递已指定的有限簇，不保证不受限制的长路整个留盒。
