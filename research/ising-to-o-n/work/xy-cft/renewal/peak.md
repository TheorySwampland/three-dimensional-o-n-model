# 在局部费用上消去稀有测试

**研究推导，待复核。** 设有[对数访问](window.md)中的全部输入。第零层 $N\le C\mathscr L$ 的字母盒中给一个事件 $\Gamma$，令 $\pi=\tfrac12(p_0+q)(\Gamma)$。以下只需 $\pi\ge d^{\rho+o(1)}$。则有固定 $\theta_0>0$（在选取势估计的指数余量后可共同使用）使
$$
         \boxed{\qquad
            |p_0(\Gamma)-q(\Gamma)|\le d^{\theta_0}\pi .
         \qquad}                                                      \tag{1}
$$
只需一批预定的固定倍 $\mathscr L$ 访问长度。测试本身没有形状或符号条件。

在 $-k$ 层取 $p=p_{-k}$、$q$、[整盒](../trial/weight.md)的 $R,\Lambda,I,V_i,O,N_{\rm err}$，$\mu=(p+q)/2$ 再接共同 $k$ 步通道。$\Gamma$ 的全部祖先都在 $B_{C h\mathscr L}$ 内，故在 $\Lambda$ 内，且
$$
   \tfrac12|p_0(\Gamma)-q(\Gamma)|
                          =|E_\mu[g_\Lambda\mathbf1_\Gamma]|.
$$
由[加权比较 (1)](../trial/weight.md)，只须估计两侧分别在 $\Gamma$ 下的外圈及局部费用。$d^\kappa$ 和整表例外 $N_{\rm err}$ 分别付 $O(d^\kappa\pi)$ 及 $O(d^{40})$。

## 外圈

记 $P_1=p$ 或 $q$。用[两端估计 (1)](../trial/rate.md)第二行，以 $\Gamma$ 为内端，外圈 $O$ 为外端，取充分大的空间幂余量。实际访问的高度余项小于 $d^{100}$。不动侧将两端量从同一邻域的原格实现传极限。

于是
$$
     P_1(\Gamma\cap O)\le C\pi d^{\rho-3y-3\kappa}
               +C (h\mathscr L/R)^\alpha\sqrt\pi+O(d^{40})
                         \le d^{c_1}\pi                              \tag{2}
$$
其中 $c_1>0$。后一项只需 $\alpha(y-\varepsilon)>\rho/2$，在[参数](window.md#输入及参数)中已有严格余量。

## 实际局部项

记 $m=C h\mathscr L$。在 $|i|_\infty\le2m$ 时投掉 $\Gamma$ 中祖先格胞碰到 $i+B_{2h}$ 的末位，记余下事件为 $G_i$，取 $u_i=h$。位置更远时直接取 $G_i=\Gamma$，$u_i=|i|_\infty/4$。总有 $P_1(G_i)\le C\pi$，只用了末位正底，且 $G_i$ 在 $i+B_{u_i}$ 外。

按[多壳替换 (2)](../equator/detector.md#参数与结论)及[外乘子全格式](../equator/remainder.md#一枚外部乘子)，$E_i'\in\mathcal A_{-k}$ 给
$$
 \begin{aligned}
       p(V_i\mathbf1_\Gamma)
          &\le p(E_i'\cap G_i)+C d^{a_*}\pi +d^{100}\\
          &\le C(\mathscr L d^{\rho-\kappa}+d^{a_*})\pi
                     + C (h^{4\delta}/u_i)^\alpha M_{-k} +C d^{100}.
 \end{aligned}                                                       \tag{3}
$$
这里最内的壁范数由[有限次迭代 (4)](step.md#所需的访问长度)上盖 $M_{-k}\le d^{\rho+c/2}$。即使用 $d^{\rho-o(1)}$ 也足够。求和时第一项付 $C R^3$，因 $a_*>3y$ 仍有正幂。第二项的空间和至多
$$
       C(1+\mathscr L)^C h^{3-\alpha+4\alpha\delta},
$$
也有严格负幂。

## 不动律的局部项

用[固定磁场的两端预测](../extended/exterior.md#全部局部费用)或直接在[多壳构造](../equator/detector.md)中令两侧均为 $q$。具体地，在 $V_i$ 和 $G_i$ 间只用球面磁芽的热步。取任意固定小 $\iota>0$，$A$ 足够大。$V_i$ 支撑半宽 $l\le\mathscr L^{C_*}$，故
$$
          q(V_i\mathbf1_\Gamma)
             \le C_\iota(d^{\rho-\kappa}\pi)^{1-\iota}
                              +C_A(l/u_i)^A .
$$
令 $2\rho\iota<\rho-\kappa-3y$，$A\varepsilon>50$。对 $O(R^3)$ 个位置求和，再除以 $\pi$ 仍是 $d$ 的正幂。由 (2)–(3) 得 (1)。

在 $\kappa$ 固定后，对数访问中 $\gamma_0>\rho-\kappa/2$ 的选择可以继续向 $\rho$ 靠近。上面的正幂只需由 $\kappa$、几何参数及 $\rho$ 预先留余量。因而 $\theta_0$ 可以在需要[峰值 (2)](../rarity/peak.md#只留下很小的事件)的 $\theta,\gamma$ **以前**选定。
