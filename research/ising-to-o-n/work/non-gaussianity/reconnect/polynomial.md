# 固定高荷的跨尺度幂下界

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，$N=3,4$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态，先送热力学极限。用[逐项积](product.md)的 $G_{ij},g_R,X_R$ 和[壳窗](backward.md#单步比较)的 $I_R=\{x:aR\le |x|\le bR\},\ a_k(h)=\langle z_0^k\bar z_h^k\rangle/k!$。这里 $0<a<b<\infty$ 固定。记 $G_i=G_{0i}$，$V(0,h)=\sum_i G_i h_i$，
$$
   \mathcal H_R=\{h\ge0:\operatorname{supp}h\subset I_R,\
           V(0,h)=1,\ \|h\|_\infty\le C_* /(R^3 g_R)\},\qquad
        m_k(R)=\min_{h\in\mathcal H_R} a_k(h).
$$

## 结论

给定常数 $C_0<\infty$。对充分大的二进半径 $r\le s$ 仅要求
$$
             X_r\le C_0 r^3g_r,\qquad X_s\le C_0 s^3g_s .           \tag{1}
$$
取 $C_*$ 充分大后，每个固定整数 $k\ge2$ 均有
$$
   \boxed{\qquad
      a_k(h)\gtrsim_k \left(\frac{g_s}{g_r}\right)^{k(k-1)/2}
                                         m_k(r)
                   \qquad(h\in\mathcal H_s).
    \qquad}                                                        \tag{2}
$$
常数也可依赖 $a,b,C_*,C_0$ 及模型。无需 Wick 性、牛顿二点或二荷纪录，中间尺度没有条件。特别四荷只损失六次幂。与[一般分量的跨越](gap.md#没有中间条件的一步)相比，若二进间距为 $l$，且 $s g_s/(r g_r)$ 有下界，则对负对数只增加 $O_k(1+l)$。

## 带共同反端的逐项积

先在有限图。给定 $k-2$ 枚非负窗组成的表 $D$，允许重复，定义
$$
      Q(i,j)=\left\langle z_0^k
            \left(\prod_{d\in D}\bar z_d\right)\bar z_i\bar z_j\right\rangle ,
                      \qquad K(i,j)=G_{ij} Q(i,j) .
$$
对各格点展开非负窗，再用[两个平面半径的排序](product.md#有限图上的结论)，可得
$$
                              K\succeq0 .                           \tag{3}
$$
具体地，固定格点反端表 $D$，沿用该处的两角 $\phi-\psi,\phi+\psi$。令 $\omega(\phi)=k\phi_0-\sum_{d\in D}\phi_d$。对实列 $f$，两份标签的和在该证明中换成
$$
  \begin{aligned}
     &r_0^k\left(\prod_{d\in D} r_d\right)
                       F(\phi)\overline{F(\psi)},\\
     &F(\phi)=\sum_j f_j(u_j^2-v_j^2)
                           \exp\{\mathrm i(\omega(\phi)-2\phi_j)\}.
  \end{aligned}
$$
前面的系数是各点分配符号的非负系数多项式，$F$ 不含分配符号，故其余计算逐项不变。同点标签无需约去。局部热力学极限也满足 (3)。

另一个方向来自[平面源的稳定性](../../continuity/cone-source.md#两个独立荷源及定向作用)，适用于一切固定有限分量。对 $Q$ 的两个变量以双线性延拓到窗。先固定 $k$ 枚正腿和 $D$，余下齐次负源二次式 $Q(x,x)$ 实稳定，故对非负 $u$ 且 $Q(u,u)>0$，
$$
    Q(i,u)Q(j,u)-Q(u,u)Q(i,j)
$$
作为 $i,j$ 的矩阵半正定。确实先取严格正 $u$，对任意实窗 $v$，由 $Q(v+tu,v+tu)$ 的实根判别式即得，再用连续性。按 Cauchy 及 $Q(i,i)\ge0$，
$$
 \begin{aligned}
       Q(i,j)&\le 2Q(i,u)Q(j,u)/Q(u,u),\\
       Q(p,p)Q(W,W)&\le Q(p,W)^2 \qquad(p,W\ge0).
 \end{aligned}                                                       \tag{4}
$$

## 同时选择两份权

取 $p^0\in\mathcal H_r$ 满足 $\|p^0\|_\infty\le C_* /(2r^3g_r)$，外端给定 $W^0=h\in\mathcal H_s$。内窗的存在性在末节核对。固定这两份支撑，允许各自其上的正权变化，仍要求 $V(0,p)=V(0,W)=1$。记
$$
   B_l=B_l(p,W)=\langle z_0^k\bar z_p^{k-l}\bar z_W^l\rangle
                                     \qquad(0\le l\le k).
$$
这些量在两个闭单纯形上都严格正。事实上 $G_i>0$ 由连通性和固定正路径得出，同一方法用固定条数的正路径得出每个格点表的正性。也可在路径的有限邻域内用固定总边副本数的正项，外部与该邻域断开的真空配分与原配分相差至多固定倍数。故每个 $\log B_l$ 在当次固定半径的闭约束集上有有限下界，允许这一下界依赖半径。

取 $C>k(k+1)$，极小化
$$
    \sum_{l=0}^k\log B_l
          -C\left(\sum_i G_i p_i^0\log p_i
                             +\sum_j G_j W_j^0\log W_j\right).
$$
各和只在相应的正支撑上。趋近边界时目标趋向正无穷，故可在相对内部取极小值。写 $d_*=k(k+1)/2$。把各 $\log B_l$ 的 Euler 导数对 $l$ 求和，关于 $p,W$ 各得 $d_*$，故拉格朗日乘子方程为
$$
       p_i\sum_l\partial_{p_i}\log B_l+(C-d_*)G_i p_i=C G_i p_i^0,
            \qquad
       W_j\sum_l\partial_{W_j}\log B_l+(C-d_*)G_j W_j=C G_j W_j^0 .
$$
即使两个窗支撑相交，也把它们当作两组独立参数。所有项非负，由 $C>2d_*$ 得
$$
 \begin{gathered}
             p\le2p^0,\quad W\le2W^0,\quad p\in\mathcal H_r,\\
       p_i\partial_{p_i}\log B_l\lesssim_k r^{-3},\qquad
       W_j\partial_{W_j}\log B_l\lesssim_k s^{-3}
                                 \quad(0\le l\le k).
 \end{gathered}                                                      \tag{5}
$$
这里 $G_i\lesssim g_r$ 在 $I_r$，$G_j\lesssim g_s$ 在 $I_s$，由 (1) 和[轴值和与盒内和](../../large-charge/tensorhardy.md#轴值和与盒内和)得到。没有除以任一 $B_l$ 的统一下界。

## 两枚指定腿的联合密度

对 $1\le l<k$，在 (3)、(4) 取共同表 $p^{k-l-1} W^{l-1}$，于是
$$
             Q(p,p)=B_{l-1},\qquad Q(p,W)=B_l,\qquad
                         Q(W,W)=B_{l+1}.
$$
指定一枚 $p$ 时，依另一枚为 $p$ 或 $W$，由 (5) 分别有
$$
         p_i Q(i,p)\lesssim r^{-3}B_{l-1},\qquad
         p_i Q(i,W)\lesssim r^{-3}B_l .
$$
指定 $W$ 也有相应的两式。由 (4) 第一式依次取 $u=p,W$，得到
$$
    p_i p_j Q(i,j)\lesssim r^{-6}B_{l-1},\qquad
       W_i W_j Q(i,j)\lesssim s^{-6}B_{l+1}.                        \tag{6}
$$
对于混合指定，取 $\lambda=B_{l-1}/B_l$ 及 $u=p+\lambda W$。由 (4) 第二式 $\lambda B_{l+1}\le B_l$，所以
$$
    p_iQ(i,u)\lesssim r^{-3}B_{l-1},\qquad
    W_jQ(j,u)\lesssim s^{-3}B_l,\qquad Q(u,u)\ge B_{l-1}.
$$
再用 (4) 第一式，
$$
                     p_iW_j Q(i,j)\lesssim r^{-3}s^{-3} B_l.       \tag{7}
$$
这里需用到相邻三项的一阶导数控制。只知道混合表上两份单点边缘的高度并不直接控制联合密度。

由 (6) 和 $X_{Cr}\lesssim_C r^3g_r,\ X_{Cs}\lesssim_C s^3g_s$，
$$
                 K(p,p)\lesssim g_r B_{l-1},\qquad
                   K(W,W)\lesssim g_s B_{l+1}.
$$
另一方面，对任意固定 $\delta>0$ 都有 $c(\delta)>0$ 使
$$
           \#\{v: |v|\le 2b s,\ G(v)<c(\delta)g_s\}
                                \le\delta s^3                       \tag{8}
$$
于充分大的 $s$，见末节。对每个 $i$ 应用于 $v=j-i$，(7) 给这些小值的贡献至多 $C\delta B_l$。取 $\delta$ 充分小，便有 $K(p,W)\gtrsim g_s B_l$。于是 (3) 给
$$
                   \boxed{\qquad
       \frac{B_{l+1}}{B_l}\gtrsim_k
                  \frac{g_s}{g_r}\frac{B_l}{B_{l-1}} .
                      \qquad}                                      \tag{9}
$$

## 初始比值

对任何 $V(0,p)=V(0,W)=1$ 的非负窗有 $B_1/B_0\ge1/k$。在[两种平面源的实稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)中取
$$
             Z(x,t)=\left\langle
                  \exp\{-\mathrm i x z_0-\mathrm i\bar z_{p+tW}\}
                                  \right\rangle,\qquad
        \partial_x^j Z(0,t)=(-1)^j a_j(p+tW).
$$
这里将带横线的线性窗按系数复线性延拓。总荷筛选给出第二式。对每个 $j\ge1$，$\partial_x^j Z(0,t)/\partial_x^{j-1} Z(0,t)$ 将上半平面映到闭下半平面。确实在稳定多项式逼近中固定 $\operatorname{Im}t>0$，先取 $j-1$ 次 $x$ 导数，再将 $x$ 方向的对数导数取在上半平面，沿实轴边界取限即可。分母极限是非零的稳定一元多项式，不在上半平面消失。因而 $a_j(p+tW)/a_{j-1}(p+tW)$ 在零处的导数非负，由在 $t=\mathrm i\epsilon$ 的虚部取限得到。各阶常数项正，故
$$
      k B_1/B_0
         =\left.\frac d{dt}\log a_k(p+tW)\right|_{t=0}
        \ge \left.\frac d{dt}\log a_1(p+tW)\right|_{t=0}=1 .
$$
热力学极限保持这一有限阶不等式。迭代 (9)，乘起 $B_1/B_0$ 至 $B_k/B_{k-1}$，共付 $1+\cdots+(k-1)$ 次幂。用 $W\le2h$、逐项非负及 $p\in\mathcal H_r$，得到 (2)。

## 普通磁比较的两个推论

最后说明 (8)。对 $R=r,s$，由 (1) 及轴值和比较，有 $g_{\lfloor cR\rfloor}\lesssim_c g_R$ 于每个 $0<c<1$。因此[从一批小点到轴值](gap.md#从一批小点到轴值)中的格点解析插值证明可用于 $G(v)/g_R$。具体在半径 $\epsilon R$ 到 $(2b+2)R$ 的固定环带，沿各坐标有半径 $\eta_\epsilon R$ 的解析插值及统一上界。若至少 $\delta R^3/2$ 个格点的值低于 $t$，用该页 (5) 的格段、立方体和相交流程传播到 $Re_1$，便有 $1\le C_{\epsilon,\delta}(t+e^{-cR})^\alpha$。取 $\epsilon$ 先小到内部小球至多有 $\delta R^3/2$ 个点，再取 $t$ 足够小，即得 (8)。

特别地在 $I_R$ 至少有固定正比例的点满足 $G_i\gtrsim g_R$。故可取 $p^0$ 为内壳指示除以其 $V(0,\cdot)$，使高度条件在预先充分大的 $C_*$ 下成立。整个证明只需固定一次 $C_*$，不需沿相邻区间反复增大。
