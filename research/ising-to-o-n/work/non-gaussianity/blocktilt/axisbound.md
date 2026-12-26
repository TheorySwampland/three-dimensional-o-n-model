# 横向二荷的全实轴多项式上界

**研究推导，待复核。** 采用[极点以前的横向二荷](medium.md)的三维最近邻单位球面、固定有限 $N\ge4$、偶周期磁化率端点，先取该温度偶周期热力学极限，再沿 W 及可积二荷纪录，取主窗 $f=U$。沿一根轴取实场 $t M$，其中 $M=\sqrt2 s^1_f$，$\mathbb E_0 M^2=1$，
$$
        \tau^2=1-\mathbb E_0 M^4/3,\qquad L=1+t^2\tau .
$$
在垂直平面取 $z_i=s_i^2+\mathrm i s_i^3$，$K_{ij}(t)=\mathbb E_t z_i^2\bar z_j^2$，$V_{ij}(t)=\mathbb E_t z_i\bar z_j$。沿用 $g=g_R,\ b=b_R,\ \omega_i=R^{-3}$。有固定常数 $C,A$，对任意实 $t$，
$$
  \boxed{\quad
      0\le\sum_{i,j\in RD}\omega_i\omega_j K_{ij}(t)/b^2
                    \le C (1+t^2\tau)^A .
       \quad}                                                       \tag{1}
$$
$D$ 为主窗立方体。这里不要求 $L$ 有固定上界。以下把热力学极限以前的估计都放在充分大的有限偶周期上，对每个 $R,t$ 可选足够准确的近似。零场输入先过热力学极限，沿纪录只取充分大的 $R$。

证明保留[单桥局部能量](../harmonic/energy.md)中各常数的场强依赖。关键在于横向二点的比较可以只有多项式损失。以下可设 $t>0$，$L\le2$ 时用该页已有结论即可。

## 横向磁核

