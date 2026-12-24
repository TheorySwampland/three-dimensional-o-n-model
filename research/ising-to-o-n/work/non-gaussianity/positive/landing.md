# 终于内盒真点的旧桥，在途恢复与条件一访

**研究推导，待复核。** 沿用[随机到达位置的真点恢复](crossing.md)的三维最近邻零场铁磁单位球面，固定整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态工作，先送热力学极限。内端 $r$ 为可积二荷纪录，$1<\rho<3/2$，外端 $R$ 为宽二荷纪录，$3/2<\rho'<3$。未假设 W、牛顿核、红外振幅下界或荷比下界。

## 结论

取 $8r\le L\le R$。外起点窗 $w\ge0$ 支在 $Q_{C R}\cap\{x_1<-2R\}$，要求
$$
            \sum_x w_x\lesssim1/\sqrt{g_R},
                          \qquad V(w,0)\gtrsim\sqrt{g_R}.
$$
例如可取 $w=\delta_{-3R e_1}/\sqrt{g_R}$。记 $g=g_r,\ b=b_r,\ m_r=r^3 b$。固定内端 $j\in Q_r$，令 $\mathbb P_j$ 为从 $w$ 到 $j$ 的普通桥概率。对固定探针 $i\in Q_r$ 和 $f\ge0$，$\operatorname{supp}f\subset Q_r,\ \|f\|_\infty\lesssim(r^3\sqrt g)^{-1}$，有
$$
 \boxed{\begin{aligned}
    &\mathbb P_j\left\{\sup_\tau
      \left(\frac{|V_q(i,f)-V(i,f)|}{\sqrt g}
           +\frac{|H_i^q(f,f)-H_i(f,f)|}{b}\right)>\epsilon\right\}
                      \lesssim_{\epsilon,M,\eta}\Delta,\\
    &\Delta=(R/L)^2(r/L)^M+(r/L)^{1/2-\eta}.
 \end{aligned}}                                                       \tag{1}
$$
这里 $M,\epsilon>0,\ 0<\eta<1/2$ 任意固定，$\tau$ 取到首次抵达 $x_1=-L$，含到达时及此前各次停留内部的前缀，$q=q_\tau$ 是已扣时间后的当前图。常数对 $i,j$ 一致，允许 $i=j$。只需处理 $L/r$ 足够大，此时 $V(w,j)\asymp\sqrt{g_R}$，由轴向比较和[轴点邻域反射差](../../large-charge/endpointspread.md)的单步差证明得到。具体地，保持第一坐标的固定比例分离，跨空层取一次差，谱锥给每步 $O(\sqrt{g_R}/R)$。

对方盒窗
$$
                   f=\mathbf1_{Q_r}/(r^3\sqrt g)
$$
令 $\mathbb P_f$ 为 $w\to f$ 的普通桥概率，$\mathcal F_\tau$ 不读真实终点。记 $T$ 为整条桥在 $Q_r$ 的实际时间。存在常数 $a>0$，对 $0<\delta<1$ 有
$$
 \boxed{\begin{aligned}
      \mathbb P_f\left\{\inf_\tau
           \mathbb E_{\mathbb P_f}[T\mid\mathcal F_\tau]<a m_r\right\}
                      &\lesssim_{M,\eta}\Delta,\\
      \mathbb P_f\left\{\inf_\tau
           \mathbb P_f\{T\ge a m_r/2\mid\mathcal F_\tau\}<\delta\right\}
                      &\lesssim_{M,\eta}\Delta+\delta .
 \end{aligned}}                                                       \tag{2}
$$
在此之前尚未扣到内盒。故两式均是**正在走的那条桥**在当前余图上，从任意实际到达位置走向 $f$ 的条件估计。若 $L/r\to\infty$ 且 $R/L$ 至多是 $L/r$ 的任一固定次幂，第一式右侧可取 $O((r/L)^{1/2-\eta})$。不需要 $L/r$ 是 $R$ 的正幂。

## 在任意中间尺度换端

