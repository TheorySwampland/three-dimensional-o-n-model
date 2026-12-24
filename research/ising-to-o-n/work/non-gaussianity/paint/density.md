# 同图接触对布朗交点局部时间的密度

**研究推导，待复核。** 在[真实路径的牛顿平台](../saturation/zero.md#牛顿平台)下，固定有限 $N\ge3$，$\beta_*$ 的偶周期选态，假设 W。取 $1<\rho<3/2$ 的二荷纪录，$g=g_R,b=b_R$，$Y_R=R^3 b^2$，$\zeta_R=b/g\to\zeta$，普通核极限为 $G(x)=1/|x|$。沿[一点同号荷](../symmetric/root.md#结论)及真实轨迹的共同子列。固定非零非负光滑紧支端窗 $f$，两条同图桥均以其采样在单实色方差下归一化，取指定配对。图的质量趋于一。定义
$$
      M_R=\frac1{Y_R}\sum_i T_i^1 T_i^2\,\delta_{i/R},\qquad
      C_R=\frac1{Y_R}\sum_i I_i^1 I_i^2\,\delta_{i/R}.
$$
在 $\mathbb R^3$ 上局部读测度。两条轨迹的极限是两条独立布朗桥。$J$ 是[由这两条极限轨迹构成的交点局部时间](measure.md#交点局部时间)，$A$ 是两条桥的四个实际端点。

## 结论

两条轨迹、时长及 $M_R,C_R$ 紧。任一联合聚点满足
$$
 \boxed{\quad
       M=H J,\qquad C=(\kappa+2)(\kappa+3)\,H J,\qquad \kappa=N/2 ,
       \quad\mathbb E\int_K H^p dJ<\infty\quad(1\le p<\infty)
          \quad}                                                     \tag{1}
$$
对每个紧集 $K$ 成立。$H$ 非负，允许另有随机性。在局部有限测度 $\mathbb P(d\omega)J_\omega(dx)$ 下，
$$
 \boxed{\qquad
            \mathbb E[H\mid x,A]=\vartheta,\qquad
          \vartheta=
          \begin{cases}
              c_4/(6c_2^2),&\zeta>0,\\
              0,&\zeta=0 .
          \end{cases}
        \qquad}                                                      \tag{2}
$$
这里 $c_k$ 是同号荷系数。$\vartheta=0$ 时两种接触测度都为零，实际格点相遇在此单位下消失。$\vartheta>0$ 时 $M$ 以正概率非零。(2) 还没有把条件扩展到整条极限轨迹。

可以同步读出两处停留总时间的经验分布。对 $I_i^1 I_i^2=1$，在每条桥上任取一个访问时刻 $s_i^a$，按 $R^3 b$ 缩放。则沿上述聚点，
$$
   \frac1{Y_R}\sum_i I_i^1 I_i^2
          \delta_{(i/R,s_i^1,s_i^2,T_i^1,T_i^2)}
     \ \Longrightarrow\
       C(dx)\,\delta_{\sigma_1(x)}(ds_1)\,\delta_{\sigma_2(x)}(ds_2)
                                                 D_2(dt_1,dt_2) ,    \tag{3}
$$
其中 $\sigma_a(x)$ 为第 $a$ 条极限轨迹经过 $x$ 的唯一时刻，$D_2$ 为 $\operatorname{Dirichlet}(1,1,\kappa)$ 略去余量。独立图在[独立相遇极限](../symmetric/palm.md#两份图的同点相遇)已知的空带及 $1<\rho<6/5$ 上有对应结论，右侧改用 $(\kappa+1)^2J$ 和两个独立的 $\operatorname{Beta}(1,\kappa)$。同图 (1)–(3) 允许端窗与计时盒相交。

## 极限的尖锐局部矩

若 $\zeta=0$，由[接触比 (2)](../symmetric/root.md#结论)，$M_R$ 的局部一次矩趋零，故以下先设 $\zeta>0$。[同图高阶上界 (3)](../symmetric/shared.md#共同预算下的高阶上界)给 $M_R$ 的局部所有固定阶矩紧性及一致可积性，且对角幂尾保证极限矩测度在各对角上没有质量。由一致轨迹收敛，$M$ 支于两条极限轨迹的交集。要用[小球矩判据](measure.md#设定)，须将该文献链中形如 $r^{3+(m-1)(3-2s)}$、$s>1$ 的幂改成恰为 $r^{m+2}$。以下证明更强的支配。固定紧区和整数 $m\ge1$，
$$
 \boxed{\quad
  \mathbb E M^{\otimes m}(d\mathbf x)
       \le C_m \left(\sum_{\pi\in S_m}
              \prod_{a=1}^{m-1}|x_{\pi(a+1)}-x_{\pi(a)}|^{-1}
                      \right)^2\,d\mathbf x .
      \quad}                                                         \tag{4}
$$
常数可随紧区、$\zeta$、端窗改变。不能从此式直接将 $C_m$ 换成 $\vartheta^m$。

先在任意两点距离至少 $\delta>0$ 的区域估计，常数与 $\delta$ 无关，允许 $R$ 的门槛依赖 $\delta$。将空间距离按一个固定数缩小到至多一，写作 $d_{ij}$。在这些格点的有限表上，
$$
        G_{\rm lat}(i,j)\lesssim g/d_{ij},\qquad
        G_{\rm lat}(i,f_R)\lesssim\sqrt g ,
$$
前者由[分离点的普通极限](../tensor/apply.md#结论)和牛顿核，后者由[普通增长](../twoplane/regular.md#结论)。$f_R$ 是单色方差一的格点窗。

对 $m$ 个位置选择 $e_1^\perp$ 一平面上的单位向量 $u_i$ 和一个额外方向 $u_*$，使得
$$
       1-u_i\cdot u_j\asymp_m d_{ij},\qquad
                      1-u_*\cdot u_i\asymp1 .
$$
一种取法是按三个空间坐标各放一条独立一维布朗运动，位置平移至固定正盒内，三值相加作角度的原始值。差的方差是两点的一范数距离。由有限个高斯小球界与尾界，有一种实现使每点绝对值有界、每对差的模至少为 $c_m\sqrt{d_{ij}}$ 且至多 $C_m\sqrt{d_{ij}}$。乘适当固定小数使全部角度在 $[-1,1]$ 内，$u_*$ 取角度 $\pi$。

记 $V_i=(e_1+\mathrm i u_i)\cdot s_i$，$W=(e_1+\mathrm i u_*)\cdot s_{f_R}$。按[三个零向量的检验](contact.md#三个复零向量的检验)同样的方法，对 $W+g^{-1/2}\sum_i V_i$ 作单参数磁源。其二矩至多 $C_m$，各混合矩非负，故
$$
                     \left\langle W^4\prod_i V_i^4\right\rangle
                                             \le C_m g^{2m}.
$$
现在按[同点切口](../symmetric/shared.md#共同预算下的高阶上界)只留指定配对，每点给两条桥各一枚二荷切口。对各自访问顺序 $\pi,\sigma$，端点收缩有固定正下界，连续标记之间的收缩至少为 $c_m d_{ij}$。因此这一顺序的 $\int\prod_i T_i^1T_i^2\,d\Pi_2$ 至多为
$$
                C_m g^{2m}\prod_{a<m}
                 d_{\pi(a),\pi(a+1)}^{-1}
                 d_{\sigma(a),\sigma(a+1)}^{-1}.
$$
全部顺序相加，用 $g/b=O(1)$，除以 $Y_R^m$，分离区域传极限再送 $\delta\downarrow0$，得到 (4)。对边长 $O(r)$ 的盒，将顺序和的平方用 $m!$ 乘平方和上控，每项从末点起依次积分，每消一条边付 $C r$，最后一点付 $C r^3$。故
$$
                         \mathbb E M(B(x,r))^m\lesssim_m r^{m+2}.
$$
由[绝对连续 (2)](measure.md#设定)得 (1) 的 $M$ 部分。此处用的是极限核的准确幂，并未要求 $g_R$ 与 $1/R$ 一致可比。

## 端点与时间

检验 $A$ 的四个坐标分别乘以任意光滑有界非负函数，等价于把四根外腿分别换窗，保持原来的归一因子。由[钉点恒等式](../reconnect/pin.md#不读根点的配对)及其后面的时间公式，插入同一处 $T_i^1T_i^2$ 所得四腿质量对四根窗完全对称。故可对[单点荷极限](../symmetric/root.md#结论)极化。$\zeta>0$ 时，除以 $b^2$ 后，该质量与 $\vartheta$ 乘两份独立单桥一访质量之积除以 $b^2$ 的差，在固定紧集一致趋零。一访质量除以 $b$ 的极限正是[一阶时间密度](measure.md#交点局部时间)按相应端点测试加权的值，由 $c_2=2\alpha\zeta$ 和 $H_2/4$ 得到。故对任意这些四端测试及空间连续紧支测试，$M$ 与 $\vartheta J$ 的平均相同。按乘积测试的稠密性得到 (2)。

最后由[经验时间律 (2)](scale.md#两条普通桥)先将 (3) 的时间时刻坐标略去，其余读数的联合极限为 $(\kappa+2)(\kappa+3)M(dx)D_2(dt_1,dt_2)$。先验紧性只需总测度一次矩有界和时长紧。保留时刻后，每个极限必须在 $x=X^1_{s_1}=X^2_{s_2}$，因线性插值误差至多一格。由[布朗路径唯一到访时刻](../symmetric/palm.md#牛顿平台上的时间标记)，$J$ 几乎处处两条路径各有唯一时刻。(1) 将它传给 $M$，得 (3)。独立时同样应用经验时间律并用原有相遇极限。单桥也有相应的 $(\kappa+1)L(dx)\,\delta_{\sigma(x)}(ds)\operatorname{Beta}(1,\kappa)(dt)$ 极限，由[单桥 (1)](scale.md#一条普通桥)和时间几乎处处的唯一性即可。
