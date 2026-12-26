# 升温侧热力学压强的同列极限

**条件推导，待复核。** 三维最近邻 XY，$\beta_c=\beta_\chi$。用[积分热对](block.md)的假设及同一格距列，$T_R=R^3p_R$，$d_0<2$，本页磁单位取 $z_R=v_R^{-1}$。只读无磁场压强时不需磁尺度条件。所有压强含完整的 Gibbs 配分，$P_\infty(b,h)$ 用[环面压强](pressure.md)的热力学极限，均匀外场沿第一坐标。

## 结论和减除

写 $C_k=R k+\{0,\ldots,R-1\}^3$，$k\in\mathbb Z^3$，所有键由起点归入胞中，包括跨胞键。写
$$
    S_k=T_R^{-1}\sum_{e^- \in C_k}(E_e-\bar E),
    \qquad F_k=(R^3v_R)^{-1}\sum_{x\in C_k}s_x^1,\qquad
                        q_R=\mathbb E_c S_0^2 .
$$
这里 $t\ge0$ 表每个方向的均匀升温剂量，故与[三向总剂量](background.md#热表与极限次序)的参数相差三倍。置
$$
 \begin{aligned}
       b_R(t)&=\beta_c-t/T_R,\qquad h_R(H)=H/(R^3v_R),\\
       \mathfrak P_R(t,H)
          &= R^3\!\left[P_\infty(b_R(t),h_R(H))-P_\infty(\beta_c,0)\right]
                     +3t\bar E/p_R-\tfrac12 t^2 q_R .
 \end{aligned}
$$
则在 $t\ge0,\ H\in\mathbb R$ 的每个紧集上
$$
              \boxed{\qquad \mathfrak P_R(t,H)\longrightarrow
                                   \mathfrak P(t,H) .\qquad}         \tag{1}
$$
极限连续，无需另选热力学子列。真空二次减除取**全格临界态中一个胞的方差**，没有使用可能发散的整空间比热，也没有把改温后的比热当作反项。

令 $U$ 为有限胞指标集，$S_U=\sum_{k\in U}S_k,\ F_U=\sum_{k\in U}F_k$，置
$$
       D_R(U)=\mathbb E_c\exp\left(
             -t S_U+H F_U-\tfrac12 t^2\mathbb E_c S_U^2\right).
$$
沿给定列有 $D_R(U)\to D(U)>0$，实参数紧集上一致。这是[实际热表的整函数界](block.md#恢复任意剂量与磁窗)配合实分母正下界。分母只需用无场下界，因为角整体反号使加入磁场的比值至少一。胞格面是零体积集，磁窗可直接取指标。

取 $U_M=\{k: |k|_\infty\le M,\ k<_{\rm lex}0\}$，即字典序先于中心的邻胞。写 $K_{0k}=\lim_R\mathbb E_c S_0S_k$，$k\ne0$。则有显式公式
$$
    \mathfrak P(t,H)=\lim_{M\to\infty}
        \left[\log\frac{D(U_M\cup\{0\})}{D(U_M)}
                         +t^2\sum_{k\in U_M}K_{0k}\right] .          \tag{2}
$$
整项截断误差为 $O(M^{-\gamma})$，$H=0$ 时为 $O(M^{-2\gamma})$，$\gamma>1/2$。两项各自不必有无穷远极限。对面相邻胞，$K_{0k}$ 仍是离对角热二点的普通交叉积分，因[跨面求和 (6)](pressure.md#全格下界与跨面差)将距离 $\le\delta R$ 的贡献控制为 $C\delta^{4-2d_0}$。

## 从真实热力学极限到局部增量

由对称性令 $H\ge0$。固定 $R$ 后在大自由盒中按字典序逐胞从 $(\beta_c,0)$ 改成 $(b_R(t),h_R(H))$。靠近外壁未覆盖的少量边和点在体积平均后可忽略。对距大盒边缘至少 $2MR$ 的胞平移至中心，其修改前后的 $M$ 层邻胞状态与以下全格增量相同，即从已改 $U_M$ 到已改 $U_M\cup\{0\}$。所改动键支撑在 $Q_{2R}$，所有局部温度至多 $\beta_c$，外场始终非负。故[真实局部增量比较 (1)](increment.md)给对数增量之差至多 $C M^{-\gamma}$，无外场时至多 $C M^{-2\gamma}$。多保留一层空隙即可避开跨胞键。到无限体积只在固定 $R,M$ 时进行，故余下靠壁胞可先用每胞总作用的平凡上界。

临界全格中这次局部增量加上 $3t\bar E/p_R-\tfrac12 t^2 q_R$，恰为
$$
               \log\frac{D_R(U_M\cup\{0\})}{D_R(U_M)}
                         +t^2\mathbb E_c S_0 S_{U_M} .             \tag{3}
$$
于是 (3) 在取格距极限以前已按所给误差逼近 $\mathfrak P_R$。先固定 $M$ 用紧支结论，后令 $M\to\infty$，便得 (1)–(2)。该方法也允许有限胞列的周期温度和同向磁场，每个周期内将 (3) 对当前胞类型平均即可。升温剂量必须逐键非负，保证从中心到任意远处的同一临界曲率上盖。

## 热二点非零的热力学见证

令 $H=0$。由 Ginibre 或[单胞平铺](pressure.md#全格下界与跨面差)，
$$
                \mathfrak P(t,0)\ge\log D(\{0\}) .
$$
若 $h(R)\ge c_*p_R$，沿此列有严格加强
$$
       \boxed{\quad
              \mathfrak P(t,0)-\log D(\{0\})
                         \ge c\,\min(t^2,1)\qquad(t\ge0).
       \quad}                                                       \tag{4}
$$
确实在 (3) 减去单胞 $\log D_R(\{0\})$ 后，得到两组同向减键的实际混合压强。固定中心减量时扩充另一组只能增大混合项，因两个负变量的混合导数非负。仅保留 $k=-2e_2$ 这个先行胞仍给下界。对这两个相距一胞的紧支表，原点处混合导数为 $\mathbb E_c S_0S_k$。由[指定两平行键 (2)](pin.md#结论)、分离热核连续性及所有项的 Ginibre 非负性，$K_{0k}>0$。紧支实解析性给小 $t$ 的二次下界，混合压强随两减量都不减，故可延至全部 $t>0$。这证明热力学量里有可检测的跨胞热响应，无须先把热读数写成磁场的函数。它没有证明已归一磁二点受温度影响。

## 同向磁场

记 $\Psi(t,H)=\mathfrak P(t,H)-\mathfrak P(t,0)$。它对 $H$ 偶且凸，随 $t\ge0$ 不增。前两性沿用普通压强，第三性由场与温度的混合导数非负。固定 $t$，在 $H\ne0$ 时 $\Psi(t,H)>0$。事实上在均匀 $b_R(t)$ 的全格上只将外场按胞逐个加上，Ginibre 给
$$
        R^3[P_\infty(b_R(t),h_R(H))-P_\infty(b_R(t),0)]
              \ge \log\mathbb E_{b_R(t)}e^{H F_0}
              \ge \log(1+c_t H^2) .
$$
$\mathbb E_{b_R(t)}F_0^2\gtrsim_t1$ 由[真实两点下界](hot.md#同一原列的结论)。常数在 $t$ 的紧集上一致。

取 $\gamma_m>1/2$ 使 $v_l/v_s\le C(s/l)^{\gamma_m}$，$s\le l$，可用[任意尺度磁上界 (1)](../../../ising-to-o-n/work/xy-cft/smoothing/scale.md#普通磁化率的任意两尺度严格上界)。在 $0<|H|\le1$，
$$
             c |H|^{3/(3-\Delta_*)}
                  \le\Psi(0,H)\le C|H|^{3/(3-\gamma_m)}.          \tag{5}
$$
下界用边长 $n R$ 的一胞，取整数 $n\asymp |H|^{-1/(3-\Delta_*)}$。该胞的磁剂量为 $|H| n^3 v_{nR}/v_R\gtrsim1$，二阶项给固定下界后除以 $n^3$。上界取 $n\asymp |H|^{-1/(3-\gamma_m)}$，则该剂量有界，由[有场压强 (3)](pressure.md#结论)支付 $C n^{-3}$。由 $\Psi(t,H)\le\Psi(0,H)$，极限热力学磁压强在 $H=0$ 的导数均为零。(5) 只在临界给两侧幂界，没有对升温参数严格单调作结论。
