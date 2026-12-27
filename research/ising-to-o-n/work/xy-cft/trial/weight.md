# 对数差按实际局部读数求和

**研究推导，待复核。** 用[同外圈比较](pair.md)的假设。$\mathscr L=\log(e/d)$，$L$ 取该页的奇数，$R=\lfloor d^{-y}\rfloor$，$0<y<\rho/3$。在 $O(\mathscr L)$ 步内用同一报告规则且 $d_j\le C d$。任取充分小的 $\kappa>0$，可预选 $\gamma_0>\rho-\kappa/2$。则有只读 $i+B_{C L^4}$ 的 $0\le V_i\le1$，外圈事件 $O$ 和整表例外 $N$，使
$$
 \boxed{\begin{aligned}
     p(V_i)+q(V_i)&\le d^{\rho-\kappa},\\
     \mu(O)&\le C d^{\rho-3y-3\kappa},
                    \qquad \mu(N)\le d^M,\\
     |g_\Lambda|&\le C\left(d^\kappa+\mathbf1_O+\mathbf1_N+
                                       \sum_{i\in I}V_i\right).
 \end{aligned}}                                                       \tag{1}
$$
这里 $M$ 任意固定，$\kappa$ 使右端第二行的指数为正。$V_i$ 的分布平移相同。可预选更靠近 $\rho$ 的 $\gamma_0$，缩小第一行的损失而保留 $d^\kappa$ 项。

定义 $V_i$ 在违反任一[地方概率比检验](pair.md#三种检验)或碰到[平移例外集](flux.md#在有限表上准确消去平移差)时为一，其余时候取
$$
                  \min(1,|\tau_i\Pi_L^q W|).
$$
由 $J_i$ 上的比例及[势分解 (1)](flux.md#势的分解)，得第一行。外圈比较表改为要求
$$
             |L_\Lambda(y')|\le d^\kappa,\qquad
                            \sum_i V_i(y')\le d^\kappa .
$$

用上述好集替换[外圈定义](pair.md#三种检验)中的 $D^c$。[体积界 (2)](../equator/sparse.md#结论)给 $\|g_\Lambda\|_\rho^\rho\le d^{\rho-3y-o(1)}$，故第一项失败概率至多 $C d^{\rho-3y-\rho\kappa-o(1)}$，第二项至多 $C R^3d^{\rho-2\kappa}$。照该页外圈证明得到第二行。对 $\sum_i V_i(y)\ge1$ 第三行显然。其余表通过全部概率比检验，且无一项截幅，故沿[正负两次比较](pair.md#结论)将势差之和按
$$
                  \sum_i V_i(y)+\sum_i V_i(y')+O(R^3 e^{-cL})
$$
上盖即可。这里把 $\mu$ 下的例外合到 $N$。最后用 $|\tanh z|\le |z|$。这也是[远外圈估计](../extended/exterior.md#费用的取法)中截幅读数的用法。
