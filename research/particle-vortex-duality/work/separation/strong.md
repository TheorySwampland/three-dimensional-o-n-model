# 原格两种热差经过碰撞处的强收敛

**研究推导，待复核。** 采用[无柱界的两种短距热差](difference.md)的设置。一荷、真二荷的原格位移读数按格胞延拓，写
$$
  G_{R,t}(x/R)=\langle z_0\bar z_x\rangle_{B_R(t)}/g_R,\qquad
  K_{R,t}(x/R)=\langle z_0^2\bar z_x^2\rangle_{B_R(t)}/b_R^2,
                  \qquad x\in\mathbb Z^3 .
$$
对任一族 $C$，写 $\Delta C=C_{t_1}-C_{t_2}$，$0\le t_1\le t_2\le L$。原格长度 $|x|$ 用最大范数。记 $\sigma<3/2$ 为[增长纪录 (4)](quadrupole.md#先用二荷和选根)中的指数。

## 结论

无须柱界，在同列有
$$
       \boxed{\qquad
          \Delta G_R\longrightarrow \Delta G
                         \quad\text{局部一致，含原点},\qquad
          \Delta K_R\longrightarrow \Delta K
                         \quad\text{局部强 }L^p,\quad
                                      1\le p<3/\sigma.
             \qquad}                                                \tag{1}
$$
两种收敛在上述闭剂量三角形一致。特别是**真二荷之差的平方**在原格到极限时没有遗漏碰撞质量。这加强了只看极限本身的局部 $L^2$ 结论。另在原格有
$$
  0\le\Delta K_R(x/R)
         \lesssim_{\epsilon,L} (t_2-t_1)^{1/2-\epsilon}
                        (|x|/R+1/R)^{-\sigma-\epsilon},
                       \qquad |x|\le R.                            \tag{2}
$$
$\epsilon>0$ 任意小，$R$ 足够大，格距门槛只需依赖 $L$ 及选列。极限上的两个指数可再按[一根时间标记 (6)](difference.md#真二荷先留一个时间标记)换成 $y/D-\epsilon,y+\epsilon$。

## 任意小于宏观尺度的同号点裂

先证临界场的同号两腿，允许两点间距为任意 $o(R)$ 甚至重合。若 $x_i/R\to a,\ y_i/R\to b$，$i=1,2$，$a\ne b$，则
$$
           g_R^{-2}\langle z_{x_1}z_{x_2}
                          \bar z_{y_1}\bar z_{y_2}\rangle_0\to0 .   \tag{3}
$$
下标零指零剂量。说明如何在原格使用[同号点裂](../../../ising-to-o-n/work/xy-cft/kelvin/orbit.md)。取两份概率质量 $f_R=(\delta_{x_1}+\delta_{x_2})/2$ 与 $h_R=(\delta_{y_1}+\delta_{y_2})/2$。在[四点半正定亏损 (3)](../../../ising-to-o-n/work/xy-cft/endpoint/square.md#半正定亏损)中用每腿 $1/\sqrt{g_R}$，记同对测试重复时的亏损为
$$
                 B_R(f,h)=2 G_{R,0}(f,h)^2-S_R(f,f;h,h).
$$
这里 $S_R$ 是两正两负磁矩，$G_{R,0}(f,h)$ 用位移核配对。由逐对半正定性，$B_R$ 对 $f,h$ 分别凸。若把两组分别平移至多 $\eta R$ 格，$B_R$ 改变至多 $C_{a,b}(\eta+1/R)$。确实以某个分离坐标为时间轴，两团至中间带都有比例间隙，两端反射平方只跨面 Wick 配对，每条线除以 $g_R$ 后有一致上界。对整团平移用[格点留隙位移](../../../ising-to-o-n/work/ward/flux/chart.md#整组平移的解析延拓)的一阶估计即可，允许同侧重合。两点项同理。

取支在物理 $\eta$ 小球的光滑概率核 $p$，在格点上离散为概率 $p_R$。于是
$$
            B_R(f_R*p_R,h_R*p_R)
                        \le B_R(f_R,h_R)+C_{a,b}(\eta+1/R).
$$
卷积后两窗距固定中心的离散平滑核在全变差下趋零，故左边趋于极限场在这两个固定平滑核上的亏损，用了跨区 Wick 上界。送 $\eta\to0$，左边趋于 $2G_0(|a-b|)^2$，因根表的同号点裂为零。右边的二点部分趋于同一量，故 $S_R(f_R,f_R;h_R,h_R)\to0$。每个位置项非负，得 (3)。

由镜面 Cauchy 和 (3)，若 $|x|=o(R)$，$z/R\to w\ne0$，则
$$
           \frac{\langle z_0 z_x\bar z_z^2\rangle_0}{g_R b_R}
                                      \longrightarrow0 .
$$
将这一步直接放入[普通桥 (4)](difference.md#一荷的同号两端)取格距极限以前的和。近端仍受 $2\sigma<3$ 的一致可积上盖，远处先固定外盒再送至无穷。可得 $\Delta G_R(x/R)\to0$ 于任意 $|x|=o(R)$，一致于所列剂量。与[分离收敛](family.md#逐窗收敛与严格正值)合并得 (1) 的第一式。

## 对原格真二荷插值

设 $\delta=t_2-t_1>0$。给整数 $1\le l\le R$，记 $s=l/R$，取 $S=Q_{4l}$，$\ell$ 为圈在 $S$ 的时间。将[单圈正损失](difference.md#真二荷先留一个时间标记)的外盒取 $M R$，$M\asymp_L\max(32,\delta^{-1/2})$，这次只按[全半径比较 (4)](warm.md#六面与步数)付费。由 $\Gamma_l=l^3h_l$，得
$$
            \int (\ell/\Gamma_l)\, l_{\rm loss}\,d\nu
                     \le C_L (h_R/h_l)\sqrt\delta .
$$
$\nu$ 为温度剂量 $t_1$ 的单圈强度。$\Gamma_l$ 单位的任意固定阶 $\ge2$ 次单圈时间矩有界，因此将左侧的 $\ell/\Gamma_l$ 改为其平方后，右边可用
$C_{\alpha,L}[(h_R/h_l)\sqrt\delta]^\alpha$，任取 $0<\alpha<1$。用两次时间切口及平移不变性，每个 $|x|\le2l$ 的位移在 $S$ 至少出现 $c l^3$ 次。故
$$
 \begin{aligned}
      l^{-3}\sum_{|x|\le2l}\Delta K_R(x/R)
       &\lesssim_{\alpha,L}
                    \delta^{\alpha/2}(h_l/h_R)^{2-\alpha}\\
       &\lesssim_{\alpha,L}
                    \delta^{\alpha/2}s^{-\sigma(2-\alpha)} .
 \end{aligned}                                                     \tag{4}
$$
末步用 $h_l/h_R\lesssim s^{-\sigma}$，由纪录中的 $b_u/b_R$ 按 $1\le u\le l$ 求平方和及 $2\sigma<3$ 得到。

在 $l/2\le |x|\le3l/2$ 上，任一坐标的 $m$ 阶位移差分满足
$$
        |\nabla^m K_{R,t}(x/R)|
                        \lesssim_m l^{-m}s^{-2\sigma}
$$
其中 $\nabla$ 为一格差分。取最大坐标为时间，反射端态留正比例间距，范数平方用真二荷在 $cl$ 的临界上界。由[面间谱锥](../../../ising-to-o-n/work/ward/flux/cone.md)或[整组平移](../../../ising-to-o-n/work/ward/flux/chart.md#整组平移的解析延拓)即得，混合差分同样。$l$ 有界时用原格模一。

在 $|x|=l$ 用半径 $ul$ 的[离散消矩](../insertion/chart.md#离散消矩平均)，$0<u<1/8$。若 $ul<1$ 便只读原点，权也至多 $C(ul)^{-3}$。用 (4) 及格点 Taylor 余项，得
$$
   \Delta K_R(x/R)
         \lesssim_{m,\alpha,L}
          u^{-3}\delta^{\alpha/2}s^{-\sigma(2-\alpha)}
                                    + u^m s^{-2\sigma}.
$$
格点 Taylor 可按每轴对单步差分作逐次求和，低次项为格位移多项式，由消矩条件去掉。取 $\alpha$ 足够近一，$u=c(s\min(1,\delta))^\eta$，$\eta$ 足够小，再取大 $m$，得 (2)。零点差本来为零。由 $p\sigma<3$，取 $\epsilon$ 充分小得碰撞处一致可积，配合分离收敛给 (1)。
