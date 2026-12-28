# 真实体积行对全部移动磁三次方向的一次校准

**原格研究推导，待复核。** C192 用 [C190](window.md#结论) 的低速窗口及 [C191](fold.md#结论) 的折回行 $A=A(Z_t^0)$。$x=x^\sharp(t)$，$p_z$ 是该窗口的共同正驻定参照，$L_t$ 是 [C153](jacobian.md#两种导数精度) 的矩阵。$\mathcal G$ 为 [C189](metric.md#结论) 的两点配对，$D_{\rm m}$ 为实际对称矩阵的磁压缩。

## 结论

存在固定 $\delta>0$，使
$$
 \boxed{\begin{aligned}
      D\Phi(x)&=A_{\rm m} L_t + O(d^\delta),\\
      \Lambda(t)&= A_{\rm m}^{-1}D\Phi(x)
                         = L_t+O(d^\delta),\\
      \mathcal G(x)&=\Lambda(t)^\mathsf T\Lambda(t)+O(d^\delta),
        \qquad \|\Lambda'(t)\|\le C w,\\
            \Lambda(t)\,(x^\sharp)'(t)
                              &=V_{\rm m}(t)+O(a w)+\mathrm{tail}.
 \end{aligned}}                                                       \tag{1}
$$
前两行及第三行的配对在报告时刻读取。导数沿连续时间，$\Lambda$ 及逆一致有界。不要求 $\|D_{\rm m}\|$ 受 $a$ 的某一正幂控制。上式覆盖整个磁簇，允许 $\ker D_{\rm m}=0$。下文所有 $O(d^\delta)$ 中可逐次减小正幂。

## 先在正驻定报告上求导

设 $\ell=\log b$，$R=b^k\asymp d^{-\alpha}$，$s=t-k\ell$，$q=q_s$。取一枚固定两色对称的奇标记 $m$，基点首项非零。对各 $r$ 用
$$
      M_r=r^\Delta
           \big(T_\Delta(s,\log r)\lambda_{\Delta,s}\mathcal U_s m
                                                            \big)^{-1}m .
$$
括号读作首磁标量，非零且连同逆在对数段内至多 $d^{-o(1)}$。令 $G_R$、$G_{2,R}$ 及 $\mathfrak R_R$ 如 [C127](border.md)，暂时以 $p_z$ 作平均，二点值记作 $g^p_{2,R}$。标记的共同倍数在比值中准确消去。取 $v$ 为任一单位检测柱方向，
$$
                \xi=D R_z(0)^{-k}v,\qquad
                         A_0=D w_z(0)\xi .
$$
$R_z$ 是检测柱的一步，$\|\xi\|\le d^{-o(1)}$。由 [Ca3 (1)](../calibration/kernel.md#主项与可分开的快速项) 的一次系数及[整格变分 (1)](../extended/transit.md#柱上的响应)，
$$
   D\Phi(z)v
        =(g^p_{2,R})^{-n/2}\mathfrak R^p_R G
                      \left[\sum_{u\in\mathbb Z^3}\tau_u A_0\right]
                      +O(R^{-\sigma}) .                            \tag{2}
$$
$n$ 为该词的磁腿数，$\sigma>0$ 固定。确实 $D w_z(0)=U_{c,z}(J_z^x)^{-1}$，$\mathcal Q_z'(0)$ 正是用此势的整格求和。Ca3 的一次代入在 $R_z^{-k} y$，因此有 $\xi$，快速项按有限矩阵幂保留一份统一指数。和只在协方差中取。二点值离零由首磁层给出，亦可先用下节的无插入比较和真实首层余量。

记 $D=d^{-\beta}$，将 (2) 截至 $|u|\le D$。由[正驻定变分的远端证明](../extended/transit.md#柱上的响应)，余量至多
$$
                  C R^{C_n} D^{-\sigma_0} d^{-o(1)}
$$
某个 $\sigma_0>0$。具体在 $|u|\gg R$ 的项对 $A_0$ 用去严格低层的 $3-\epsilon_0$ 次衰减，对居中的磁词用 $\omega>2\epsilon_0$ 次；$A_0$ 的层尾指数小。给词只需原始标记的模界。将 $A_0$ 换为
$$
            Y=\left(\operatorname{cut}_{d^{-\eta}}
                    \Pi_{\lceil L^2\rceil}^{p_z}D w_z(0)\right)\xi
$$
其中截幅逐列作。对固定 $\eta>0$ 另取充分高矩，误差可小于任意预定幂。最后把平均从 $p_z$ 换为 $q$，分子分母一同换，费用至多
$$
             C R^{C_n'} D^{C_2} d^{1-\eta-o(1)}
$$
由 [C190 (2)](window.md#各自压缩的两个局部柱)，$C_2$ 包括 $D^3$ 个位置。所用盒在初层报告上，故尚未遇到一枚实际点同邻近势相乘的问题。

## 选择各个长度

设 $\delta_0$ 为 C190 可用的正幂，取到对全部 $O(L)$ 步、同一 $p_z$ 共同适用，且包括其 (2a)。可先给出 $\delta_0$ 的较小固定值，再将截幅 $d^{-\eta}$ 的幂降低，费用按该页说明。取 $\beta$ 小到 $10(C_2+10)\beta<\min(1,\delta_0)$。取 $\alpha$ 充分小于 $\beta$ 以支付 (2) 的两种费用，并使 C191 可对下文的内外半径工作。再取
$$
      R_- =d^{-\kappa},\qquad R_+=R d^{-\lambda},\qquad
        0<\lambda<\alpha/4,\qquad
                  0<\kappa\ll\alpha,\quad 0<\eta\ll\kappa .
$$
$\kappa/\alpha$ 按首奇层隙取小，$\eta/\kappa$ 按三次层的上侧隙取小。则现在 (2) 右侧已换成
$$
          g_{2,R}^{-n/2}\mathfrak R_R G
                \left[\sum_{|u|\le D}\tau_u Y\right]+O(d^\delta)
                                                                    \tag{3}
$$
在 $q$ 及原格上读取。

对 $r$ 在 $R_-$ 的固定倍数至 $C D$ 之间，置 $t_r=s+\log r$。在这些单位的任一固定比例壁上，按[真实整带余项](../extended/small.md#一组真一阶很小的初端制备)有
$$
 \begin{aligned}
       M_r &=W_\Delta(t_r)+O_m(d^\delta),\\
       r^3 \mathcal U_sY
          &=W_3(t_r) T_3(s,\log r)J_s Y
                                         +O_m(d^\delta).
 \end{aligned}                                                       \tag{4}
$$
第一行按首奇层隙。第二行的三以下部分由 (2a) 给 $C r^3 d^{\delta_0-o(1)}$。三次非磁按 Ac15 有正幂。其余层从半宽 $\lceil L^2\rceil$ 的壁出发，多付 $L$ 的固定幂及 $d^{-\eta}$，三次以上的严格隙用 $r\gtrsim d^{-\kappa}$ 支付。$O_m$ 只计给真角后送到分离壁的误差。主项 $J_s Y$ 的大小至多 $d^{-o(1)}$。特别 $g_{2,R}=1+O(d^\delta)$，但以下的接触项仍先使用准确的 $g_{2,R}$。

## 内外截断与格和

在 $R_+$ 外的各倍增壳，先将 $G_R-g_R$ 在严格包住该词的壁上用 (4) 取得共同上盖。离得远时再给 $(R/|u|)^{\sigma_1}$ 的非真空衰减。在 $u$ 处按 (4) 付 $C |u|^{-3}d^{-o(1)}$，求和有正幂。因此可在 (3) 中采用 $\psi(u/R_+)$。

每枚磁点周围加内孔 $\chi((u-Rx_i)/R_-)$，在二点各端用同一形状。内孔内的和先同那一枚磁标记合并。真角给定前允许两者共用私有数。合并输入的模至多 $C R^\Delta R_-^3 d^{-\eta-o(1)}$，支撑半宽 $O(R_-)$，反号奇。送到 $R$ 的固定比例壁，奇首层以上费用至多
$$
                  C R^\Delta R_-^3 d^{-\eta-o(1)}
                                      (R_-/R)^{\Delta+\sigma_1} .
$$
$\sigma_1>0$ 可按共同谱隙取。首层系数至多 $C R_-^{3+\Delta}d^{-\eta-o(1)}$，由同一形状及两色对称性在每一端是同一标量。将末端的 $W_\Delta(t)$ 换为 $M_R$，按其自身的 $O(R^{-\sigma_1})$ 余量一同支付，遂在 $\mathfrak R_R$ 内相消。这里先选 $\kappa$ 满足 $(4+\Delta+\sigma_1)\kappa<\alpha\sigma_1/2$。该项允许原始柱重合。

其余位置按到最近磁点的距离 $r$ 分倍增壳，$r$ 在 (4) 的范围内。与所有点均有 $c R$ 间距时逐个切盒，在 $r\gg R$ 时整份磁词先在 $R$ 比例壁上作替换，再送往 $r$ 的壁。每个壳 $O(r^3)$ 个位置，抵消插入的 $r^{-3}$。若 $r\ll R$，先在 $r$ 单位以 (4) 替换最近的 $M_r$ 与 $r^3Y$。恢复 $M_R$ 只付 $(R/r)^\Delta d^{-o(1)}$，两槽合并后仍为奇，送至 $R$ 的壁取得 $(r/R)^\Delta d^{-o(1)}$。故误差逐壳为 $O(d^\delta)$。作用在均值扣减的项，$Y$ 的真均值按 (2a) 直接求和，$W_3$ 的真均值按[真空尾](../extended/insertion.md#体积项)去掉。相减式中的系数换为真实点矩时，所有未相减积分每壳也只有 $d^{-o(1)}$ 费用，故乘 (4) 误差足够。

换入实际两枚点后，权与真格位置的有限差分在该壳单位有同样上盖。具体用[实际点的一次格差](../extended/small.md)于各自固定比例壁，内部两点一同送到大壁时仍为反号奇。故格和改成积分每壳至多另付 $r^{-1}d^{-o(1)}$；按格位分片估计时面积边界层亦有这一上盖。全程只有 $O(L)$ 壳。按准确换算把三次标签统一到 $t$，以
$$
                        u=T_3(s,\log R)J_sY
$$
作输入，$R_- /R,R_+/R$ 作孔及外界，(3) 正是 [C191 (1)](fold.md#结论) 的左侧至正幂。因此
$$
                              D\Phi(z)v=A(Z_t^0)u+O(d^\delta).
                                                                    \tag{5}
$$

## 回到同一端的磁坐标

在每个中间报告时刻 $s'$，按 C190 以共同的
$J_{s'}F K_z(0)$ 代替 $L_{s'}$ 只付正幂。由 [C151 (1)](magnetic.md#结论)，这些矩阵在 $O(L)$ 步内彼此相差一个正幂。再由 [C153 (1)](jacobian.md#两种导数精度) 取指数，$x^\sharp(s')=z+O(d^{1-o(1)})$，一步有
$$
      T_3(s',\ell)L_{s'}
                    =L_{s'+\ell}D R_z(0)+O(d^\delta).
$$
非磁输出也由 Ac14 计入所写误差。各步矩阵乘积及逆至多 $d^{-o(1)}$，故迭代后
$$
          u=T_3(s,\log R)L_s D R_z(0)^{-k}v+O(d^\delta)
                     =L_t v+O(d^\delta).
$$
第一式用 C190 对常数导数截幅的结论。于 (5) 换 $z$ 为 $x$，得 (1) 首行。$\Phi$ 有共同有界逆导数，故第二、三行由 C190 和 C191 得到。最后直接对 $\Phi(x)=\mathcal M(Z_t^0)$ 使用[真实折回微分](../extended/flow.md#结论)，非磁速度一项由 $\|A_{\rm x}\|\le C a$，证明最后一行。此步未对截幅柱求时间导数。
