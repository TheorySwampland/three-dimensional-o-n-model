# 零磁化点按同温场上界选择改键宽度

研究推导，待复核。沿用[带源配分凸性](holder.md)，在零场固定 $\beta$。假定有
$$
                    M_\beta(h)\le C h^\alpha,\qquad 0<h\le1,
                             \quad 0<\alpha\le1 .
$$
不要求相邻的温度也有同一估计。对零场真键族，[整盒的复圆盘 (1)](holder.md#结论)还可以取
$$
      \boxed{\qquad
     L_T=T^{\xi},\qquad
          \xi=\frac{5+3\alpha}{2(1+\alpha)} .\qquad}                \tag{1}
$$
在任意有限 $N\ge2$ 的零磁化点，因而也在 $\beta_*,\beta_c$，可以统一取 $\xi=157/64$，或固定分量后略小一点。对 $N\ge3$ 可取任意 $\xi>174/71$。若将同一零场点的 $S$ 取为单实色磁化率，另有
$$
     \boxed{\qquad
        S(\beta')\gtrsim X_{\lfloor |\beta'-\beta|^{-1/\xi}\rfloor}(\beta)
                   \quad(0<|\beta'-\beta|\le\delta_0) .
       \qquad}                                                      \tag{2}
$$
注意 $X_l$ 是原温度的盒和，$\beta'$ 是全格实际温度。该步也允许 $\beta$ 在距离 $\delta_0$ 内有多种相界。

## 共同标量的有限差

写 $p$ 为体压强，$e_\beta(h)=\partial_\beta p(\beta,h)$。由[实场能量的方差及积分比较 (1)–(2)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md)，
$$
 \begin{aligned}
 p(\beta+u,0)&\le p(\beta+u,h)
          \le p(\beta,h)+u e_\beta(h)+C u^2 h^{-2/3},\\
 |e_\beta(h)-e_\beta(0)|&\lesssim h^{1/6+\alpha/2}.
 \end{aligned}
$$
只需第一行中 $\beta+u$ 在固定正紧邻域内。又 $p(\beta,h)-p(\beta,0)\lesssim h^{1+\alpha}$。取 $h=|u|^{6/(5+3\alpha)}$ 得
$$
          0\le p(\beta+u,0)-p(\beta,0)-u e_\beta(0)
                    \lesssim |u|^{p_0},\qquad
                  p_0=\frac{6(1+\alpha)}{5+3\alpha}=\frac3\xi .    \tag{3}
$$
按[立方体棋盘](../pressure/gradient.md#有号键表)，实表中心化指数矩的对数至多 $C\sum_e(t_e^2+|t_e|^{p_0})$。因此 (1) 满足整盒凸性证明中的 (2)，且 $\xi\ge3/2$。其余步骤一样。三分量以上用[终点横向幂](../anisotropy/combine.md#终点横向磁化率与两种稀疏记录)的任意 $\alpha<7/135$，XY 用[端点的同号截断 (3)](../response/cut.md#结论)的 $\alpha=3/61+\epsilon$ 再用 Ginibre 传到较小逆温。代入给出上述数值。

## 实际温度

置 $l=\lfloor |\beta'-\beta|^{-1/\xi}\rfloor$，$b=(l^3 X_l)^{-1/2}$。对足够大的固定 $A$，[零场窗比较](../response/ratio.md#三个同尺度量)给 $P_\beta(b)\gtrsim l^{-3}$，其中 $P_\beta$ 是撤去零场值后的增压。由凸性 $P_\beta(A b)\ge A P_\beta(b)$。按 (3)，可使其超过以 $\beta$ 为中心、跨度 $|\beta'-\beta|$ 的二阶差的任意固定倍数。由[中点凸比较](../pressure/envelope.md#同一温差下的另一项收益)或直接以 $\beta$ 作中点，
$$
        2P_\beta(A b)\le P_{\beta'}(2A b)+
              p(\beta',0)+p(2\beta-\beta',0)-2p(\beta,0).
$$
用 $P_{\beta'}(H)\le S(\beta')H^2/2$ 即得 (2)。这个下界和[弱场临界幂](../pressure/envelope.md#结论)可取大。若原温点二阶差商有界，直接在 (3) 取 $p_0=2$，(1) 和 (2) 都改用 $\xi=3/2$。几乎处处的二阶差商界不能直接代入 $\beta_*$。
