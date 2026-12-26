# 至少五个分量时二荷上界不能整核饱和

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限 $N\ge5$，先在[偶周期磁化率端点](../../continuity/endpoint.md)取该温度的周期热力学极限，假设 W，取[可积二荷纪录](../polar/moment.md#从带真空因子的乘积公式恢复实际时间的经验矩)及磁链共同子列。磁核 $G$ 允许任意正 Yukawa 混合。则
$$
          \boxed{\qquad K\not\equiv4\alpha^2 G^2 .\qquad}             \tag{1}
$$
这里是正距离分离核。没有假定 $b_R/g_R$ 有正下界，也不限制磁核的短距幂小于某个预先指定的 $\rho<3/2$。仍未由此证明 $K=2\alpha^2G^2$，也没有无条件给出可积二荷纪录。

反设整核饱和。使用[重根导数](saturate.md)、[二、三标删圈](campbell.md)和[一次迹的恢复](trace.md)。固定第一坐标分面，$x$ 为严格正侧点。用[保留触面的单侧预测 (1)](hit.md#结论)中的 $h,g,J_w,T_w,h_*$。以下先在每个固定 $x$ 证明
$$
                           h\ge(\mathrm e-1)h_* ,                  \tag{2}
$$
再用反演和尺度平均得出矛盾。

## 一枚圈改到指定颜色

选互相正交的五根实轴 $a,b,n,c,d$。取正侧非负光滑概率窗 $u$，负侧非负非零光滑紧支窗 $v$。记
$$
     J=\int u(x)J_v(x)\,dx,\qquad T=\int u(x)T_v(x)\,dx ,
     \qquad B=\sqrt vG\sqrt v .
$$
设 $0<t<1/(\alpha\|B\|)$。按 $\exp(t A_a(v))$ 换权，记新期望为 $\mathbb E_t$。配分有限，因为
$$
         A_a=Q_a+H_a,\qquad Q_a=\tfrac\alpha2{:X_a^2:},
$$
两项独立，$H_a$ 有所有实指数矩，磁平方用[实轴行列式](zero.md#行列式外的因子)的同一高斯计算。

在[无色表](../coloring/limit.md#无色表与独立染色)中写 $\ell_\gamma=L_\gamma(v)$，$l_\gamma=L_\gamma(u)$。给定无色资料和其它颜色，将 $\xi_\gamma$ 指定为 $n$ 时，$A_a(v)$ 记为 $Y_\gamma$。若改成 $a$，则
$$
                      A_a(v)=Y_\gamma+\ell_\gamma.                  \tag{3}
$$
确实在[等距中心和 (3)](trace.md#无色表的二次函数)中先用 $b_j^v$ 实现 $A_a(v)$，此时改变恰为 $b_j^v(L_\gamma)$。对每枚固定编号，$L^2(\Lambda)$ 收敛使它趋于 $\ell_\gamma$，两种指定颜色的测度均由原律乘有界密度得到。可对可数编号同时取版本。另一方面，[局部平方 (5)](trace.md#只用一份差的局部平方)使 $Y_\gamma$ 等于对删去该圈后的 $D_{aa^\top-bb^\top}$ 使用同一个局部函数，**中心项仍取原律的确定常数**。因为指定为 $n$ 时这份差中没有该圈。可将适当子列上的几乎处处极限取为这个可测函数，例外处任定。

用 $D_{aa^\top-nn^\top}=A_a-A_n$。先将 $D_{aa^\top-nn^\top}(u)$ 的染色和截到有限编号，对每一项平均该圈颜色。由 (3)，
$$
 \mathbb E[(A_a-A_n)(u)e^{tA_a(v)}]
             =\frac1N\mathbb E\sum_\gamma
                       l_\gamma(e^{t\ell_\gamma}-1)e^{tY_\gamma}.
                                                                    \tag{4}
$$
先对有界递增截断 $\min(C,e^{tA_a(v)})$ 作此计算。左侧用颜色和的二阶收敛，右侧逐项非负。取 $C\to\infty$ 时，每一项的截断差单调增大，左侧用稍大剂量的指数矩及 $A$ 的各阶矩即可。

在[删一圈公式 (1)](campbell.md#删一圈的公式)里用三根主动轴 $n,c,d$，被动读数取刚才的局部函数再取指数。得
$$
 \begin{aligned}
      \mathbb E\sum_\gamma l_\gamma\ell_\gamma e^{tY_\gamma}
                &=N\alpha^2 J\,\mathbb E e^{t A_a(v)},\\
      \mathbb E\sum_\gamma l_\gamma\ell_\gamma^2 e^{tY_\gamma}
                &=2N\alpha^3 T\,\mathbb E e^{t A_a(v)} .
 \end{aligned}
$$
按第一行的权归一，$\ell_\gamma$ 的均值为 $2\alpha T/J$。对凸函数 $(e^{tl}-1)/l=\int_0^t e^{sl}\,ds$ 用 Jensen，(4) 给出
$$
           \mathbb E_t (A_a-A_n)(u)
              \ge \frac\alpha2\,\frac{J^2}{T}
                            (e^{2\alpha t T/J}-1) .                \tag{5}
$$

## 扣去一份磁压强

由[另色条件中心 (8)](trace.md#条件矩和指数)，$\mathbb E_t A_n(u)=0$。按磁部分和余项的独立性，$\mathbb E_t H_a$ 只须按 $e^{tH_a(v)}$ 倾斜。用[触面后的单侧界 (2)](hit.md#结论)及高斯二次型公式，在点 $x$ 有
$$
  \begin{aligned}
        \mathbb E_t H_a(x)&\le \frac\alpha2(h-h_*),\\
        \mathbb E_t Q_a(x)&= \frac\alpha2\,\alpha t
             \langle\sqrt v g,(I-\alpha t B)^{-1}\sqrt v g\rangle
                  \le\frac\alpha2\frac{\alpha t J_v}{1-\alpha t\|B\|}.
  \end{aligned}                                                       \tag{6}
$$
点值仍指分离配对的极限。第二行在有限秩上由完成平方得到，有限秩逼近后用 $B$ 的 Hilbert–Schmidt 收敛及 $x$ 离支撑正距即可。第一行也可在点窗中先固定 (1) 的商所用的 $w$，最后取上确界。令 $u$ 收缩到 $x$，(5) 与 (6) 合并为
$$
       \frac{J_v^2}{T_v}(e^{2\alpha t T_v/J_v}-1)
                   \le h-h_*+\frac{\alpha t J_v}{1-\alpha t\|B\|}.
                                                                    \tag{7}
$$

## 选取势

可取一列负侧非负光滑紧支势 $v$，使
$$
              J_v,T_v\longrightarrow h_*,
                    \qquad \limsup\|\sqrt v G\sqrt v\|\le1 .
                                                                    \tag{8}
$$
由[单侧界](hit.md#结论)取 $\Psi=1$ 已知 $0<h_*\le h$。固定负侧紧盒 $K$。对支在 $K$ 的 $L^2$ 非负函数 $\mu$ 优化
$$
          \sup_{\mu\ge0}
               \left(2\int g\mu-(\mu,\mu)_G-\epsilon\|\mu\|_2^2\right).
$$
$\epsilon>0$ 时由强制性及弱上半连续性有唯一极大点 $\mu_\epsilon$，满足
$$
       G\mu_\epsilon+\epsilon\mu_\epsilon\ge g\ \text{于 }K,
        \qquad
       G\mu_\epsilon+\epsilon\mu_\epsilon=g\ \text{于 }\{\mu_\epsilon>0\}.
$$
这是向非负方向及在正值集合上的变分。因 $G\ge0$，有 $0\le\mu_\epsilon\le g/\epsilon$。置 $v=\mu_\epsilon/g$。则 $J_v$ 恰为极大值，$T_v=J_v-\epsilon\|\mu_\epsilon\|_2^2$。用 $\sqrt v g$ 在 $\{v>0\}$ 上作 Schur 权，$G\mu_\epsilon\le g$ 于此集，故 $\|B\|\le1$。

固定盒时，$\epsilon\downarrow0$ 的极大值趋于该盒内全体非负测试的平方商上确界 $h_K$，直接沿每条射线优化即可。比较 $\epsilon/2$ 与 $\epsilon$ 时的极大值，前者至少多 $\epsilon\|\mu_\epsilon\|_2^2/2$，故 $T_v$ 也趋于 $h_K$。对每份有界 $v$ 可在略放大的负侧盒中用一致有界的非负光滑窗几乎处处逼近，$G^2$ 局部可积保证 $B$ 在 Hilbert–Schmidt 范数中收敛，两个积分亦收敛。由同一逼近和截断，$h_K\le h_*$；让盒耗尽负侧得 (8)。

在 (7) 中取 $t=1/(2\alpha)$，按 (8) 取限，左端趋于 $h_*(\mathrm e-1)$，右端上极限至多为 $h$，得 (2)。

## 尺度平均排除 (2)

取[矩阵检验的反演](matrix.md#反演后的三点项)所用的 $j(r)=rG(re_1)$，
$$
          a=\limsup_{r\downarrow0}\log j(r)/\log(1/r)
                              \in[0,1/2).
$$
给定开单位球内光滑紧支概率 $\mu$，取独立同律 $A,B$，置
$$
       r=|e_1+A|,\qquad s=|e_1+B|,\qquad D=|A-B|.
$$
这次用 $l$ 作反演尺度，$x=le_1/2$，$w(y)dy$ 为 $(l/r)^2 r^{-2a}\,d\mu(A)$ 在 $y=x-l(e_1+A)/r^2$ 下的推前。按 (2) 必有
$$
    (\mathrm e-1)J_w^2\le h T_w,\qquad
    J_w=\mathbb E_\mu[r^{-2a}j(l/r)^2],\qquad
    h T_w=\mathbb E_\mu
          \frac{j(l)j(l/r)j(l/s)j(lD/(rs))}{(rs)^{2a}D}.
$$
取[尺度平均 (4)–(5)](../duplicate/energy.md#按尺度平均)的 $d\sigma_k(l)$。其构造只用 $a<1/2$ 和 $j$ 为正 Laplace 变换，给 $\int j(cl)^4d\sigma_k(l)\to c^{-4a}$ 于每个 $c>0$。对数凸下界给
$$
     \liminf_k\int J_w^2\,d\sigma_k
                          \ge 1-a\operatorname{Var}(\log r).
$$
现在对三点项用**上界**。对四份 $j$ 用 Hölder，缩放因子给出 $(rs)^{2a}/D^a$，故
$$
      \limsup_k\int h T_w\,d\sigma_k\le\mathbb E_\mu D^{-1-a}.
$$
这里 $r,s$ 远离零，$D$ 靠零时按所引构造的 $a+k^{-3}$ 稍微放大指数仍局部可积。

用一致有界的光滑内截断逼近单位球均匀概率，得
$$
           (\mathrm e-1)(1-25a/144)
                 \le \frac{72\cdot2^{-1-a}}{(2-a)(3-a)(5-a)} .
$$
方差和两球距离积分均由[两球体积公式](../duplicate/energy.md#有正距离的缺口)给出。左边至少为 $(\mathrm e-1)263/288>1.56$，右边按单调性至多为 $72\cdot2^{-3/2}/((3/2)(5/2)(9/2))<1.51$，矛盾。这证明 (1)。

证明只需五根轴。保留触面时三根主动轴支付两次、三次标记，另外两轴同时用于读取单色余项和抬高磁预测。若只有四根轴，可改用[压低磁预测](four.md#压低被动轴的磁预测)。
