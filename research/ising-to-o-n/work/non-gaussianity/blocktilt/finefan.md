# 多个内层的高荷响应以常数一向外传递

**研究推导，待复核。** 用[两种窗列](adaptive.md#两种窗列)的三维最近邻零场单位球面、$N\ge3$、偶周期磁化率端点的原温度周期热力学极限、W 及宽二荷纪录 $r$。本页取 $V_l=S_0$，写
$$
     A_p(f)=\frac{1}{p!}\pi[S_0^p\bar S(f)^p],
     \qquad e_i=K(0,i),\quad e(f)=\sum_i e_i f_i .
$$
若 $e(f)=1$，则 $f/g_r$ 正是物理根势为一的窗，而 $A_p(f)=g_r^{p/2}\pi[z_0^p\bar z_{f/g_r}^{\,p}]/p!$。以下始终按 $A_p$ 的实际值作比较。

## 结论

取支撑在固定紧壳 $c r\le |i|\le Cr$ 中的非负窗 $f$，可随格距变动，$e(f)=1,\ \|f\|_\infty\lesssim1/n$。设 $M_p(t)$ 是[轴盒最小响应](carrier.md#结论) $m_p(t)$，轴盒半宽固定为 $\delta t$，允许取任意充分小的固定 $\delta$，高度常数取充分大。沿共同磁核极限 $\mathcal G$，可以取 $m$ 个二进数
$0<\tau_1<\cdots<\tau_m$，$\tau_m$ 任意小，使
$$
    \boxed{\quad
       \limsup_r\ \frac1m\sum_{l=1}^m
          \left(\frac{g_r^{p/2} M_p(\tau_l r)}{A_p(f)}\right)^{1/p}
                     \le 1+o_m(1) .\quad}                          \tag{1}
$$
选壳后先固定 $m$ 送格距。用二进 $r$ 即可，一般 $r$ 的各半径取整。不要求 $A_p(f)$ 在 $d_r^{p-1}$ 单位下有正下界。内壳可选在 $\mathcal G$ 的任意一列趋零的二进半径上，只要有统一比较
$$
      \mathcal G(t)\le C_0(\tau_l/t)^{\rho'}\mathcal G(\tau_l)
                          \qquad(0<t\le\tau_l),\qquad \rho'<2 .     \tag{2}
$$
常数及高度上限可依赖 $C_0,\rho',\delta$。由[向内选球](../frame/fan.md#相隔很远的尺度)，对任意 $\rho'>\rho$ 总有这样的列。式 (1) 对轴盒取外窗极小值后将[固定倍率下界](unbalanced.md#结论)中的固定常数提高到一，但代价是只控制可选的一组内壳的平均。

## 共同的扣除窗

也允许给定有限组这样的窗 $f_a$，以 $F_0=\sum_a f_a$ 定义基准。单窗时 $F_0=f$。置 $B_l=\tau_l r e_1+Q_{\lfloor\delta\tau_l r\rfloor}$，$N_l=|B_l|$。选半径时可让不同壳上对充分大的 $r$ 一致有
$$
 \begin{gathered}
       |K(i,f_a)-1|\le m^{-4},\\
       \left|\frac{K(i,j)}{e_i}-1\right|
                           +\frac{K(i,j)}{e_j}\le m^{-4}
                 \qquad(i\in B_l,\ j\in B_k,\ k<l),\\
       \sup_{i\in B_l}\frac1{N_l}\sum_{j\in B_l}
                               \frac{K(i,j)}{e_i}\le C_* .
 \end{gathered}                                                     \tag{3}
$$
首行对全部壳。前两行由分离紧集上的磁核收敛、$\mathcal G$ 连续且趋向原点时发散，先选最外壳，依次内选。同壳行和先按固定壳取极限，靠对角部分由宽纪录的可积普通核上界去掉，再用 (2)。$e_i\asymp\mathcal G(\tau_l)$ 且 $g_r e_i\asymp g_{\tau_l r}$，内向比较用 (2)，外向比较由轴上对数凸性及内侧一次倍增给出。$C_*$ 不依赖 $m$。

在这些壳上用[辅助权 (2)](adaptive.md#在有限个壳上选同一组辅助权)取 $P=\sum P_l,\ h=F_0+P$。在每层定义
$$
     u_i=\frac{e_i P_i}{(\sum_{j\in B_l}e_j^2 P_j^2)^{1/2}},
       \quad \sum_{i\in B_l}u_i^2=1,\quad 0<u_i\le 2/\sqrt{N_l}.
$$
取 $\gamma=(\log m)/(2m)$，$m\ge3$，以如下权作报告，
$$
         c_i^-=\sqrt{n\gamma}\,u_i,\qquad c_i^+=c_i^-/e_i .
$$
两者在壳外为零。对每份固定的壳表，$c^+\le C_m n\operatorname{diag}(P)$，故可使用[多步报告 (1)](adaptive.md#两种窗列)。验证正底并计算 $T$。

在各壳合并后的坐标上，写 $\|\xi\|_*=\max_i|\xi_i|/u_i$。有
$$
    \Gamma=I_{\rm mat}+\tfrac\gamma2 uu^\top+E,\qquad
            \|E\|_{*\to *}\le C\gamma .
$$
确实余核是 $\gamma u_i u_j$ 乘
$[K(i,j)(1/e_i+1/e_j)-1]/2$，用 (3) 即可。对称性给同样的二阶算子界，故 $\Gamma\succeq I_{\rm mat}/2$。置 $D=I_{\rm mat}+E,\ b=u^\top D^{-1}u=m(1+O(\gamma))$。由秩一反演，
$$
 \begin{gathered}
    \Gamma^{-1}u=\frac{D^{-1}u}{1+\gamma b/2},
          \qquad (D^{-1}u)_i=(1+O(\gamma))u_i,\qquad
                \|\Gamma^{-1}\|_{*\to *}\le C .
 \end{gathered}
$$
所以扣除窗 $B_a=(I_{\rm mat}-T) f_a$ 为正，且
$$
 \begin{aligned}
        B_a(i)
         &=\frac{\gamma u_i}{2e_i}
               [\Gamma^{-1}(u K f_a)]_i
           =\frac{\gamma u_i^2}{2e_i(1+\gamma b/2)}
                     (1+O(\gamma+m^{-4}(1+m\gamma))),\\
       \theta_a=e(B_a)
         &=1-\frac1{1+\gamma b/2}+O(m^{-3}\gamma) .
 \end{aligned}                                                      \tag{4}
$$
这里 $u K f_a$ 是逐点乘积 $u_i(K f_a)_i$。特别 $0<\theta_a<1$ 且 $\theta_a\to1$。归一云窗 $\nu_a=B_a/\theta_a$ 在不同 $a$ 间逐点之比为 $1+o_m(1)$。还可逐点用以下共同窗替换，误差为相对 $o_m(1)$，
$$
                  \nu(i)=\frac{u_i^2}{m e_i},\qquad e(\nu)=1 .
$$

## 用同一报告拉回扣除窗

为从全部最高系数的符号得到比较，要把 $B_a$ 也表示为非负输入的像。取
$$
    J_a=T^{-1} B_a
       =\frac{c^+}{2n}\left(I_{\rm mat}+\frac{c^+ K c^-}{2n}\right)^{-1}
                                                c^- K f_a .         \tag{5}
$$
该恒等式由乘回 $T$ 及 $\Gamma$ 得到。说明中间的逆存在且给出正窗。在 $\|\cdot\|_*$ 中，括号与下三角块算子
$$
              (L\xi)_i=\xi_i+\frac\gamma2 u_i
                       \sum_{k<l}\sum_{j\in B_k} u_j\xi_j
                                        \quad(i\in B_l)
$$
之差至多 $C\gamma$，仍由 (3)。有
$$
             (L^{-1}u)_i=(1-\gamma/2)^{l-1}u_i,\qquad
                       \|L^{-1}\|_{*\to *}\le2 .
$$
事实上 $L^{-1}$ 在第 $k<l$ 块减掉
$(\gamma/2)(1-\gamma/2)^{l-k-1} u_{B_l} u_{B_k}^{\top}$，几何和至多一。于是 (5) 的中间逆作用于 $u K f_a$ 的结果在 $\|\cdot\|_*$ 中离 $L^{-1}u$ 至多 $C(\gamma+m^{-4})$，小于其各行相对 $u_i$ 的最小值 $(1-\gamma/2)^{m-1}\asymp m^{-1/4}$。所以 $J_a\ge0$。逐个固定 $m$，$J_a$ 受 $C_m P$ 支配，且 $n\|J_a\|_2^2\lesssim_m1$。

用同一份报告取 $f_a,J_a$，由 (1) 所引多步报告，$A_p$ 在 $Tf_a,B_a$ 上的所有混合系数都有非负下极限，误差单位是 $A_p(F_0)$。特别
$$
       A_p(f_a)\ge A_p(B_a)-o_r(A_p(F_0)).
                                                                    \tag{6}
$$
此处及 (4) 不要求各壳的响应在同一尺度上先验可比。

## 逐层读数

单窗时 $F_0=f$。用 $\nu$ 替换 (6) 中的 $B_a$，由 (4) 及逐项非负性得到
$$
                    A_p(f)\ge (1-o_m(1)-o_r(1)) A_p(\nu).
$$
$A_p^{1/p}$ 在非负窗上凹。为见此，取任意非负窗 $u,v$，则 $A_p(xu+yv)$ 为齐次实稳定式，由固定正表后沿负标签的源特化及总荷配平得到。故二元式分解为 $p$ 个系数非负的实线性式之积，几何平均凹。退化情形由连续性。将 $\nu$ 写作各层 $\nu_l(i)=u_i^2/e_i$ 在本层取值、层外为零的等权平均，得
$$
       A_p(\nu)^{1/p}\ge \frac1m\sum_l A_p(\nu_l)^{1/p}.
$$
$\nu_l/g_r$ 的物理根势为一，且高度符合 $M_p(\tau_l r)$ 的要求，由 (3) 后的比较和 $u_i^2\le4/N_l$。代入即证 (1)。