取 $r\ll s\ll L$，先不要求 $s$ 为纪录。置
$$
      a_s=s^{-3}\sum_{x\in Q_s} V(0,x),\quad
      B(s)=\max_{l\le s}(l/s)^{\rho'} b_l,\quad
      \xi=\sqrt{g_R/a_s},\qquad d=\sqrt{r/s}.
$$
由[向外的逐点尺度比较](../../continuity/prediction.md#逐点的尺度比较)分别用于普通轴值及二荷平方，[内外两端的普通增长](../twoplane/regular.md#结论)给
$$
               a_s/g\lesssim d^2,\qquad B(s)/b\lesssim d,\qquad
               \xi^{-1}\lesssim(R/s)^{\rho'/2}.                    \tag{3}
$$
第一式在 $Q_r$ 内用 $O(r^3g)$，更远的壳用 $g_l\lesssim gr/l$。第二式对 $l\ge r$ 用 $b_l^2\lesssim b^2r/l$，其余用内端纪录。

以 $v$ 表一枚固定光滑非负体积窗，支在 $x_1>2s$ 的固定倍数 $s$ 盒，质量 $1/\sqrt{a_s}$，高度至多 $C/(s^3\sqrt{a_s})$。允许该窗的中心再平移 $j$，事先在支撑处留出余量。由普通二点一次差，$V(w,v)\asymp\xi$。先证对桥概率 $\mathbb P_{w,v}$，(1) 第一行同一事件的概率至多为
$$
                C_{\epsilon,K,\zeta}\big(\xi^{-1}(r/s)^K
                                               + d^{1-\zeta}\big)
                \qquad(K>0,\ 0<\zeta<1).                          \tag{4}
$$

核对[随机到达位置的证明](crossing.md)所需的各项。首先 $V(v,v)\lesssim1$，用[轴值和与盒内和](../../large-charge/tensorhardy.md#轴值和与盒内和)，盒放大固定倍数的代价有界。其余有
$$
 \begin{aligned}
     V(i,v)/\sqrt g+V(f,v)&\lesssim d,&
     V(i,w)/\sqrt g+V(f,w)&\lesssim\xi d,\\
     H_i(v,f)&\lesssim b d,&
     H_i(w,f)&\lesssim \xi b d,\\
     H_i(v,v)&\lesssim B(s),&
     H_i(w,v)&\lesssim \xi B(s).
 \end{aligned}                                                       \tag{5}
$$
含 $v$ 而无 $w$ 的两种二荷项分别用[远端在壳上平均 (1) 和整窗 (2)](../twoplane/average.md#结论)。在 $H_i(v,f)$ 中先对 $v$ 远端求和，得 $C\sqrt{a_s} B(1\vee|y-i|_\infty)$，再对 $f_y$ 求和。这里 $B(l)\lesssim b(r/l)^\rho$ 于 $1\le l\le r$，距 $i$ 至多固定倍 $r$ 时可把 $l$ 截短到 $r$。含 $w$ 的两项用[固定远端 (3)](../twoplane/regular.md#结论)及 $w$ 的质量。第一列也适用于 $v$ 的母窗导数的绝对值、近面反射窗，以及内点的反射像。特别给出了[近面反射范数所用 (4)](crossing.md#单轴末图的预测)中的全部上界。

在[单轴末图预测](crossing.md#单轴末图的预测)里用 $s$ 代替消矩间隙，$\ell=\lfloor\sqrt{rs}\rfloor$。传到旧桥左侧的距离仍至少 $L-2r-2$，故高阶余项满足所需界。旧桥前缀的反射范数由 $V(w,\theta w)\lesssim1$ 控制。终图非负尾项 $A$ 只依赖 $X$ 轴，此时 $w$ 可以是真点，故在 $x_1=-R$ 处再作一次反射，
$$
             |\langle z_w\bar z_v A\rangle|
                 \lesssim \langle |z_v A|^2\rangle^{1/2}
                 \lesssim \|A\|_4 .
$$
$A$ 只涉及平移过的内盒，均在此面的右侧。由[单轴稀疏高矩](axis.md#结论)，提高固定矩阶即可。除以 $V(w,v)$ 后，末图预测的代价为 $C_{\epsilon,K}\xi^{-1}(r/s)^K$。

回到当前图时，使用[未完端的 (8)–(11)](crossing.md#保留一枚未完端)的记号。由 (5)，
$$
 \begin{aligned}
       \mathbb E_{\mathbb P_{w,v}} B^p&\lesssim_p 1,\\
       \mathbb E_{\mathbb P_{w,v}}(A+Z_C+Z+E+F')&\lesssim d .
 \end{aligned}                                                       \tag{6}
$$
这里单独的 $B$ 是当前 $V_q(v,v)$，有别于 $B(s)$。第一项仍用[终窗的交错 (7)](../slow/return.md#当前图的结论)和 Jensen。原图 $\langle z_w\bar z_v X_v^{2p}\rangle$ 对整数 $p$ 由普通逐对界至多为 $C_p V(w,v)V(v,v)^p$，所以没有 $\xi^{-1}$ 损失。第二行每次接回前缀后，含 $w$ 的项由 (5) 支付分母里的 $\xi$。与原证明的区别是这里只用 $\mathbb E F'\lesssim d$。故 $A Z_C F'$ 和 $A^2 F'$ 的三分之一次矩仍至多 $C d$。取 $B\le d^{-\zeta/4}$ 再处理其余事件，(11) 的尾为 $O_{\epsilon,\zeta}(d^{1-\zeta})$。同样，[接回后有两处普通标记的 (13)](crossing.md#回到当前图)上界改为 $C\xi b d$，一次情形相应为 $C\xi\sqrt g\,d^2$。这就得到 (4)。

## 真点终端的有号插值

给任意固定正整数 $h$，取有限枚上述光滑概率窗 $\phi_a=\sqrt{a_s}v_a$ 和有界实权 $\lambda_a$，使
$$
       \sum_a\lambda_a\sum_y\phi_a(y)(y-j)^\alpha
                  =\mathbf1_{\{|\alpha|=0\}}\qquad(|\alpha|<h).
$$
例如在 $(3,4)\times(-1,1)^2$ 中取每轴 $h$ 个分离的点构成乘积网格，先以每点为心放很小的光滑概率母窗。所有分坐标次数小于 $h$ 的矩阵是可逆 Vandermonde 乘积的小扰动，按 $s$ 缩放并作格点归一后仍一致可逆。平移中心到 $j$ 即可。

取任一停止规则和已读权 $|J|\le1$。按[未闭合前缀公式](../driven/prefix.md#每个未闭合端留一枚磁腿)两边使用相同的停止规则。则
$$
 \begin{aligned}
 &\left| V(w,j)\mathbb E_j J
       -\sum_a\lambda_a V(w,\phi_a)\mathbb E_{w,v_a}J\right|\\
 &\qquad=\left|\left\langle
                U_J\left(\bar z_j-\sum_a\lambda_a\bar z_{\phi_a}\right)
                                                     \right\rangle\right|
       \lesssim_h (s/L)^h \sqrt{g_{\lfloor L/4\rfloor}} .
 \end{aligned}                                                       \tag{7}
$$
在真点一侧先取距 $j$ 约 $L/4$ 的近面，反射范数至多 $C\sqrt{g_{\lfloor L/4\rfloor}}$。由谱锥和 $y_1>j_1$，向远面传递时平移乘子沿线段展开，消矩后至多 $C_h(s/L)^h$，与[三向平移](front.md#三向平移与单块高矩)相同。左侧 $U_J$ 的反射范数仍有界。未停止时 $J=0$。虽可用 $j$ 这一固定参数来制订规则，替换终端时也要保持规则原样。

取当前读数首次超差为停止并以 $J$ 记录是否发生。由 (4)、(7)，概率至多
$$
           C_{\epsilon,K,h,\zeta}\left[
             (R/s)^{\rho'/2}(r/s)^K+
             (R/L)^{\rho'/2}(s/L)^h+
                                (r/s)^{(1-\zeta)/2}\right].
$$
取 $s=\lfloor L(r/L)^{\eta/2}\rfloor$，$\zeta=\eta/2$，再取 $h,K$ 足够大即得 (1)。这一段用的是实际前缀的总变差测试，未估计点终端处的末图。

## 八分体的一访

方盒窗 $f=\mathbf1_{Q_r}/(r^3\sqrt g)$ 在原图满足
$$
                   V(i,f)\asymp\sqrt g,\qquad
                   H_i(f,f)\asymp b\qquad (i\in Q_r).              \tag{8}
$$
上界由[磁窗三点界](../offdiagonal/window.md#把窗当作单腿)。为证下界，$Q_r-i$ 总包含 $[0,r]^3$ 的一个坐标变号像。普通项只需在八分体内一个轴点邻域求和。二荷项可在[普通增长中四盒差的证明](../twoplane/regular.md#只用带标签交换取得四盒差)里，把两普通端都限制到同一八分体。

具体地，取 $r'=r/2$，这仍是宽纪录。将四个中心沿第一轴按
$$
             x_0=0,\quad u_0=\alpha r'e_1,\quad
             v_0=(1-\alpha)r'e_1,\quad y_0=r'e_1
$$
安排。选小的固定 $\alpha$ 使 $G_{xu},G_{yv}\gtrsim g_{r'}/\alpha$ 而其余普通对至多 $C g_{r'}$，且 $G_{xy}\asymp g_{r'},\ K_{xy}\asymp b_{r'}^2$。这是同一轴向比较和轴点邻域反射差。再在第二、三坐标各给四个中心依次加 $0,\lambda r',2\lambda r',3\lambda r'$，取 $\lambda$ 及盒宽相对 $\alpha$ 充分小，盒宽还小于 $\lambda r'/4$。上述估计保持，且每个坐标均有 $x<u<v<y$。

于是原证明的 $F_{vu}-F_{uv}\gtrsim g_{r'}^2$ 不变。以
$$
                 I_+=
          \frac{\sum_{p,q\in[0,r]^3}H_0(p,q)}{r'^6 g_{r'}b_{r'}}
$$
代替该文的 $I$。在六腿误差中，$x$ 处的两普通端无论是 $y,v$ 还是 $y,u$，均落在相对正八分体，$y$ 处则同时落在负八分体。在[单桥上的两处标记](../twoplane/regular.md#在同一条普通桥上读两处)中，$x,y$ 上各自的一访也只用 $u,v$ 这两端。故所有所需三盒平均仍至多 $C I_+ g_{r'}b_{r'}$。分离上界和高矩分格只用各盒的固定比例间隙，仍然适用。两处估计合并仍给 $c\le C I_++C I_+^{(m-2)/(m-1)}$ 对该处固定奇数 $m\ge3$ 成立。因此 $I_+\gtrsim1$，得到 (8)。

## 按真实终点的条件概率求和

在 $\mathbb P_f$ 的任一前缀，设活动点为 $u$，记
$$
        \pi_i=\mathbb P_f\{\text{终点为 }i\mid\mathcal F_\tau\}
              =\frac{f_i V_q(u,i)}{V_q(u,f)}.
$$
把 $V_q(i,f)>C\sqrt g$ 或 $H_i^q(f,f)<c_0 b$ 的点列为坏点，$C$ 充分大、$c_0>0$ 充分小。由 (1) 取 $j=i$ 和 (8)，对任一停止规则，
$$
     \mathbb E_f\left[\mathbf1_\tau\sum_{i\ {\rm 坏}}\pi_i\right]
       \le\sum_i\frac{f_i V(w,i)}{V(w,f)}
                     \mathbb P_i\{i\text{ 曾经为坏点}\}
                                                \lesssim_{M,\eta}\Delta .
$$
取坏点质量首次超过一半为停止。除去该概率上界的例外，在每一前缀按[活动端的一访比较](front.md#对任一活动端的同一张余图)，
$$
    \mathbb E_f[T\mid\mathcal F_\tau]
       =\frac{\sum_i H_i^q(u,f)}{2V_q(u,f)}
       \gtrsim\frac b{\sqrt g}
                  \frac{\sum_{i\ {\rm 好}}V_q(u,i)}{V_q(u,f)}
       \gtrsim m_r .
$$
可以先在有限网格中检查再放开。用各前缀坏点的条件质量避免了对内点或活动点的联合求并。

最后在**原图**有 $\mathbb E_f T^2\lesssim m_r^2$。这只用[真实时间试验的确定图估计 (3)–(6)](trial.md#保留分母的六腿比较)，取 $p=w$。所需 (8) 已证，其余两条附加估计直接由[分离二荷与磁窗](../offdiagonal/window.md#结论)和 $2\rho<3$ 得出，见[原图附加读数的均值](trial.md#将附加读数留在一侧)。故这里不需要该页用于传到旧余图的幂次间隙和时间指数。对条件二阶矩使用非负鞅极大界，超过 $a^2 m_r^2/(4\delta)$ 的概率至多 $C\delta$。在其余事件上结合条件一阶矩下界及 Cauchy，得到 (2) 的第二式。
