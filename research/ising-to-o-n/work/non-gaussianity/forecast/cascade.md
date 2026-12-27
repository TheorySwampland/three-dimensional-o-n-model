# 连续宽纪录区间中的两内两外磁亏损

**研究推导，待复核。** 这是[近场消失](contact.md#结论)的格点版本。把相邻尺度的量同时取上界后，三张实横色报告壳给出一个正幂。不要求内外倍率先固定，不要求内外各自的磁亏损同阶。区间内每个二进尺度须有共同的宽纪录常数。

## 结论

三维最近邻零场单位球面，固定有限 $N\ge3$，偶周期磁化率端点先取同温周期热力学极限，假设 W。用 $z=s^1+\mathrm i s^2$ 的 $G,g_r$，$B$ 为[两对四阶型](../axispair/angle.md#结论)。沿用[两盒共同转移](union.md#设定和结论)，令 $Q_t$ 为格点半边长 $t$ 的立方盒，$O=s(8,16,32)+Q_s$。外端 $s$ 和区间 $I=[r_-,r_+]$ 中每个二次幂都是 $3/2<\rho<2$ 宽二荷纪录，$r_\pm,s$ 均为二次幂，$r_+\le s$。取
$$
   a=\frac{\mathbf1_O}{s^3\sqrt{g_s}},\qquad
   b_{x,r}=\frac{\mathbf1_{x+Q_r}}{r^3\sqrt{g_r}},\qquad
                   q_r=g_s/g_r .
$$
记 $\Delta_r$ 为 $Q_r$ 上均匀磁窗的自身方差归一亏损。取 $0\le\psi\le1$ 光滑，支在单位开盒，有一块固定正底，$\zeta=\psi^{16}$。置
$$
     M_r(x)= B(a,a;b_{x,r},b_{x,r}),\qquad
        M_r=s^{-3}\sum_x\zeta(x/s)M_r(x) .
$$
在 $I$ 上只看二次幂。存在 $c>0,C<\infty$ 和 $r_0$，只依赖固定数据，凡 $r_-\ge r_0$，对每个 $r\in I$ 有
$$
 \boxed{\begin{aligned}
   M_r \le C\sup_{t\in I}
         \min(r/t,t/r)^c
        \left[q_t\Delta_t+(\Delta_t+\Delta_s)^{1+c}
                    +(t/s)^c\Delta_{64s}
                    +\mathbf1_{\{r_-,r_+\}}(t)M_t\right].
 \end{aligned}}                                                     \tag{1}
$$
右端 $64s$ 不必是纪录。左边是两个窗在**各自的方差单位**的混合亏损。若要相对于两窗的二点积比较，因 $G(a,b_{x,r})^2\asymp q_r$，还须除以 $q_r$。

例如在某列这样的区间上，若 $\Delta_t,\Delta_{64s}\le C_0\Delta_s$ 于 $I$，且两端点 $M_{r_\pm}\le C_0\Delta_s$，则
$$
       M_r\lesssim_{C_0}\Delta_s
             \big[(r_-/r)^c+(r/r_+)^c+\Delta_s^c\big] .             \tag{2}
$$
这里用 $q_t\lesssim t/s$，并可先缩小 $c$ 至小于一。即使 $\Delta_s$ 比任何距离的固定负幂都小，(1) 也按真实亏损而非绝对单位估计。

## 一个带权极大位置

反设不存在 (1) 的常数。令指数 $\epsilon\downarrow0$，取 $r_-\to\infty$ 的反例使左端与右端去掉 $C$ 后的比趋于无穷。将反例位置暂记为 $r'$，在 $I$ 取 $r$ 使
$$
              M_r\min(r/r',r'/r)^\epsilon
$$
最大。由对数距离的三角不等式，同一无穷比在 $r$ 仍成立。写 $m=M_r>0$。于是在全部固定倍数 $t/r$ 上（只要 $t\in I$）
$$
 \begin{gathered}
       M_t\le m\max(t/r,r/t)^\epsilon ,\\
       q_t\Delta_t+(\Delta_t+\Delta_s)^{1+\epsilon}
          +(t/s)^\epsilon\Delta_{64s}
                      +\mathbf1_{\{r_-,r_+\}}(t)M_t=o(m).
                                                                    \tag{3}
 \end{gathered}
$$
下文各极限均在这列位置上取。先固定任何需要的几何常数，再使用 (3)。因此未要求[两盒共同转移](union.md#设定和结论)中的幂对这些常数一致。

由 $B(a,a;\cdot,\cdot)$ 的逐项非负性，$r_+/r$ 必趋于无穷，否则比较两窗的直接包含关系和固定倍率的磁单位，$M_{r_+}\gtrsim m$。特别 $r/s\to0$。还有 $r/r_-\to\infty$。为说明后一项，记
$$
          \mu_{uv}=B(a,a;\mathbf1_{\{u\}},\mathbf1_{\{v\}}).
$$
这张表逐项非负且半正定。由[两对比较](../summable/average.md#两对变量的正性)和[盒方差](../twoplane/regular.md#结论)，
$$
            \sum_{u,v\in Q_{3s}}\mu_{uv}\lesssim
                                      s^6g_s\Delta_{64s}.          \tag{4}
$$
这是把每份源按 $s^{-3}/\sqrt{g_s}$ 的高度包进 $Q_{64s}$，其均匀方差在 $g_s$ 单位有固定上下界。另对固定 $C_2$ 和 $|h|\le C_2 r$，
$$
  |\zeta((u+h)/s)-\zeta(u/s)|
     \lesssim_{C_2}(r/s)^{1/2}\zeta(u/s)+(r/s)^8 .                 \tag{5}
$$
这是一次差分的均值界用于 $\psi$，再按 $\psi(u/s)$ 是否超过 $(r/s)^{1/2}$ 分开。

若 $r/r_-$ 有界，则能以有限多个固定平移的 $Q_{r_-}$ 覆盖 $Q_r$。先用非负性，再用半正定性对这些窗作 Cauchy，$M_r(x)$ 至多为相应 $M_{r_-}(x+h)$ 之和的固定倍。换回原平移权时用 (5)。额外的常数权部分由 (4) 至多为
$$
       C (r/s)^8 (s/r)^3 q_r\Delta_{64s}=o(m),
$$
因为每对点至多出现在 $C r^3$ 个平移盒中。于是 $m\lesssim M_{r_-}+o(m)$，也与 (3) 矛盾。

## 一份非零的径向差核

按[宽纪录的分离核](divisor.md#初始极限)取子列，内盒坐标 $i/r$ 上 $G(i,j)/g_r$ 的极限为正 Yukawa 混合 $\mathcal G$，有 $\mathcal G(t)\lesssim t^{-\rho}$ 于 $t\le1$。每个固定 $L\ge1$ 为二次幂时，$Lr$ 最终在 $I$ 内。由[普通轴值的向内上界](../twoplane/regular.md#结论)在 $Lr$ 应用，$\mathcal G(L)\gtrsim L^{-\rho}$。故 $\int_0^R t\mathcal G(t)\,dt$ 在无穷远有正的上增长指数。

在差变量上取正测度
$$
       \nu_r=\frac1{m s^3 r^3 g_r}\sum_{u,v}
                             \zeta(u/s)\mu_{uv}\delta_{(v-u)/r}.
$$
对任意固定 $L>0$，取二次幂 $t$ 满足 $2Lr\le t<4Lr$。相距至多 $Lr$ 的每对点同时出现在至少 $c_0t^3$ 个 $x+Q_t$ 中。因此
$$
        \nu_r(B_L)\lesssim\frac{t^3 g_t M_t}{r^3 g_r m}+o_L(1).
                                                                    \tag{6}
$$
主项常数与 $L$ 无关。换权仍用 (5)，相对误差趋零，常数部分由 (4) 及 (3) 去掉。按紧集取极限 $\nu$。由 (3)、(6) 和 $\mathcal G$ 递减，先略放宽半径再取极限，得到
$$
                    \nu(B_L)\lesssim\int_{B_L}\mathcal G(z)\,dz
                                   \qquad(L>0).
$$

对内区固定连续紧支窗 $f$，用
$$
   [f]_{x,r}(u)=\frac{f((u-x)/r)}{r^3\sqrt{g_r}},\qquad
       \operatorname{av} Z=s^{-3}\sum_x\zeta(x/s)Z(x)
$$
作记号。于是
$$
    \frac1m\operatorname{av} B(a,a;[f]_{x,r},[h]_{x,r})
                 \longrightarrow\int d\nu(z)\int f(u)h(u+z)\,du .   \tag{7}
$$
确实在左侧把中心权移到第一点，用 (5)、(6)、(4) 控制误差，再对两窗的积作 Riemann 和，收敛对有界位移一致。若 $f=h$ 为非负且在单位立方盒上至少为一，左侧至少为一。故 $\nu\ne0$。下证它的空间转动平均满足[三壳不等式 (2)](shell.md#设定与结论)，由该文 (3) 将得矛盾。

## 三张壳只在内盒

固定[三个颜色的实横向报告](shell.md#从薄壳到分立矩阵)，此处先用光滑厚壳，$Q$ 为其中逐点精度，$n_1,n_2$ 为两列连续输入。取固定二次幂 $L\ge1$ 使所有支撑在边长 $2L$ 的内盒中。取 $Q$ 的格点样本，按[两盒的单位](union.md#设定和结论)使用 $Y,U,K$。对向量窗 $f$，下文写 $[f]_{x,r}$ 为标记，相当于配 $Y$ 的权 $f((u-x)/r)/\sqrt{r^3}$，即配原自旋乘 $\sqrt2$ 时用上节的格点权。外标记取 $X=a(1,-1,0)^\top$，其余色为零，读出时也用原自旋乘 $\sqrt2$。逐点精度在 $Y$ 单位作用。

令 $T$ 为该份格点报告的逆式 $P$，$P_Q$ 为内核 $\mathcal G$ 上的相应算子。则
$$
   T[n_i]_{x,r}=[f_{i,r}]_{x,r},\qquad
   f_{i,r}\longrightarrow P_Q n_i\quad\text{一致},
       \qquad TX=X+\sqrt{q_r}\,[h_{x,r}]_{x,r},\quad
                       \|h_{x,r}\|_\infty\lesssim_L1 .
$$
第一、二式用核在内盒的格胞收敛，近对行和由 $\rho<2$ 的上界一致去掉，见[近场的逆式](contact.md#局部单位及报告)。最后一式是[两盒的核 (2)](union.md#两份磁单位拼接)在异盒只付 $\sqrt{q_r}$，随后用内盒的有界逆。$h_{x,r}$ 只支在内盒。

简记 $q=q_r,\ M=M_{Lr}(x),\ D=\Delta_{Lr},\ \delta=D+\Delta_s$。在 $0<t\le1$ 上用
$$
           E=X+t[n_1]_{x,r},\qquad F=[n_2]_{x,r}.
$$
这两个输入都在闭未来锥。按[共同转移 (1)](union.md#设定和结论)、[负四阶的三比一展开](contact.md#只读一根零方向分量)，
$$
 \begin{aligned}
 B(a,a;[\ell f_{1,r}]_{x,r},[\ell f_{2,r}]_{x,r})
       \ \ge -C_L\left(
            \frac{\sqrt q}t M+
           \frac{(t+\sqrt q)^2}t\sqrt{M D}
          +\frac{(t+\sqrt q)^3}t D
          +\frac{(M+\delta)^{1+b}}t
                     \right) .                                    \tag{8}
 \end{aligned}
$$
$b>0$ 可依赖此处全部固定数据。确实三枚 $X$ 的项恒零，两枚 $X$ 给所求量乘 $6t$ 及一份 $O_L(\sqrt q M)$，一枚 $X$ 的各项用两对 Cauchy 至多付 $C_L\sqrt{M D}$ 乘局部标签系数。零枚 $X$ 的项用共同内窗四阶界，报告误差用[两盒亏损 (3)](union.md#两份磁单位拼接)。整个估计允许 $t$ 随中心确定选择。

## 每个中心各自选一次系数

由 (3) 及普通核固定倍率比较，
$$
              \operatorname{av} M\lesssim m,\qquad
                    qD=o(m),\qquad \delta^{1+\epsilon}=o(m).
$$
同时逐点 $M\lesssim_L q\to0$。先选 $\tau\to\infty$ 足够慢使 $\tau\sqrt q\to0$ 及 $\tau^2q D=o(m)$，再将 (8) 的 $b$ 缩小到至多 $1/4$。在该式取
$$
                    t=\tau\sqrt q+(M+\delta)^{b/2}.
$$
$t$ 一致趋零。第一项平均至多 $C m/\tau$。末项平均至多
$$
      C\left[\delta^{1+b/2}+(\sup M)^{b/2}\operatorname{av} M\right]
                          =o(m),
$$
这里用 $\epsilon\to0$，所以可以晚于所有壳参数才确定 $b$。第三项平均至多
$$
   C D\big[\tau^2 q+(\operatorname{av}M)^b+\delta^b\big]=o(m),
$$
其中 $D\,m^b\lesssim D^{1+b}+m^{1+b}$。第二项用 Cauchy 至多为第三项平均及 $\operatorname{av}M$ 的几何平均乘常数。故 (8) 右边平均为 $o(m)$。

用一致收敛把 $f_{i,r}$ 换回 $P_Q n_i$，费用为 $o(1)\operatorname{av}M=o(m)$。由 (7)，$\nu$ 的差核在 $\ell P_Q n_1,\ell P_Q n_2$ 上非负。由于这些测试是径向的，转动平均的 $\nu$ 仍有同样性质，且不为零。这与[三壳的严格改进](shell.md#中壳的严格负项)矛盾，证明 (1)。

这里使用每一固定几何只须一份正幂的转移，得到的指数 $c$ 未作数值估计。若只知道两端为宽纪录，区间内部可能没有 (6) 同时用到的普通核向内、向外比较，此时未由本页得到同一结论。
