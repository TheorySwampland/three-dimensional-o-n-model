# 有序态的纵向红外振幅为零

三维最近邻单位球面铁磁，自旋 $s_i\in S^{N-1}$，单边权 $e^{\beta s_i\cdot s_j}$，零外场。取任意固定 $0<\beta<\infty$、任意有限整数 $N\ge5$。设 $\nu$ 是磁化为 $m e_X$ 的平移遍历 Gibbs 态，$m>0$。写 $X=e_X\cdot s$，其余正交坐标称为横轴。

## 定理

有 $a_L=0$。因而沿所有实 $R\to\infty$，
$$
 \begin{aligned}
 R^{-5/2}\sum_{i\in\mathbb Z^3} f(i/R)(s_i-me_X)&\Longrightarrow\Phi(f),\\
 \mathbb E\Phi(x)\Phi(y)^{\mathsf T}
     &=\frac{a_T}{4\pi|x-y|}(I-e_X e_X^{\mathsf T}),
       \qquad m^2\le\beta a_T\le1 .
 \end{aligned}                                                         \tag{1}
$$
极限恰为 $N-1$ 个独立同振幅的无质量高斯自由场。收敛在强 Schwartz 对偶上成立，有全部混合矩收敛。二、三、四分量的同一结论见[低分量有序态](../continuity/transverse.md)。

还可同时取任何固定有限组单点多项式 $F$。对 $D_j$ 表示 $D_jY_j=X,D_j X=-Y_j$ 的共同转动导数，$Y_1,\ldots,Y_{N-1}$ 是正交横轴。每个 $F$ 的中心化长波都是
$$
             \frac1m\sum_j \nu(D_jF)\,\Phi_j .                         \tag{2}
$$
以下论证全程在固定温度，使用有序态的横向一维性。若只需自旋的 (1)，还可用[四次以内的单点读数](short.md)省去完整的横向一维性和一般局部重构。新步骤是对倾斜坐标作稀疏观测，用**记录本身作为有符号权**比较两组未观测坐标的条件方差。

## 既有输入

由[态分类](../continuity/sphere.md)和[正场逼近](../continuity/face.md)，$\nu$ 关于固定 $e_X$ 的正交群不变，且是同温度、同向非负场的有限周期图的局部极限。由[自旋联合极限](../continuity/ergodic.md)，(1) 只需排除协方差系数中的 $a_L e_Xe_X^{\mathsf T}$。

对单点多项式取[全尺度联合长波](../embedding/polynomial.md)的实 Gram 向量 $[F]$。内积为联合自由场中牛顿核的系数，故 $\|[X]\|^2=a_L$，$\|[Y]\|^2=a_T>0$。设 $P_0$ 是稳定子群的共同平均。由[有界局部读数的横向极限](../continuity/observable.md)，
$$
 [F-P_0F]=\frac1m\sum_j\nu(D_jF)[Y_j].
                                                                        \tag{3}
$$
这里 $[P_0F]$ 与各 $[Y_j]$ 正交。对 $D=[0,1)^3$ 内的有限组二进子盒，盒指示函数也可用作联合长波的测试。用光滑函数逼近时，靠近边界宽度 $\epsilon$ 的层至多涉及 $O(\epsilon R^3+R^2)$ 点，每点到整个盒的格林行和是 $O(R^2)$，故由单点多项式次高斯界可在二阶矩中去掉边界层。

记 $a_2=\nu(X^2-Y^2)$。有
$$
                          0<a_2\le m^2<m .                              \tag{4}
