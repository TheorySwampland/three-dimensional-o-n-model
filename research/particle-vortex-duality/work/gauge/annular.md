# 两片分离支撑上的恒源平台检验

**研究定理，推导待复核。** 用[原 GG 的反射图](arc.md#有限图上的结论)及[全空间大偏差](../current/large.md#结论)。固定实质量平方增量 $t$，物理电荷 $e$，$c_e=e/(2\pi)$，$g_t(u)=G(t,u e_0)$，$h_*=h_*(t)$。先在格距 $\epsilon$ 的正方环面上读图，先送边长，再去格距，最后送物理尺度 $L\to\infty$。取给定单侧实现，以下主公式亦允许大偏差页给出的同步次序。写 $\langle f,X\rangle$ 时把连续窗 $f$ 在正向对偶边上线积分，下标 $L$ 表 $f(\cdot/L)$。

## 一个局部旋转

用平面极坐标 $(r,\vartheta)$ 及第三坐标 $z$。对 $0<\delta<1/8$ 取一族光滑紧支窗
$$
   U(x)=\alpha(r,z)e_\vartheta,\qquad
     0\le\alpha\le1,\qquad
    \alpha=1/r\ \text{在 }1+\delta<r<2,\ |z|<1 .
$$
在 $r\le1$ 取零，在 $r=2$ 的外侧及 $|z|\ge1$ 的外侧截断。选一个非负光滑局部权 $\phi$，严格支在等式区内一个小角片，且在该片的 $1+2\delta<r<1+3\delta$ 上某个开集严格正，$V=\phi e_\vartheta$。取单值角坐标及光滑切口，使实光滑紧支 $\psi$ 在 $\operatorname{supp}V$ 的一邻域等于 $-\vartheta$。于是
$$
             F=U+\nabla\psi,\qquad
             \operatorname{dist}(\operatorname{supp}F,
                                    \operatorname{supp}V)>0 .
$$
不必保留 $F$ 的幅度上界一。图中这两片的距离至少为 $c_\delta L$。以下 $F,V,\alpha,\phi$ 都读该 $\delta$ 的一套选择。

令 $y_C=\langle F_L,u_C\rangle$，$v_C=\langle V_L,u_C\rangle$。在每个**有限**环面上读
$$
 D_{L,\delta}(H)=\mathbb E_*\prod_C \cos(H y_C),\qquad
 N_{L,\delta}(H)=-\mathbb E_*\sum_C v_C\sin(H y_C)
                                         \prod_{C'\ne C}\cos(H y_{C'}).
$$
分母严格正，分子只有同一分量在两片均有非零读数时才有贡献。对每个 $H>0$，
$$
 \boxed{\begin{aligned}
   \lim \frac{N_{L,\delta}(H)}{L^3 D_{L,\delta}(H)}
      &=\int \phi(x)\,g_t'(H/r)\,dx=:b_\delta(H),\\
   h_*&=\inf\{H>0:\ \text{某个 }\delta\text{ 有 } b_\delta(H)>0\}.
 \end{aligned}}                                                     \tag{1}
$$
$\delta$ 只用 $2^{-j}$、$j\ge4$ 即可。$g_t'$ 的任一单侧值给同一积分。这个检验不用先在环面里挑出非零的整数周期。给定 $H$ 时只用一枚局部读数和另一片上的实参数。

