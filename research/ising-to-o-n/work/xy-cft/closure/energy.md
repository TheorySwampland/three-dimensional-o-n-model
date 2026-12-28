# 非磁部分的逐步功只留下一个磁方向的二次力

**原格研究推导，待复核。** C184 在 [C183](detector.md#结论) 的低速窗口用 $h(t)=h(Z_t^0)$，$D=D_*(t)$，$B=\mathcal T(Z_t^0)=4\pi\mathcal T_0(Z_t^0)$ 为**实际**对称三点张量。$t_i$ 为相邻报告时刻，步长 $\ell$，$w=w_i$，$a=|e_i|$。记 $\bar e_i$ 为 [C141](smooth.md#结论) 的活动，$V_{\rm m},V_{\rm x}$ 为物理速度的两分量。在整数步以下标 $i$ 读值。$P_{\rm x}$ 包含三次激发。

## 结论

存在显式矩阵值双线性式 $K_t,J_t$，在小球中有共同上界，沿实际轴变化率 $O(w)$。置
$$
 \begin{aligned}
    Y_i&=h_i-\bar e_i+P_{\rm x}K_{t_i}(h_i,h_i)
                                      +\tfrac12 J_{t_i}(h_i,h_i),\\
        E_{{\rm x},i}
        &=-\tfrac12\langle h_i,D_i h_i\rangle
             -\tfrac13 B_i(h_i,h_i,h_i)-\langle Y_i,V_i\rangle .
 \end{aligned}
$$
则某 $\delta>0$ 给出
$$
 \boxed{\begin{aligned}
    |Y_i|&=O(a^{1+\delta}),\qquad
             |E_{{\rm x},i}|\le C(a^3+a^{2+2\delta}),\\
   \Delta E_{{\rm x},i}
       &=\int_{t_i}^{t_{i+1}}
               \left(|V_{\rm x}|^2+\tfrac12 B(V_{\rm m},h,h)\right)dt
                         +o(w^2)+O(a^{2+\delta}w)+\mathrm{tail}_i .
 \end{aligned}}                                                     \tag{1}
$$
将 $\delta$ 在增量式取小以后，首行的 $E_{{\rm x},i}$ 仍可按 $O(a^3)$ 收费，因其估值可另用 C183 的近二次位置精度。这里只需 $w=o(a^2)$、严格超一次的 $h_i-e_i$、[C135 的严格余量](speed.md#结论) 及 C141 的活动增量，未假设 $w$ 与 $a$ 的另一个固定幂可比。

## 壳上读数的输出端

取 [C135](speed.md#保留实际壳并只在有限样本上取导数) 的径向 $\theta$ 支在[三次点对的实际远壁公式](../extended/outer.md#结论)所允许的小球，令
$$
          g(z)=g_0(z)^{-1}
                        \int_0^\infty(-\theta'(r))\,r^z\,dr,\qquad
           K_t(f,f)=-\tfrac12 \frac{g(D)-1}{D}\, B(f,f).
$$
$g_0$ 为[真实两点归一 (3)](../extended/shape.md)，$g(0)=1$，分式取其在零的可去延拓。径向积分的两个输入幂为 $r^{-D}$。由 [C179 (1)](particular.md#一份可向两端延长的三次输入)，$D_i e_i=O(a^2)$，故这两个幂在 $e_i$ 上各只改 $O(a^2)$。将远壁公式的 $\beta$ 改成 $D_i$ 只付 $O(w)$ 的矩阵误差。于是
$$
      \mathcal B_{t_i}(e_i,e_i)
           =-\tfrac12 B_i(e_i,e_i)+D_i K_{t_i}(e_i,e_i)
                                      +O(a^3+a^2 w).
$$
按 C135 (1)，$M_3-D_i=O(w)$，$\mathcal R_i\to P_{\rm bot}$，$P_{\rm hi}V_i=O(a w)+\mathrm{tail}_i$，有
$$
      -P_{\rm x}\big(D_i e_i+\tfrac12 B_i(e_i,e_i)\big)
        =V_{{\rm x},i}-P_{\rm x}D_i K_{t_i}(e_i,e_i)
                   +o(w)+O(a^{2+\delta})+\mathrm{tail}_i.         \tag{2}
$$
取 $\delta$ 小于 C135 的严格幂换为 $a$ 后的余量。输出端可能有 $\|D_i\|\gg a$，因此保留整个 $D_i K_{t_i}$。

## 用速度项补偿所有未控的输出幂

按[定量的对称矩阵方程 (1)–(2)](../extended/codazzi.md#结论)，令
$$
                 \langle u,J_t(f,f)\rangle
                               =\mathcal A_2(Z_t^0)(f,u,f).
$$
$B,K,J$ 的时间变化率均为 $O(w)$，因为表的导数及 $D'$ 都有这一上盖。由 C183、C141，
$$
 \begin{aligned}
     |h_i-\bar e_i|&\le C a^{1+\delta},\qquad
       \Delta(h_i-\bar e_i)=o(w)+\mathrm{tail}_i,\\
     |D h|&\le C a^{1+\delta},\qquad
                \Delta Y_i=o(w)+\mathrm{tail}_i .                  \tag{3}
 \end{aligned}
$$
第一式可按任意 $1+\delta<2$ 影响首行的位置上盖。用 $D_i e_i=O(a^2)$ 展开 $h_i=e_i+(h_i-e_i)$，得 (1) 的第一行；按更接近二的指数估 $h_i-e_i$ 即有较强的 $O(a^3)$。

在一步内用 (2) 改写 $-P_{\rm x}(D h+\tfrac12 B(h,h))$。$V'= -D V +O(w^2)$、$D=o(1)$，故 $V=V_i+o(w)$。$h-h_i=O(w)+\mathrm{tail}_i$，其中 $D(h-h_i)=o(w)+\mathrm{tail}_i$。$\bar e_i-e_i$ 可略去，因 C141 (1) 是严格高于二次。于是得到
$$
    -P_{\rm x}(D h+\tfrac12 B(h,h))
       =V_{\rm x}-P_{\rm x}D(h_i-\bar e_i+K_t(h,h))
                      +o(w)+O(a^{2+\delta})+\mathrm{tail}_i.       \tag{4}
$$

微分 $-\tfrac12\langle h,D h\rangle-\tfrac13 B(h,h,h)$。将 $h'$ 按 C183 改成 $V_{\rm x}$，费用乘 $O(a^{1+\delta})$，至多为 $O(a^{2+\delta} w)$ 加尾。$D'$ 的首项给 $+\tfrac12 B(V,h,h)$，另两端击中 $D h$ 的误差按 (3) 同样足够。中槽给 $-\tfrac12\langle D V,J_t(h,h)\rangle$。$B'$ 的贡献至多 $C a^3 w$。此时配非磁速度的项正是 (4) 的左边。代入右边，并用 [C168 (2)](normal.md#结论) 的 $\|[P_{\rm x},D]\|=O(a)$，得到
$$
 \frac d{dt}\big(-\tfrac12\langle h,D h\rangle-\tfrac13 B(h,h,h)\big)
       = |V_{\rm x}|^2+\tfrac12 B(V_{\rm m},h,h)
             -\langle D V,Y_i\rangle+
                  o(w^2)+O(a^{2+\delta}w)+\mathrm{tail}_i .
$$
例如将 $P_{\rm x}D$ 移到 $V$ 一侧只多 $O(a)|V|\,|Y_i|$，对 $J_t$ 不须移投影。$-\langle D V,Y_i\rangle$ 可以换成 $\langle V',Y_i\rangle$。积分后这一项由 $-\langle Y_i,V_i\rangle$ 的增量抵消，残余用 (3)。得 (1)。若分别将 $D_i K_{t_i}$ 和 $D_i(h_i-\bar e_i)$ 估为绝对小量，就只能回到未定的 $o(w a^2)$。