$$
严格正性见[单点球谐正性](../embedding/charge-axis.md)，上界用[同点协方差支配](../ising-ii/lorentz.md#任意分量数的协方差支配)得 $\operatorname{Var}X\le\nu Y^2$。$m<1$ 由单点条件密度严格为正。

## 保留第三根受场轴的矩阵比较

取两根正交横轴 $Y,Z$。固定 $-1<c<1$，记
$$
            d=\sqrt{1-c^2},\qquad U=cX+dY,\qquad V=dX-cY .
$$
任意有限多个点各乘一份关于 $U_i$ 的严格正连续对数凹权，改动后的态记为 $\mu$。那么对**任意实有限支撑** $b$，
$$
                    \operatorname{Var}_{\mu}(V_b)\le\mu(Z_b^2),
              \qquad V_b=\sum_i b_i V_i,\quad Z_b=\sum_i b_i Z_i .      \tag{5}
$$

先在有限同轴场图证明。其 $X$ 场在 $V$ 上的投影为 $h_i\ge0$，在 $U$ 上还有任意实场。另加 $sZ_b$，$s>0$，用角标 $s$ 表示新期望。$U,V,Z$ 只占三个方向，还留至少两根轴，取其中一根 $T$。由[余维二协方差支配](../ising-ii/lorentz.md#任意分量数的协方差支配)逐对比较，再按 $h_i h_j\ge0$ 求和，
$$
        \operatorname{Var}_s Z_h\le\mu_s(T_h^2)=\mu_s V_h .
$$
等号在 $V,T$ 平面作整体旋转即可。再在 $V,Z$ 平面作 $Z'=V,V'=-Z$ 的旋转。对 $Z_h$ 和 $V_b$ 分别分部积分得
$$
 \begin{aligned}
   \mu_s V_h&=\operatorname{Var}_s Z_h-s\operatorname{Cov}_s(Z_h,V_b),\\
   -\mu_s Z_b&=\operatorname{Cov}_s(V_b,Z_h)-s\operatorname{Var}_s V_b .
 \end{aligned}
$$
故 $\operatorname{Cov}_s(V_b,Z_h)\le0$，$s\operatorname{Var}_s V_b\le\mu_s Z_b$。令 $s\downarrow0$ 得 (5)。所有额外单点权在两次旋转下均不动。最后只在 (5) 中取正场图的局部极限，$b$ 和全部改动均已固定，无需把 $h$ 的整图和传入无限态。

## 以稀疏记录作权

对实多项式 $F$ 定义
$$
 \lambda_F=\frac{\nu(VF(U))}{dm},\qquad
 A_F=V(F(U)-\lambda_F),\qquad B_F=Z(F(U)-\lambda_F).
$$
两者的均值均为零。并且
$$
                              [B_F]=0 .                                 \tag{6}
$$
确实 $B_F$ 在 $Z$ 反号下为奇，只需看 $D_Z$。在 $Y,Z$ 平面用稳定子转动 $Z'=Y,Y'=-Z$，得
$\nu(YF(U))=d\nu(Z^2F'(U))$。故
$$
 \nu D_Z B_F=\nu(XF(U))-c\nu(Z^2F'(U))-m\lambda_F=0 .
$$
用 (3) 得 (6)。

现在要求 $0<F<1$ 且 $F,1-F$ 在 $[-1,1]$ 上均对数凹。用[稀疏二元观测](sparse.md)读 $P=F(U)$，固定 $t>0$，$p=t^2/R^2$，$R=2^n$。给定自旋后，在 $D_R=[0,R)^3\cap\mathbb Z^3$ 独立记录 $0,+,-$，概率分别为 $1-p,pF(U_i),p(1-F(U_i))$。给定记录 $\omega$，其后验正是 (5) 允许的改动态。令
$$
          b_i(\omega)=\mathbf1_{\{\omega_i=+\}}/p-\lambda_F
                     \quad (i\in D_R),\qquad b_i=0\quad(i\notin D_R).
$$
对于每份记录这是确定有符号权。于是 (5) 给
$$
     \mathbb E\operatorname{Var}(R^{-5/2}V_b\mid\omega)
                 \le\mathbb E(R^{-5/2}Z_b)^2 .
$$
另一方面，给定自旋，$b_i$ 的均值为 $F(U_i)-\lambda_F$，方差至多为 $1/p$，各点独立。用 $S_R$ 表示 $D_R$ 上的中心化和乘 $R^{-5/2}$，得
$$
       \|R^{-5/2}V_b-S_R(A_F)\|_2\le 1/t,
       \qquad \|R^{-5/2}Z_b-S_R(B_F)\|_2\le 1/t .
$$
写 $\Pi_\omega$ 为对记录的条件期望投影。三角不等式及 (6) 于是给出
$$
       \limsup_R\|(1-\Pi_\omega)S_R(A_F)\|_2\le 2/t .                  \tag{7}
$$

把 $[A_F]$ 正交投影到 $[F(U)]$ 的张成空间上，记余量为 $[Q]$，$Q=A_F-\alpha F(U)$。若 $[F(U)]=0$，取 $\alpha=0$。由单点多项式次高斯界和联合自由场极限，[稀疏观测定理 (1)](sparse.md)适用，故对每个固定 $t$，
$$
                         \|\Pi_\omega S_R(Q)\|_2\to0.
$$
在 $S_R(A_F)$ 和 $S_R(Q)$ 的内积中分开记录投影及其正交补。投影部分趋零，其余部分用 (7) 和 Cauchy。设 $I>0$ 为 $D$ 的牛顿核双重积分，得到
$$
                I\|[Q]\|^2\le(2/t)\sqrt I\|[Q]\|.
$$
令 $t\to\infty$，即得 $[A_F]\in\operatorname{span}[F(U)]$。这里必须先固定 $t$ 送 $R$，不要求观测定理对增长的 $t$ 一致。

## 两个线性映射

先取任意固定 $k\ge3$，在次数至多 $k$ 的实多项式上考察
$$
                     S(F)=[F(U)],\qquad T(F)=[A_F] .
$$
这是两个线性映射。刚才的条件允许 $F$ 在 $1/2+u/4$ 的一个开邻域任取，因为该仿射函数和其补函数在闭区间上均严格处于零与一之间，且两者对数的二阶导数均一致严格为负。故 $S(F)\wedge T(F)=0$ 在一个开集上成立。其值域只需用有限维的两个像空间之和，各坐标是多项式，于是对所有 $F$ 成立。

若 $S$ 秩至少二，则存在与 $F$ 无关的数 $\gamma$ 使 $T=\gamma S$。确实先选两份 $S$ 像线性无关的多项式，对它们的和用共线性得同一比例。对其它非零像的读数，可以与其中一份作相同比较。若 $S(F)=0$，将 $F$ 分别加到所选两份中即可得 $T(F)=0$。

## 只用一、二、三次读数排除秩二

若在某个 $c\in(-1,1)$ 处 $S$ 秩至少二，则在一个非空开区间上都如此，因为固定两份像的 Gram 行列式连续。于是上述比例关系在这一区间成立，$\gamma$ 可依赖 $c$。在关系两侧取 $Y$ 方向的转动导数均值，这个运算在长波向量上良定义，由 (3) 和 $[Y]\ne0$ 即知。

记 $C_l(c)=\nu(U^l)$，这是 $c$ 的多项式，因为含奇次 $Y$ 的项均为零。用 $D_Y U=V,D_Y V=-U$，且作为参数 $d\partial_c U=V,d\partial_c V=-U$。对 $F(u)=u^l$，
$$
 \begin{aligned}
  \nu(VU^l)&=\frac d{l+1} C_{l+1}'(c),\qquad
                 \lambda_F=\frac{C_{l+1}'(c)}{(l+1)m},\\
  \nu D_Y(F(U))&=d C_l'(c),\\
  \nu D_Y(A_F)&=d\partial_c\nu(VU^l)+\lambda_F\nu U
                          =\frac{d^2}{l+1} C_{l+1}''(c).
 \end{aligned}
$$
末行转动自旋时 $\lambda_F$ 是常数，故参数微分只作用于第一项。$l=1$ 时 $C_1(c)=mc$、$C_2(c)=\nu Y^2+a_2c^2$，得 $\gamma=d a_2/m$。因此
$$
             \frac{C_{l+1}''(c)}{l+1}=\frac{a_2}{m} C_l'(c),
                               \qquad l=1,2,3.                        \tag{8}
$$
两边为多项式，故是恒等式。

写
$$
 \begin{aligned}
 C_3(c)&=a_3 c^3+3b c,\qquad b=\nu(XY^2),\\
 C_4(c)&=a_4 c^4+6e c^2+\nu Y^4,\qquad
                   e=\nu(X^2Y^2)-\tfrac13\nu Y^4 .
 \end{aligned}
$$
由球面约束及横向对称，
$$
                    m-a_3=(N+2)b,\qquad a_2-a_4=(N+4)e .               \tag{9}
$$
第一式用 $a_3=\nu X^3-3b$；第二式用 $a_4=\nu X^4-6\nu(X^2Y^2)+\nu Y^4$，以及任意不同正交横轴的 $\nu(Y^2Z^2)=\nu Y^4/3$。令 $r=a_2/m\in(0,1)$。比较 (8) 中 $l=2,3$ 的系数给出
$$
                   a_3=r a_2,\qquad a_4=r a_3,\qquad e=r b.
$$
于是 $a_2-a_4=r(m-a_3)$，由 (9) 得 $(N+4)rb=(N+2)rb$，迫使 $b=0$。但 $a_3=r^2m<m$，与 (9) 矛盾。这证明对每个 $-1<c<1$ 和每个 $k\ge3$，$S$ 的秩至多为一。

## 纵向消失和单点读数

取 $c=1/\sqrt N$。因各横轴平方的长波向量相同且 $[X^2]+(N-1)[Y^2]=0$，由 (3) 有
$$
      [U^2]=2cd[XY]=2cd\frac{a_2}m[Y]\ne0,\qquad
      [U]=c[X]+d[Y].
$$
上述两向量共线，而 $[X]\perp[Y]$，故 $[X]=0$，即 $a_L=0$，得到 (1)。

再任取 $-1<c<1$，此时 $[U]=d[Y]\ne0$。故每个 $[F(U)]$ 都与 $[Y]$ 共线，特别没有稳定子不变分量。对 $c=\pm1$ 用连续性，对任意轴只须改变 $Y$ 的选择。各方向的固定次幂按极化张成同次齐次多项式，因此全部单点多项式均无稳定子不变的长波。由 (3) 即为 (2)，所述联合收敛与混合矩由[单点多项式极限](../embedding/polynomial.md#联合长波极限)给出。