**证明。** 用[有限图式 (2)](arc.md#有限图上的结论)，两窗在格上不交，故没有 Maxwell 交叉项，
$$
        \frac{N_{L,\delta}(H)}{D_{L,\delta}(H)}
       =\left.\partial_s\log \mathbb E
                          e^{\langle H F_L+s V_L,X\rangle}\right|_{s=0}.
$$
在真实闭流上 $F_L$ 可换回 $U_L$，因为差是 $L\psi(\cdot/L)$ 的精确梯度。由[真实线性源极限 (1)](../current/large.md#结论)，右边的每体积原函数收敛到
$$
    \sup_{\operatorname{div}v=0}
       \left\{\int(H U+s V)\cdot v-\int A(t,v)\right\}.
$$
$s=0$ 时可在每一点取 $v=g'_{t,+}(H\alpha)e_\vartheta$，在轴及窗外取零。$g_t'(0)=0$ 由 Maxwell 上界即知。此场紧支有界，沿方位角的纯切向且不读角坐标，故确实无散，达到逐点最优。用同一 $v$ 给所有 $s$ 的仿射下界，用 $\int G(t,H U+s V)$ 给上界。上界在零可微，因为 $\phi$ 的支撑上 $\alpha=1/r$，一维凸函数的例外点只能占可数个圆柱面。两个界在零取等且导数相同。原函数均凸，故有限环面导数按所述次序收敛。$g_t$ 在 $[0,h_*]$ 为零，在 $u>h_*$ 的每个单侧导数都严格正，由零点割线即知。取 $\delta$ 足够小就得到第二行。

## 未倾斜的分量

记 $\mathscr L$ 为存在 $y_C v_C\ne0$ 的事件。若 $b_\delta(H)>0$，则
$$
 \boxed{\quad
     \liminf L^{-3}\log\Pr_*(\mathscr L)
             \ \ge\ \int g_t(H\alpha)\,dx
                           -\frac{c_e^2 H^2}2\|F\|_2^2 .
          \quad}                                                    \tag{2}
$$
由同一计算，右端即 $\lim L^{-3}\log D_{L,\delta}(H)$。在原角律中有
$$
         N_{L,\delta}(H)
           =-\mathbb E[(V_L,Y)\sin(H(F_L,Y))\,\mathbf1_{\mathscr L}].
$$
确实在补集上两个角流读数使用互不相交的分量符号，条件期望为零。对偶读数 $(V_L,Y)$ 是次高斯，参数至多 $C L^{3/2}$。用[Poisson 式 (2)](../lattice/maxwell.md#定理一有涡线代价的-villain-权)在实相位下的配分模不超过一，完成平方即得。因此对任意固定 $p>1$，
$$
              |N_{L,\delta}(H)|
                 \le C \sqrt p\,L^{3/2}
                         \Pr_*(\mathscr L)^{1-1/p}.
$$
先取各物理极限，再送 $p\to\infty$ 得 (2)。对 $h_*=0$，每个固定 $\delta$、每个 $H>0$ 都有 $b_\delta(H)>0$，所以
$$
           \lim L^{-3}\log\Pr_*(\mathscr L)=0 .
$$
这里只排除严格的体积率。即使概率按长度指数小，这个必要条件仍可能成立。

## 和单位点检验并用

以 $x,y_R$ 为沿任一轴相距物理长度 $R$ 的两点。设
$$
      P_R=\mathbb E_*
          [\mathbf1_{C(x)=C(y_R)}\eta_x\eta_{y_R}\sin a_x\sin a_{y_R}].
$$
取格点逼近，在**同一层**以 $P_1$ 除之。用[单点乘子消去](../current/unique.md#结论)及[谱底](../current/visible.md#点词与谱底)，有
$$
    \lim_{\epsilon\to0}\lim_{\rm vol}
             \frac{P_R}{P_1}=\frac{S_1(R)}{S_1(1)},\qquad
       \frac{S_1(R)}{S_1(1)}\le e^{-m_1(R-1)}\quad(R\ge1).
                                                                    \tag{3}
$$
极限中的周期律依所选单侧实现。真实单位点与 (1) 都在零磁源的同一类图上，(3) 的指数率正是 $m_1$。第一式中若直接把两份量各自送去格距而不相除，会把两份都送到零。

因而要从 $m_1>0$ 得到 $h_*>0$，足以证明如下带非零长度率的比较。对一族上述窗、某个充分小的 $H>0$ 和每个 $\delta$，只要有 $d,\sigma>0$ 可依赖 $\delta$，使在所述极限中
$$
     \left|\frac{N_{L,\delta}(H)}{D_{L,\delta}(H)}\right|
             \le e^{o(L)}\big(S_1(dL)/S_1(1)\big)^\sigma
                                  +o(L^3),
$$
就有 $h_*\ge H$。尚未得到这个比较。特别是 (2) 没有消去 $D_{L,\delta}$ 的体积代价。下页的[零场多窗](relay.md)针对的是 Maxwell 留数，不需要付这一代价。
