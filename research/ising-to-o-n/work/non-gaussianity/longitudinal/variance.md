# 大纵场下两个横轴平方的共同涨落

**研究推导，待复核。** 三维最近邻零场临界球面模型，固定整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)取态。采用[球面磁链](../tensor/apply.md)的 W，即磁场方差定标后各子列极限的四点均为 Wick。后文先在零场取热力学极限，纵场只是对该态作有限支撑的指数倾斜。尺度取无穷多二进 $R$，要求对某个 $1<\rho<3/2$ 有
$$
             b_r/b_R\le C(R/r)^\rho\qquad (1\le r\le R),
      \qquad b_r^2=K_{\rm lat}(r e_1).
                                                                    \tag{1}
$$
特别地，若 $m_R=R^3 b_R$ 的上增长指数大于 $3/2$，则选 $R^\rho b_R$ 的历史纪录即可。下文给出 W 在这些尺度强制的一个**必要条件**。检验只涉及纵场中的平方振幅，不用对路径历史条件化。

## 两个平方之差和两者之和

令 $n$ 为纵向单位色，$a,b$ 为两个互相正交的横向单位色。用 $g_R=\langle z_0\bar z_{Re_1}\rangle$，其中 $z=s^1+\mathrm i s^2$。对光滑实紧支窗 $g,v$ 记
$$
 \begin{aligned}
 X_c(g)&=\frac{\sqrt2}{R^3\sqrt{g_R}}
                 \sum_i g(i/R)\,c\cdot s_i ,\\
 D_T(v)&=\frac1{m_R}\sum_i v(i/R)\,s_i^{\mathsf T}T s_i,\qquad
 Q_c(v)=D_{cc^{\mathsf T}-I/N}(v)\quad (|c|=1).
 \end{aligned}
