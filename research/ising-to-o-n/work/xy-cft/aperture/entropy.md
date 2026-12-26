# 五个单点互信息读出球面预测的尺度漂移

**条件推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。对[全部磁聚点](../normalization.md)构造一个连续实数 $L$，它是球面两侧预测的 Cauchy 缺口加一个只由二点决定的尺度差。原格实现只读五个互信息。若在[整段平静场](../fixed/past.md#整段取等与纯不动场)的稠密子集上有一次平均上界，即得[选择定理 (1)](../fixed/order.md#选择定理)的连续严格单调量，不动场亦必共形。**未证明该平均上界。** 同场端点及局部访问仍按选择定理各自要求。

## 原格定义

令 $R$ 为大整数，$D_R$ 为半径 $R$ 的欧氏开球内格点，$E_R$ 为其补。固定 $e=e_1$，$[x]$ 为最近格点，$z_x=e^{\mathrm i\theta_x}$。对 $0<t\le1/2$ 写
$$
 \begin{aligned}
   U_R(t)&=I(z_{[Rt e]}:z_{E_R}),&
   V_R(t)&=I(z_{[R e/t]}:z_{D_R}),\\
   J_R(u)&=I(z_0:z_{[Ru e]}),\qquad u>0,\\
   L_R(t)&=\tfrac12\log
      \frac{U_R(t)V_R(t)J_R(1)}{J_R(1-t^2)J_R(1/t)} .
 \end{aligned}                                                     \tag{1}
$$
自然对数，信息也用自然对数。无限外部可按最近邻 Markov 性只读一层。沿任一趋于磁聚点 $P$ 的列，每个固定 $t$ 有
$$
 \boxed{\quad
 L_R(t)\longrightarrow L(P,t)=
    \log\frac{\|X_1(t)\|_2\,\|Y_1(t)\|_2}{G_P(1-t^2)G_P(1/t)} .
 \quad}                                                            \tag{2}
$$
依[球面检验](sphere.md)的单位，$G_P$ 是第一实分量 $\phi$ 的两点核，$G_P(1)=1$。$X_1(t)$ 由球外预测 $\phi(t e)$，$Y_1(t)$ 由球内预测 $\phi(e/t)$。两份都是界面上的二阶向量。

证明 (2)。按[两阶单位](kernel.md)写 $g_R=a_R^2=G_\infty(0,Re)$，原格 $G_\infty$ 为复二点。若 $\mathcal A$ 在距 $x$ 至少 $cR$ 的区域中，给定该区域的任意自旋表，单点第 $j\ge1$ 阶条件谐波的模至多 $(C_c a_R)^j$。先给 $x$ 附近完整小盒的边界，用[全对齐比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)、[同号次乘](../../large-charge/harmonic.md)及[全正一腿](kernel.md)，再向 $\mathcal A$ 投影。故相对公平角的条件密度为 $1+p$，$\|p\|_\infty\le C_c a_R$。积分 $(1+p)\log(1+p)$，一次项为零，平方项按 Fourier 正交，得到
$$
              I(z_x:\mathcal A)
                 =E|E[z_x\mid\mathcal A]|^2+O_c(a_R^3) .
$$
若 $\mathcal A$ 只读 $z_y$，对应的第 $j$ 阶模至多 $G_\infty(x,y)^j$，因为整体旋转不变且可把 $y$ 钉到正向。于是
$$
                  J_R(u)=G_\infty(0,[Ru e])^2+O_u(g_R^3).
$$
[球内外强投影](germ.md)与[点预测的逼近](sphere.md#点预测与球面窗)给
$$
        U_R(t)/g_R\to\|X_1(t)\|_2^2,\qquad
        V_R(t)/g_R\to\|Y_1(t)\|_2^2 .
$$
这里原格实分量取 $\sqrt2\Re z/a_R$，两个分量的预测二阶矩相同。$J_R(u)/g_R^2\to G_P(u)^2$ 用分离二点收敛。所有极限均严格正，由 (3) 的配对亦知。取比即证。

## 一个精确分解

令 $S_v$ 是物理坐标放大 $e^v$ 后再定标的[尺度作用](../fixed/past.md#整段取等与纯不动场)。于是 $G_{S_vP}(s)=G_P(e^vs)/G_P(e^v)$。置 $\lambda_t=\log(1/t)$，
$$
 \begin{aligned}
   W(P,t)&=\log G_P(1-t^2),\\
   H(P,t)&=\log\frac{\|X_1(t)\|_2\,\|Y_1(t)\|_2}
                            {G_P(t^{-1}-t)}\ \ge0 .
 \end{aligned}
$$
正号由[共同记录上的配对 (1)](sphere.md#球心与偏心)及 Cauchy。于是
$$
 \boxed{\quad
      L(P,t)=H(P,t)+W(S_{\lambda_t}P,t)-W(P,t).
 \quad}                                                            \tag{3}
$$
特别 $H$ 也可取 (1) 中 $\frac12\log(U_R(t)V_R(t)/J_R(t^{-1}-t))$ 的极限。

上述量在每个固定 $t$ 上连续。由 (2) 的逐列结论，对一列聚点各取一份误差趋零的原格逼近即得，二点同理。还有一致估计
$$
            0\le W(P,t)\le Ct^2,\qquad 0\le H(P,t)\le C .
$$
首项由轴正谱与固定倍率比较给出的对数导数上界。次项中 $\|X_1(t)\|_2\le C$ 用全正一腿。$\|Y_1(t)\|_2\le C G_P(1/t)$ 由[远腿界 (1)](principal.md#两种真实预测)先在包住球的立方体上用，再向内投影。对 $1/t$ 有界且至少二的情形，直接在远点的小盒给全正一腿。$\|X_1(t)\|_2\|Y_1(t)\|_2\ge G_P(t^{-1}-t)\ge G_P(1/t)$ 亦给两项各自的反向常数比较。

选任意 $0<t_n\downarrow0$，$3t_n\le1/2$。在所有 $t_n,2t_n,3t_n$ 上用固定正概率权 $p_t$。令
$$
 \begin{aligned}
    L(P)&=\sum_t p_t L(P,t),&
    H(P)&=\sum_t p_t H(P,t),\\
    D(P)&=-\sum_t p_t\int_0^{\lambda_t}W(S_uP,t)\,du .
 \end{aligned}
$$
均一致收敛为连续函数，包括任意快速稀疏的 $t_n$，因为 $t^2\log(1/t)$ 有界。原格检验可先固定有限表取聚点，再放开有限表。由 (3) 和变上、下限积分，
$$
                 \frac{d}{dv}D(S_vP)=H(S_vP)-L(S_vP).                \tag{4}
$$
逐项导数一致可和。

## 两种平均条件

对任意处处正的概率密度 $\zeta$ 写
$\overline f(P)=\int_{\mathbb R}\zeta(v)f(S_vP)\,dv$。

* 若 $\overline L\le0$ 在整段平静集 $E_\infty$ 的一个稠密子集上成立，则 $\overline D$ 在该集上给出[严格单调量](../fixed/order.md#选择定理)。确实，连续性给全体 $E_\infty$ 上的上界，由 (4)
  $$
          \frac{d}{dv}\overline D(S_vP)\ge\overline H(S_vP)\ge0 .
  $$
  若在任意一个 $v$ 处导数为零，则由权严格正及连续性，$H(S_uP,t)=0$ 对每个 $u$、每个所选 $t$ 成立。这正好覆盖[三列取等 (3)](sphere.md#三列位置)的所有半径，故 $P$ 全阶共形，特别伸缩不动。积分至一步即得所需单调性和取等识别。反向，在共形场上 $L(P,t)=0$。
* 若 $\rho$ 是任一伸缩平稳概率，只需 $\int L\,d\rho\le0$，便有 $\rho$ 支集上每份场全阶共形。事实上 (3) 给 $\int H\,d\rho=\int L\,d\rho$，所以 $H$ 在支集恒为零，支集又对伸缩不变。再用同一检验。此处没有推出支集以外的过渡轨道满足第一项。

两种条件各只涉及一个有符号标量。若改成只在 $t\to0$ 的极限取上界，则 (3) 中的尺度差一致消失，只会要求[球心的取等 (2)](sphere.md#球心与偏心)。尚未由该取等推出这里的有符号上界。
