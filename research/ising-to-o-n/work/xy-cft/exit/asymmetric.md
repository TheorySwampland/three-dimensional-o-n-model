# 未来短表较大时保留中心插值的精度

**条件推导，待复核。** 采用[移动格距](moving.md)的设定。向小尺度已给足够精度时，在向大尺度的一段上允许损失任意一个**预先固定**的幂，仍能得到该文的式 (3)。损失只进入外区和超线性误差。这样可以研究某份实际聚点趋于基场的非零指数。没有把预测及外微分条件由原格推出。

## 两个上界

固定 $B_0\ge1$，取高能截止 $b>B_0+30$。用 $d=\epsilon^K$，$l=\log(1/\epsilon)$，以及原文的 $\eta,\zeta,\rho=\eta/10$，$0<\zeta<\eta/10^5$。把[区间条件](moving.md#一段伸缩)换成
$$
   \boxed{\qquad
   \begin{split}
       \sup_{-2l\le t\le0} D(T_t Q)&\le d\epsilon^{-\zeta},\\
       \sup_{0\le t\le4l} D(T_t Q)&\le d\epsilon^{-B_0}.
   \end{split}
   \qquad}                                                         \tag{1}
$$
用同文的三项逐场输入，$d^8$ 仍取原来的上界。先定上述参数，再选足够大的 $K$、再生阶 $k>3K+50$，短表权重 $a>40K$ 也要超过[粗检验](broad.md)的 $m$ 幂。最后取 $\kappa$ 充分小。则对同一固定表有
$$
   \begin{split}
    |\delta_Q E_f-w_Q(E_f)|&\le C d\epsilon^\rho,\\
            D(Q)&\le C(|x(Q)|+d\epsilon^\rho)
   \end{split}                                                       \tag{2}
$$
和固定阶磁矩版，费用及一致性如[移动格距 (3)](moving.md#固定表插值)。

## 误差仍为高阶

令 $\widehat d=d\epsilon^{-B_0}$。所有粗估计均可用 $\widehat d$ 作为参考量，格宽仍为 $\epsilon$，即把 $K$ 改成 $K-B_0$。因此[所有短盒换元](moving.md#所有短盒的换元)、整表二分、环上的五阶局部化全都适用。粗表检验的范数下界允许为 $d\epsilon/2$，在局部罕见事件的任意幂界中仍按 $K+1$ 确定次数。再生精度也不降低。四次交叠递降后，在两场的各自真实概率下，对 $r<2$ 充分接近二有
$$
   A_R=c_R+\sum_v Q_{R,v}+U_R,\qquad
        \|Q_{R,v}\|_r\le C\widehat d\epsilon^{-10\zeta},\qquad
        \|U_R\|_r\le C\epsilon^{-C_1}\widehat d^{3/2}.
$$
递降的光滑逼近余量可始终选 $d^2$。在[裁剪和迁移 (5)](assemble.md#裁剪后移到第一份真实场)中仍用全表 Hellinger 上界 $C\widehat d\epsilon^{-12}$，裁剪阈值可取 $\widehat d^{1/4}$ 及 $\widehat d^{-3}$。所有带 $\omega$ 的超线性误差至多增至
$$
     C\epsilon^{-C_2}\widehat d^{1.1}\omega
       +C\epsilon^{-C_2}d^5 .
$$
这里可把罕见事件的纯余项预定为 $d^{10}$ 或更小，积分阶数使 $K(2-r)<\zeta$。按原估计 $C_1,C_2$ 只来自有限个全表计数、速度和固定阶导数，与 $K$ 的最后选择无关。取 $K/10>C_2+2B_0+20$ 足够，保留 $O(d\epsilon\omega)$。

## 靠近探针的局部解

取第一图以 $\epsilon$ 为格宽的平坦中心区，再向内缩一个固定比例。用来决定其中任一 $Q_{R,v}$ 的数据只来自固定层数个邻胞，因[交叠递降](form.md#逐阶降低)只使用相邻交叠上的误差及原函数。每一层涉及的根都在第一图的平坦区域。这里的全部窗只用宽度 $\epsilon$，因而由 (1) 第一行有
$$
        |c_Q(-l)-1|\le d\epsilon^{-2\zeta},\qquad
        H(P_{\mathcal B},Q_{\mathcal B})
                        \le C d\epsilon^{-2\zeta} h^{C_3}
$$
对各局部格表成立，$h=\lceil\lceil\epsilon^{-\kappa}\rceil^4\rceil$。于是对这部分局部解的**输入范数**仍用 $d$ 估计。准确地，短表形式的范数由[短表导数 (7)](turn.md#混合导数的局部版本)给出，另有相容误差使用 $\widehat d^{3/2}$ 乘固定损失，已经足够小。从第四层下降时用 (2) 型的[原函数界](form.md#局部微分形式估计)，每组固定邻居数，总共只加 $h$ 的固定幂，逼近误差 $d^2$。这给出
$$
                     \|Q_{R,v}\|_r\le C d\epsilon^{-10\zeta}
$$
对上述中心区成立。注意不能用全表的 $U_R$ 范数来确定单胞的代价。相同局部几何可取相同解，需要同时满足远近两种估计时用较小的一种。

经过裁剪、移到 $P$ 及升到略高于二阶后，所得 $V_v$ 仍满足中心区 $C d\epsilon^{-40\zeta}$、其余处 $C\widehat d\epsilon^{-40\zeta}$ 的界。确实这一步只用局部距离和该胞自己的输入范数。因此[撤去噪声及补整格](assemble.md#压到有限张表)的空间平均与重复使用的中心规则均可按 $d$ 估计。外区没有共用噪声，所有信号均在 $B_{c/\epsilon}$ 外。其配对按高能截止，至多
$$
        C_\theta\widehat d\epsilon^{-6-40\zeta}
                         \epsilon^b m^B\omega^{1-\theta}.
$$
截止的选择足以吸收 $\epsilon^{-B_0}$。这就恢复了[插值余项 (6)](moving.md#局部势和粗测试)原来的精度。近最大短表用 $D(Q)$ 检测，(1) 已在 $t=0$ 给较小的上界，故[吸收步骤](moving.md#支配实际短盒距离)不变，得到 (2)。