$$
$T$ 为实对称无迹矩阵。$f$ 为非负光滑紧支非零窗，$\langle\cdot\rangle_t$ 为乘 $e^{tX_n(f)}$ 后的期望，$t\ge0$。在[联合磁链](../tensor/apply.md#结论)的共同子列上，用 $G,K$ 表极限核，$G(e_1)=K(e_1)=1$，其中 $K$ 是 $K_{\rm lat}/b_R^2$ 的分离极限。写
$$
    p=G*f,\qquad (u,w)_G=\iint u(x)G(x-y)w(y)\,dx\,dy
$$
并相应定义 $(u,w)_K$。有 $2\alpha^2 G^2\le K\le4\alpha^2G^2$，$\alpha>0$。

对每个固定 $t$，
$$
 \boxed{\begin{aligned}
    \lim_R \operatorname{Var}_t (Q_a(v)-Q_b(v))
                   &=\tfrac12(v,v)_K,\\
    \lim_R \operatorname{Cov}_t (Q_a(v),Q_b(v))
                   &=-\tfrac1{4N}(v,v)_K+
                                \frac{\alpha^2 t^2}{N^2}(pv,pv)_G,\\
    \lim_R\operatorname{Var}_t (Q_a(v)+Q_b(v))
                   &=\frac{N-2}{2N}(v,v)_K+
                              \frac{4\alpha^2 t^2}{N^2}(pv,pv)_G .
 \end{aligned}}                                                       \tag{2}
$$
特别是对于非负非零 $v$，两个不同横轴平方的相关系数在先送格距、再令 $t\to\infty$ 后趋于一。在零场该系数恰是 $-1/(N-1)$。第一式与第三式有相同的张量单位，尤其第一式右侧不会随 $t$ 放大。

## 只需单个颜色平面上的连通式

更一般地，对任意实对称无迹 $T,U$、向量 $c$，有
$$
 \begin{aligned}
    \lim_R\langle D_T(v)\rangle_t
       &=\tfrac12\alpha t^2\,n^{\mathsf T}T n\int v p^2 ,\\
    \lim_R\operatorname{Cov}_t(D_T(v),X_c(g))
       &=\alpha t\, c^{\mathsf T}Tn\,(pv,g)_G,\\
    \lim_R\operatorname{Cov}_t(D_T(v),D_U(w))
       &=\tfrac14\operatorname{tr}(TU)(v,w)_K
                         +\alpha^2 t^2 (Tn)\cdot(Un)\,(pv,pw)_G .
 \end{aligned}                                                       \tag{3}
$$
这里并未预设任意多个不同平面的张量有同一条全阶公式。

先令 $T,U$ 同在一个二色平面，迹都为零。用[全部含磁腿的连通式](../tensor/apply.md#结论)，磁指数中放两枚标签到同一个连通块有因子 $t^2/2$，两张量时该块有两种先后次序。没有磁腿的张量对给第一项，常数由 $T=U=\operatorname{diag}(1,-1,0,\ldots)$ 时读到 $\Re z^2$ 确定。纯磁指数相除消去。这给出 (3)。前两式对 $T$ 线性，已经可以直接推广。

第三式的扩张只需横向对称。将颜色基首轴取作 $n$。对角差 $T_j=nn^{\mathsf T}-e_je_j^{\mathsf T}$，$j>1$，其自配对由同平面式确定，任意两个之差也是同平面词中的单个张量。互换两条横轴不动磁源，用差的自配对即可确定任意 $T_j,T_k$ 在指定 $v,w$ 下的交叉值。非对角基 $e_j e_k^{\mathsf T}+e_k e_j^{\mathsf T}$ 的自配对仍已知，和任何其它基的交叉值都由一条横轴反号而消失。代入 $T=aa^{\mathsf T}-I/N,\ U=bb^{\mathsf T}-I/N$ 等即得 (2)。

说明积分极限。取 $\rho'$ 在 $3/2$ 与三之间，则 (1) 蕴含[普通增长 (1)](../twoplane/regular.md#结论)及分离磁链所需的宽纪录。格边 $\epsilon R$ 的一座小胞内，实际定标磁窗和张量窗的任意固定阶范数分别至多 $C_j\epsilon^{3-\rho'/2}$ 和 $C_j\epsilon^{3-\rho}$，窗系数上界固定。前者用普通磁矩上界和 $X_{\epsilon R}/X_R\lesssim\epsilon^{3-\rho'}$，后者用[二荷盒和 (1)](../../large-charge/tensorhardy.md#结论)及 $\sum_{Q_{\epsilon R}}K_{\rm lat}\lesssim\epsilon^{3-2\rho} R^3 b_R^2$。一对槽落在同一小胞或相邻小胞时，限制这两窗，其余全取总窗。对非负系数的实磁腿与实二荷的同平面词，实配对中经过二荷的横向开链或闭圈用矩阵连乘，换成实二荷正轴的磁端可上控绝对值，偶圈只付迹二、奇圈为零，见[混色控制](../tensor/coarse.md#两种混色表)。也可先对同一个实二荷计算再做上面的基变换。故近对尾能用这两份小窗范数相乘，再乘 $O(\epsilon^{-3})$，结果趋零，含重合格点。有限阶积分于是只读分离核。指数级数尾用磁窗的一致高斯矩母函数、张量固定高矩和 Hölder 直接控制，固定 $t$ 后成立。

## 一个有限图判据

写 $A=\sum_i v_i(a\cdot s_i)^2,\ B=\sum_i v_i(b\cdot s_i)^2$，$v_i\ge0$。若能在上述图上对非负纵向场 $h$ 得到
$$
              \operatorname{Var}_{h}(A+B)
                    \le C_N\,\operatorname{Var}_{h}(A-B),           \tag{4}
$$
则 W 蕴含 $\limsup\log m_R/\log R\le3/2$，特别排除[时间预算](../twoplane/budget.md)中上指数二的情形。只需 (4) 对每条 (1) 的某个子列、某对固定光滑正窗 $f,v$ 及无界列的固定 $t$ 在格距极限成立，常数甚至可以是 $o(t^2)$。因为 $p$ 严格正、$(pv,pv)_G>0$，而 $(v,v)_K$ 有限。反过来 (2) 正好给未能排除 W 时 (4) 所需常数的二次发散率。若只求一次可验证的检验，可以直接用 (2) 给出的下界，毋须先证明任意图的一致比较。

(4) 在这里是待证问题。分开测试 $i,j$ 时，不能把 $\operatorname{Cov}_{h}((a\cdot s_i)^2,(b\cdot s_j)^2)$ 逐项假设为非正。即使只有两点、两处纵场都严格正，在耦合 $J=0$ 处这项为零，而对 $J$ 的一阶导数是两点各自横向平方与纵向坐标的协方差的乘积，严格正。确实条件于单点纵坐标 $x$ 后，横向平方均值为 $(1-x^2)/(N-1)$。对该点再给定 $|x|$，纵向均值 $|x|\tanh(h|x|)$ 严格递增，故单点协方差严格负。
