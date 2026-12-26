# 用正场横向质量估计远处边界对磁化的作用

**条件定理，研究推导待复核。** 假设三维临界标准柱曲率一致有界。取 $\beta_\chi/2\le b\le\beta_\chi$，零场全格点积的临界盒和 $X_R$，$v_R^2=X_R/R^3$。在真实图上取齐次纵场
$$
                h=h_R(H)=\frac{H}{R^3 v_R},\qquad
                       0<H_-\le H\le H_+<\infty .
$$
下文 $X_x=\cos\theta_x,\ Y_x=\sin\theta_x$，全格均值为 $M=\mathbb E_{b,h} X_0$，$K(x,y)=\mathbb E_{b,h}Y_xY_y$。只用正场下的屏蔽
$$
                         R m_T(b,h)\ge a>0 .                        \tag{1}
$$
不假设零场 $Rm_{\rm ax}(b)$ 有正下界。令 $M_L$ 为边长 $L$ 立方环面的齐次磁化，$n=L/R$。则
$$
        \boxed{\qquad
                  |M_L-M|\le C v_R e^{-c n}
                        \quad(n\ \text{充分大}).
              \qquad}                                               \tag{2}
$$
常数允许依赖 $a,H_\pm$ 和柱界。取正场屏蔽的一份固定 $H_0>0$ 时，由[吸收时钟](../../../ising-to-o-n/work/large-charge/clock.md#事件与质量)即可在 $[H_0/2,2H_0]$ 用同一个 $a>0$。本页下界用到达中间面的路径，另一方向用正场中的两点与四点反射。

## 尺度与单平面

全格
$$
       0\le M\le C v_R,\qquad \sum_x K(0,x)=M/h\le C X_R .
$$
确实按[正场分解](../../../ising-to-o-n/work/lee/response.md#正场与分离源)，近处场贡献至多 $hX_R/2$，远处至多临界正边界磁化。由[正边界的上界 (1)](../../../ising-to-o-n/work/continuity/arm.md#结论)取其中 $r$ 为 $R$ 的固定小倍数及临界轴值的盒和上界，即得 $C v_R$。第二式是齐次 Ward。由[横向整层正谱](../../../ising-to-o-n/work/lee/screen.md#屏蔽判据)，任一坐标上
$$
              \sum_{|x_j|\ge d}K(0,x)\le 2(M/h)e^{-d m_T(b,h)}.
                                                                        \tag{3}
$$

取 $r=\lfloor L/4\rfloor$，$D=Q_r$，$A=Q_{\lfloor r/4\rfloor}$，$f$ 为 $Q_R$ 上均匀概率，$g$ 为 $A$ 上均匀概率。对 $D$ 的任一面，在该面及 $A$ 之间取平行格点平面 $\Pi$，距原点约 $r/2$。记对应空间反射为 $\vartheta$。对 $u,w\in\{f,g\}$，
$$
                 K(u,\vartheta w)\le C v_R^2 e^{-cn} .              \tag{4}
$$
事实上两支撑的法向距离至少 $c'L$，用 (3) 估计限制核的行和、列和，再用 $\|f\|_2,\|g\|_2\le C R^{-3/2}$。下文应用反射于单侧读数 $U$ 时，使用
$$
       \operatorname{Var}\big(\mathbb E[U\mid s_\Pi]\big)
                         =\operatorname{Cov}(U,\vartheta U)
$$
的实读数版本。可先用关于 $\Pi$ 对称的大自由盒，取固定格距极限。给定整面角后两侧独立且反射相同，不需要在全格先假设条件独立性。

## 删除外部的下界

令 $\mathbb E^D$ 为 $D$ 内普通自由边界、相同纵场的律。由增边及磁化单调性，
$$
                        M_L\ge\mathbb E^D X_f ,
                   \qquad X_f=\sum_x f(x)X_x .
$$
用横向的实色开路比较全格与 $D$。对 $i\in Q_R,j\in A$，全格中从 $i$ 到 $j$ 且留在 $D$ 内的开路总权至多 $K^D(i,j)$。确实按[逐次削弱的路径展开](../../../ising-to-o-n/work/lee/transverse.md#有限图证明)，每条这种开路的步权不变，径向削弱标记 $p$ 给出的配分比为 $Z_{pJp}(ph)/Z_J(h)$。增加任一普通耦合时其对数导数
$$
             p_xp_y\langle s_x\cdot s_y\rangle_{pJp,ph}
                         -\langle s_x\cdot s_y\rangle_{J,h}\le0
$$
由 Ginibre 非负性与增边增场单调性即得。故从自由 $D$ 补回外部只减小每条未出盒路的权。此处没有主张横向核随耦合逐点单调。

离开 $D$ 的路必命中六个中间面之一。按[真实空轴预测 (1)](../../../ising-to-o-n/work/continuity/predict-ward.md#一任意共同的观测集)，命中指定面的开路总权至多
$$
              \mathbb E\!\left[
                \mathbb E[Y_i\mid s_\Pi]\mathbb E[Y_j\mid s_\Pi]\right]
                          =K(i,\vartheta j).
$$
在每个固定格距上可分别用关于相应平面对称的自由盒逼近。为在同一图上作六次并集界，还需说明每个面命中质量的极限与采用的盒列无关。

具体地，对每个面单独计算全格命中质量：在有限图中用全路权减去避免该面的权。固定 $i,j,h>0$，各项在送图至全格时与穷竭无关。沿任一固定有限步列，配分比是仅改动有限个位置的局部期望，极限唯一，由正场余弦展开和 Ginibre 可得。长路尾一致趋零，由[吸收路径 (3)](../../../ising-to-o-n/work/large-charge/clock.md#将一步标记连续展开)，条件于每一步标记，立即停止概率至少 $h/(h+6b)$；核乘 $h$ 是起点磁化乘终点概率。此步只在固定格距取极限。故可以先在共同盒作并集界，再分别用反射盒计算各项。

将全格与 $D$ 的 Ward 式相减，$D$ 内仅保留 $A$ 上的非负贡献，得到
$$
       M-\mathbb E^D X_f
           \le h\sum_{j\notin A}K(f,j)
                    +h |A|\sum_{\Pi} K(f,\vartheta g)
           \le C v_R e^{-cn}.                                      \tag{5}
$$
远尾用 (3)，近区用 (4)，$h |A|v_R^2\le C n^3 v_R$，多项式已吸收。

## 正边界的上界

现在对 $D$ 的某个面 $B$ 在全格上另加任意非负纵场 $u$，支在这一个面。记 $M^u,K^u$ 为改后读数。整面 $\Pi$ 的记录在加场前后满足
$$
                      \frac{d\mathbb P^u_\Pi}{d\mathbb P_\Pi}\le C.  \tag{6}
$$
确实由[任意同向背景的加场比较 (2)](../thermal/increment.md#先加正项)，所需无场曲率只是 $B$ 与 $\Pi$ 的相对扭转。将 $B$ 分成固定数量的直径 $L/1000$ 的小片，再用[分片及环带比较](../../../ising-to-o-n/work/lee/series.md#串联与分片)和临界柱界即可。允许 $\Pi$ 非常大，因每个小片可各自把远端增至整个远壳以外。这里用的是相对**原来的全格场**的密度上界。有限对称大盒上费用相同。

给定 $\Pi$ 后，$A$ 一侧的条件律不因新场改变。由 (6) 及 Cauchy，对任一侧内实读数 $U$ 有
$$
                   |\mathbb E^u U-\mathbb E U|
                           \le C\sqrt{\operatorname{Cov}(U,\vartheta U)} .
$$
分别用于 $X_f$ 和 $Y_fY_g$。第一份用[纵向截断不超过横向核](../../../ising-to-o-n/work/lee/response.md#正场与分离源)及 (4)。第二份用[带场横向四点上界 (1)](../../../ising-to-o-n/work/xy-cft/arm/axis.md#四点估计)，得
$$
 \begin{aligned}
      \operatorname{Cov}(Y_fY_g,Y_{\vartheta f}Y_{\vartheta g})
           &\le K(f,\vartheta f)K(g,\vartheta g)
                   + K(f,\vartheta g)K(g,\vartheta f)
                   +4 K(f,\vartheta f)M^2
                \le C v_R^4 e^{-cn}.
 \end{aligned}
$$
所以
$$
      |M^u(f)-M|\le C v_R e^{-cn},\qquad
      |K^u(f,g)-K(f,g)|\le C v_R^2 e^{-cn}.                         \tag{7}
$$

多面同时加场时不直接迭代 (7)，因为其余场可能破坏单平面的反射。先在一个面的 Ward 式中单独读出它的贡献，
$$
            K^u(f,u)=M^u(f)-M
                         +h\sum_y (K-K^u)(f,y)\le C v_R e^{-cn}.
$$
求和在 $A$ 内用 (7)，远处用 $0\le K^u\le K$ 和 (3)，与 (5) 同阶。再令 $u_1,\ldots,u_6$ 为各面的场，$U=\sum u_j$。按正场横向核的逐点单调性，
$$
                M^U(f)=h\sum_y K^U(f,y)+\sum_j K^U(f,u_j)
                       \le M+\sum_j K^{u_j}(f,u_j)
                       \le M+C v_R e^{-cn}.
$$
送各面场至无穷得到全正边界磁化。环面中把同一层全部固定至正方向只会增大原来的磁化，固定后内部规格与上述盒相同。故 $M_L$ 也满足这个上界。结合 (5) 得 (2)。