在任意有限图，沿用[横纵协方差的微分式](../harmonic/strong.md#一张有限图上的比较)，$C_t$ 为纵轴的连通协方差，$R_t=V(t)-C_t$，$B$ 是 $R_t/t^2$ 在零场的极限。对任意非负窗 $u$，写
$V=V(t)(u,u),\ V_0=V(0)(u,u),\ B_u=B(u,u)$。则
$$
            \boxed{\quad V\le C L^2 V_0 .\quad}                   \tag{2}
$$
确实所引证明中在使用横向二点粗界以前已有
$$
 \begin{gathered}
  B_u\lesssim \tau V_0,\qquad
  0\le R_t(u,u)\le t^2 B_u,\quad
  0\le R_t(f,u)\le t^2\tau\sqrt{B_u},\quad
  |\partial_tR_t(u,u)|\le 2R_t(u,u)/t,\\
  \partial_t C_t(u,u)=-R_t(u,u)/t-D_u R_t(f,u),\\
  |D_u R_t(f,u)|\le 2\sqrt{R_t(f,u)/t}\sqrt{-\kappa_t(X_u,Y_u,Y_u)},
     \qquad -\kappa_t(X_u,Y_u,Y_u)\lesssim V\sqrt{R_t(u,u)} .
 \end{gathered}
$$
$D_u$ 指沿纵轴加窗的导数，$X,Y$ 分别是含 $\sqrt2$ 的纵轴、横轴。各不等式只用有限图符号和初图亏损，任意 $t>0$ 均成立。相加有
$$
      \partial_t V\lesssim t B_u+t\sqrt{\tau B_u V}
                          \lesssim t\tau\sqrt{V_0(V_0+V)} .
$$
积分 $\sqrt{V_0+V}$ 的导数即得 (2)。零方差时取连续极限。

## 一条桥的时间

用[局部尺度](../harmonic/local.md#大窗和局部尺度) $1\le r\le R$ 及
$$
 B(r)=b(R/r)^\rho,\qquad
 m=m_r=g^{-1}\max_{l\le r}(l/r)^{2\rho} g_l,\qquad
                 1\le m\lesssim (R/r)^\rho .
$$
这里 $1<\rho<3/2$。在边长至多固定倍 $r$ 的格盒 $I$ 取 $v_i=\mathbf1_I(i)/(r^3 B(r))$。沿未归一的带场 $f\to f$ 普通桥 $\mu^t$，$T_i$ 是实际时间，$S=\sum v_iT_i$。在 $t^2>m$ 时，对任意固定 $\epsilon>0$ 有
$$
        \int S^2\,d\mu^t\le C_\epsilon L^{A_\epsilon}m^{-1+\epsilon}.
                                                                    \tag{3}
$$
以下说明如何从[局部能量的实剂量证明](../harmonic/energy.md#大于局部场强时的二次势)取得这个依赖。令
$$
   Q=\sum_i v_i(s_i^1+\mathrm i s_i^2)^2,\qquad
   Q_\theta=\Re(e^{-2\mathrm i\theta}Q),\quad
   V_\theta(h)=\mathbb E_{h,\theta}M^2,\qquad
   A_\theta=\mathbb E_0 M^2 Q_\theta ,
$$
下标 $h,\theta$ 表只按 $e^{h Q_\theta}$ 倾斜。固定 $|\theta|\le\theta_0<\pi/8$。由[零场局部导数 (10)](../harmonic/local.md#小盒方差的全部固定阶导数)和零场二次时间矩，在固定小复盘有
$$
 \begin{aligned}
    |V_\theta(h)-1-h A_\theta|
                   &\le C_n(L |h|^2/m+|h|^{n+1}),\\
    |\mathbb E_t Q_\theta-t^2 A_\theta/2|
                   &\le C t L m^{-1/2}.
 \end{aligned}                                                       \tag{4}
$$
前式取任意固定 $n\ge2$，用 $\tau+1/m\le L/m$。后式是[一访亲和度](../harmonic/energy.md#大于局部场强时的二次势)的 $C t^3\tau m^{-1/2}$ 界。由[扇区乘积](pole.md#小势和根的扇区)的磁次高斯上界及未加势磁配分的下界 $e^{t^2/2-t^4\tau^2/8}$，对小实 $h\ge0$，
$$
   \log\mathbb E_t e^{h(Q_\theta-\mathbb E_tQ_\theta)}
      \le C_n(L^2+h tL m^{-1/2}+t^2(L h^2/m+h^{n+1})) .
$$
取 $h=c m^{(1-\delta)/2}/t$，$\delta\in(0,1)$ 固定，$\delta(n+1)\ge2$，得右侧至多 $C_\delta L^2$。中心量正负部有相同均值，正部用 Jensen 及 $e^{x_+}\le1+e^x$。在两个相反且非零的角度相减，得
$$
                  \|\Im Q\|_{1,t}\lesssim_\delta
                           L^2 t\,m^{-(1-\delta)/2}.                \tag{5}
$$

对固定 $p<\infty$ 还有
$$
                       \|\Im Q\|_{p,t}\lesssim_p L^2t.              \tag{6}
$$
只需考虑 $t$ 大于一个固定常数。仿照[较小实剂量](../harmonic/energy.md#用较小的实剂量补高矩)取
$$
  F(z,u)=\mathbb E_{u/t,\theta} e^{\sqrt{2z}\,tM}
                                 e^{-z t^2 V_\theta(u/t)} .
$$
在 $0\le u\le1$ 上，(4) 与 Jensen 及零场局部小指数矩给 $\log F(1/2,u)\ge-C L^2$。关于 $z$ 写成 $\prod_j (1+c_jz)e^{-c_jz}$，由[根的扇区 (4)](pole.md#控制缩放后的根)，
$\sum_j\min(|c_j|^2,|c_j|)\lesssim L^2$。因此对 $|z|\le H,\ H\ge1$，
$$
                         |F(z,u)|\le \exp(C L^2 H^2).
$$
模小于一的 $c_j$ 用二次上界，其余直接用一次上界。取 $H=\max(1,\sqrt k/L)$，得到
$$
                 |[z^k]F(z,u)|\le e^{C L^2}(C L/\sqrt k)^k,
                                   \qquad k\ge1 .
$$
另一方面 $|u|\le c t$ 时，零场小指数矩与磁次高斯界给 $|F(z,u)|\le C e^{C |z|t^2}$，故系数模至多 $(Ct^2/k)^k$。在 $u$ 按 Taylor 截至 $2k$ 次，在单位圆盘误差至多 $(C'/k)^k$。由 $[0,1]$ 上 $2k+1$ 个等距点插值到单位圆盘只放大 $C^{2k}$ 倍。因此前一系数界在此圆盘仍成立，只须放大常数。取 $z=1/2$ 求和得 $|F(1/2,\pm1)|\le e^{C' L^2}$。用 (4) 换回真实均值，
$$
           \mathbb E_t e^{\pm(Q_\theta-\mathbb E_tQ_\theta)/t}
                                      \le e^{C''L^2}.
$$
从 $C''L^2$ 以外开始积分指数尾，再用两个角度相减，即证 (6)。在 (5)、(6) 之间插值，取 $\delta$ 充分小，$p$ 充分大。由[两次标记恒等式](../larger/pair.md#有限图上按磁端接法分开) $t^2\int S^2d\mu^t\le 2\mathbb E_t(\Im Q)^2$，得到 (3)。

## 距离分档

以 $r$ 表点对距离的二进档，零距离并入一，超过 $R$ 的部分并入末档。先把两处二荷都放在含场轴的平面，记
$$
     m_{22}(t)=\mathbb E_t
        (s_i^1+\mathrm i s_i^2)^2(s_j^1-\mathrm i s_j^2)^2,\qquad
             t_0=\tau^{-1/2}.
$$
在所剩 $t\ge t_0$ 区间，逐对有
$$
            0\le K_{ij}(t)\le m_{22}(t)\le L^2 m_{22}(t_0).        \tag{7}
$$
首个上界由接法非负。末项用[交错分解 (5)](../duplicate/shift.md#用少两根腿的读数限制虚轴上的第一个根)，提出至多两个因子后的根比在正轴不增，所提的非负系数二次式放大至多 $(t/t_0)^4$。

若 $m_r\ge t^2$，则 $t_0^2\le m_r$，故[局部二荷 (4)](../harmonic/local.md#大窗和局部尺度)给 $m_{22}(t_0)\lesssim B(r)^2$。按 $b^2$ 归一，整档积分至多 $C L^2(r/R)^{3-2\rho}$，可求和。

令 $a_i=V(0)(i,f)\asymp\sqrt g,\ \pi_i=f_i a_i\asymp\omega_i$ 于主窗内，
$$
        D_{ij}(t)=\tfrac12\mathbb E_t z_i z_j\bar z_f^2,\qquad
        \mathcal B=\{D_{ij}(0)< a_i a_j/2\}.
$$
所有异常点对合计也可由 (7) 控制。确实[异常行求和](../onset/exception.md#异常行的体积)实际给
$$
          \sum_{(i,j)\in\mathcal B}\pi_i\pi_j m_{22}(t_0)/b^2=o(1).
$$
该页 (2) 第一行的上界对 $m_{22}(t_0)$ 本身成立，由[两个分子因子 (5)、(7)](../duplicate/shift.md#余下的二次系数)及 $q=P_{ij}+O(\tau K_{ij}(0))$ 得到。求和步骤只使用该上界、零场初值与集合定义。

还要用
$$
       l_{ij}(t)=\int T_iT_j\,d\mu^t
                 \lesssim L^{C_1} B(r)^2/m_r
                                   \qquad(m_r\ge t^2).              \tag{8}
$$
这是[局部双访 (6)](../harmonic/local.md#大窗和局部尺度)的多项式常数版。说明其证明在此处用到的依赖。所需的表只有两个双荷中心和两根辅助零方向，取该页局部尺度为 $r$，共用 $D_*=\sqrt{g m_r}$。距离截到 $r$ 后与 $r$ 可比。以下的辅助偶极比例取 $\kappa=c L^{-8}$，$c$ 固定且足够小。

* 辅助偶极零场二点 $A_i$ 满足 $A_i\gtrsim\kappa^{-1}D_*^2$，且该处 $B_iD_*/\sqrt{A_i}\lesssim\kappa^{-\rho} B(r)$，见[辅助偶极 (6)](../radiallaw/charge.md#辅助偶极的选择)。若 $r\lesssim1/\kappa$ 则可直接把两个中心拆成普通标签付一，因为 $B(r)\gtrsim r^{-\rho}$。此时两根辅助零方向互不配，只能各付 $O(\sqrt g)\lesssim m_r^{-1/2}$ 乘在短中心的普通权上。
* 不同中心的普通二点至多 $C L D_*^2$，用[偶背景 (1)](../harmonic/local.md#在一个偶背景上多添两枚标号)取空背景，及 $t^2 g\le D_*^2$。横向的普通二点也由此控制。各自完整偶极的带场二点在纵向图至少 $c' L^{-2}A_i$，横向图需扣去的量至多 $C D_*^2$，仍有同阶下界。两对完整偶极合用的分母至少为 $c'' L^{-4} A_i A_j$。确实在[交换求分母 (7)](../radiallaw/charge.md#辅助偶极的选择)的平方根比较中，拆对项至多 $C L D_*^2\lesssim L\kappa \sqrt{A_i A_j}$，可吸收。
* [加一两根腿的初值](../harmonic/local.md#一或两组带辅助腿的双荷)中，背景最近根仍有 $\lambda(E)\lesssim\tau+1/m_r$，这里用的是零场初值。背景比的上界只用普通二点，故至多多付 $C L^2$。该页 (8)、(9) 中的零点一阶系数估计不需要固定下界的 $\kappa$，远壳从所选辅助距离起按原式几何求和，跨组距离仍至少是 $r$ 的固定倍。再用该页 (1) 时 $1+2t^2\lambda(E)\lesssim L$，其它的 $t$ 用 $t\sqrt g\le D_*$。因此带辅助腿的双荷和一根普通腿、或两枚各带辅助腿的双荷，常数均为至多 $L$ 的固定次幂。横向辅助腿仍由纵向上界除以 $t$，由该页 (1) 首行消掉 $t$。
* [去掉双荷的交换](../harmonic/local.md#去掉所有双荷)只做固定次加、乘和除以上述分母。单个裸双荷为零，故不用其额外上界。由此仍付 $L$ 的固定次幂乘 $B(r)^2 m_r^{-1}$，得到 (8)。

对 $m_r<t^2$ 的档，以边长 $O(r)$ 的 $O((R/r)^3)$ 个盒覆盖点对，(3) 及该档 $V_{ij}(0)\lesssim g m_r$ 给
$$
     \sum_{\text{档 }r}\omega_i\omega_j
                \frac{l_{ij}(t) V_{ij}(0)}{g b^2}
         \lesssim_\epsilon L^{A_\epsilon}(r/R)^{3-2\rho}m_r^\epsilon .
$$
取 $0<\rho\epsilon<3-2\rho$ 后可求和。$m_r\ge t^2$ 的档由 (8) 也可求和。在整个主窗上对非负向量 $\omega_i T_i$ 用 (2)，再对桥积分。因此把上式左边的 $V(0)$ 换成 $V(t)$ 后**全部点对的总和**也至多为 $L$ 的固定次幂乘常数。

## 其余点对

按[同号交错 (2)](../duplicate/shift.md#用原场的磁根控制系数)，在 $\mathcal B$ 外有 $D_{ij}(t)\gtrsim L^{-2} g$。用[平移判别式 (1)](../duplicate/trace.md#平移量可随点对选取)得
$$
        g K_{ij}(t)\lesssim L^2
               [l_{ij}(t) V_{ij}(t)+B_{i|j}(t)B_{j|i}(t)] .
$$
$B_{i|j}(t)=\mathbb E_t z_i z_f\bar z_j^2/2$。其中[三腿转置 (7)](../duplicate/trace.md#主窗上的应用)右边的常数至多是 $L$ 的固定次幂。具体在该文 (3) 的异组导数中，用该文 (4) 下方的 $\gamma_j$ 上下界，每列只损失 $C L^2$。于是 (6) 的旧项系数及新向量范数都至多为 $C L^2$，代入迹估计再用 $t^2\tau\le L$，该文 (7) 的常数至多为 $C L^6$。结合上一节的总和与异常集估计即证 (1)。本页的全轴上界只关乎增长阶，不给出固定 $L$ 时的正确二荷常数。
