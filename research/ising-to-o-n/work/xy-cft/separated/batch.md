# 指定多条双副本开迹删完以后的一行平方

**研究推导，待复核。** 在有限连通铁磁 XY 图上，初始振幅全一、背景荷为零。取同一个非负权 $u$。两份流的物理源为 $\sum_{l=1}^m(a_l-b_l),0$，按双真空归一，对各个正负位置独立乘 $u$ 再求和。只保留 $\alpha$ 连接 $a_l\to b_l$ 对所有 $l$ 都成立的部分，称所得有限测度为 $\Gamma_m(u)$。$m=0$ 时质量为一。各条开迹带原配对的绝对份额及另一方向 $\eta$ 的记录。

按任意次序读出这 $m$ 条路。每次新平方半径扣除当次使用的绝对时间，背景加上 $\tfrac12(a_l-b_l-D_\eta)$，其中 $D_\eta$ 是这一条路内部边的 $\eta$ 散度。最终状态记为 $(p',P')$，核记为 $K'$。这和[读完单条](terminal.md)的规则相同。各条路径共同使用每个点的一份时间。任意次序的等价性由逐点绝对时间积分和配分比相消得到，特别地，从当前状态按相同规则再开一条路，正给 $\Gamma_{m+1}(u)$。

## 同权端点的精确式

记 $Z_u=\sum u_i z_i$，$V=G(u,u)$，$l_m=E|Z_u|^{2m}/m!$，这里 $E$ 取原图角平均。则
$$
  \boxed{\begin{aligned}
      \|\Gamma_m(u)\| &= l_m,\\
      \int K'_{zu}\,d\Gamma_m(u)
         &=\frac{E[z_z Z_u^m\bar Z_u^{m+1}]}{(m+1)!}
                    =:h_m(z),\\
      \int \frac{(K'_{zu})^2}{(p'_z)^2}\,d\Gamma_m(u)
         &=G_{zu}\,h_m(z).
  \end{aligned}}                                                     \tag{1}
$$
$z$ 表任意固定格点，$z_z$ 表该处单位复自旋。

首式在原来的 $m$ 个负标签上置换。第二式在第一份另插一正端 $z$ 及一枚按 $u$ 求和的负端，指定全部连接，先读原来的 $m$ 条。因全部 $m+1$ 枚负标签同权、同属第一份，每个连接型恰占 $1/(m+1)!$。

第三式在第一份另插 $z-j$，在第二份另插 $k-z$，$j,k$ 各按 $u$ 求和。两处 $z$ 在 $\alpha$ 相消，不加对应标签。正端为 $a_1,\ldots,a_m,k$，负端为 $b_1,\ldots,b_m,j$。全部负端仍在同一份，故指定 $k\to j$ 及 $a_l\to b_l$ 恰占 $1/(m+1)!$。先读后面 $m$ 条，余下两个配分因子为 $Z_{p'}(P'+z-j)$ 与 $Z_{p'}(-P'+k-z)$。端点只乘 $p'_j p'_k$，因为 $z$ 没有 $\alpha$ 腿。这正是第三式的左侧。另一方面未指定的全积分是
$E[z_z Z_u^m\bar Z_u^{m+1}]G_{zu}$，证毕。

因此对任意 $z$ 都有
$$
 \boxed{\begin{aligned}
  \int\left[(K'_{zu}-G_{zu})^2
         +\big((p'_z)^{-2}-1\big)(K'_{zu})^2\right]d\Gamma_m(u)
       &=G_{zu}\,[l_m G_{zu}-h_m(z)],\\
         0\le h_m(z)&\le l_m G_{zu},\\
     \sum_z u_z [l_m G_{zu}-h_m(z)]&=l_m V-l_{m+1}.
 \end{aligned}}                                                      \tag{2}
$$
非负性来自平方，最后一行直接求和；对 $G_{zu}=0$ 时读数也为零。该式也恢复 $l_{m+1}\le l_m V$。

## 波动和余下缺损

采用[窗口单位](stability.md)，$n=|D|$，$G$ 在 $D$ 的行和至多 $BX$，$B\ge1$。写 $u^0=\mathbf1_D/\sqrt{nX}$，$g=G/X,\ k'=K'/X$，
$$
       \Gamma_m=\Gamma_m(u^0),\qquad
       \Delta_j=V_0^j-\frac{E|Z_{u^0}|^{2j}}{j!},\qquad
                    V_0=G(u^0,u^0).
$$
$\Delta_j$ 采用这里的阶乘单位。对任意确定 $|f|\le1$，
$$
 \boxed{\qquad
       \frac1n\int\big(\|(k'-g)f\|_2^2+
                        \|((k')^{\mathsf T}-g)f\|_2^2\big)d\Gamma_m
                          \le C_{B,m}\Delta_{m+1}.
       \qquad}                                                      \tag{3}
$$
确实，先取 $u^0\le u\le2u^0$，对 (2) 中各个 $z\in D$ 求和除以 $X$，并利用 $G_{zu}\le 2BX u_z$。所得上界至多
$$
         2B(l_m V-l_{m+1})\le 2B(V^{m+1}-l_{m+1})
                       \le 2B\,4^{m+1}\Delta_{m+1}.
$$
末步是初图各位置的复 Wick 差非负。测度减回 $\Gamma_m$，用 $u^0$ 及 $(1+f_\pm)u^0$ 合成任意行测试。全部路径反向并同时反向辅助方向使 $P'$ 反号，故同样控制转置。

对[末图 Wick 缺损](erasure.md#同一个缺损的生存律)还有
$$
     \boxed{\qquad
         \int\mathcal W'(u^0,u^0;u^0,u^0)\,d\Gamma_m
                                      \le 2\Delta_{m+2}.
        \qquad}                                                     \tag{4}
$$
事实上对任意 $u$，由 Cauchy 及 (1)，
$$
   \int (K'(u,u))^2\,d\Gamma_m(u)
     \le V\sum_z\frac{u_z}{G_{zu}}
              \int (K'_{zu})^2d\Gamma_m(u)
     \le V l_{m+1}.
$$
而缺损中被减去的四腿项，有两正两负标签未指定连接，故按 $\Gamma_m(u)$ 积分恰为 $2l_{m+2}$。取 $u=u^0$ 并用 $l_{m+1}\le V_0^{m+1}$ 即可。

还需逐点的二阶界
$$
             \int (k'_{zj})^2\,d\Gamma_m
               \le C_{B,m}\big(g_{zj}^2+g_{zj}/n\big),
                         \qquad z,j\in D .                          \tag{5}
$$
照 (1) 第三式的证明，只把两枚新增的负、正标签都固定在 $j$，并放掉全部连接型。于是左边至多
$$
             X^{-2}G_{zj}\, E[z_z\bar z_j |Z_{u^0}|^{2m}]
               \le C_{B,m} X^{-2}G_{zj}
                      \big(G_{zj}+G_{z,u^0}G_{j,u^0}\big).
$$
由窗口行和即得 (5)。这些初图、末图的界都未对既有 $m$ 条路的几何位置作限制，也允许在各个非负误差被积式上乘任意路径读数 $0\le A\le1$。
