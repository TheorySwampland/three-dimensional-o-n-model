# 软标量模型的双副本正性

**研究推导，待复核。** 在 [GG 原格环面及外单极的记号](../lattice/maxwell.md#有限环面和方向)下取 $X=n+Rb/(2\pi)$，$\partial X=q$，$R=*d$，$c=e_f^2/(4\pi^2)$。只在本页记
$$
Z_q(h)=\frac{\mathcal Z_q(h)}{\mathcal Z_0(0)},\qquad
G_q(t)=Z_q(-it),\qquad z_q=Z_q(0),
$$
其中 $\mathcal Z_q(h)$ 是权 (1) 对 $e^{i\langle h,X\rangle}$ 的未归一积分。因此 $z_0=1$，$z_q>0$ 对每个零和整数荷表成立，$G_q(t)>0$ 对实 $t$ 成立。$Z_0(h)>0$ 对实 $h$ 成立，见[对偶表示 (2)](../lattice/maxwell.md)。所有荷表均零和，所有方向实，允许复参数。以下保持软标量及全部闭磁通扇区。

## 和差核

以 $d\mu_q$ 表示除以真空配分的 $X$ 测度，其总质量为 $z_q$。取两份场 $X,X'$，写
$$
S=X+X',\qquad D=X-X'.
$$
令 $u,v$ 为两条整数荷表。对 $u\equiv v\bmod 2$ 及任意复测试函数 $f,g$，置
$$
K((u,f),(v,g))=
\int \overline{f(S)}g(D)\,
d\mu_{(u+v)/2}(X)d\mu_{(u-v)/2}(X').
\tag{1}
$$
奇偶不合时置零。函数允许至多线性指数增长。则 $K$ 半正定。特别地，取 $u=v=0$ 得一个真空双副本内积。可另在每份原权乘同一因子 $\exp(-X^\mathsf T T X/2)$，其中 $T$ 是任意实对称矩阵且 $c^{-1}I+T>0$，再以改变后的真空配分归一，(1) 仍半正定。

**证明。** 两组半径写成 $r_x,s_x$，引入
$$
a_x=(r_x+s_x)/2,\qquad \eta_x=(r_x-s_x)/2 .
$$
把两组原角换为 $B+C,B-C$ 模 $2\pi$。$B,C$ 使用独立 Haar 概率，因为这个环面同态满射。取主值时出现的 $2\pi$ 整跳可吸收到两组原整数表中，所加的表为 $R$ 作用于整数键表，不改其散度。于是
$$
S=m+RB/\pi,\qquad D=l+RC/\pi,\qquad
\partial m=u,\quad\partial l=v,\quad m\equiv l\bmod2 .
$$
对每组 $B,C$，两原整数表的和差到上述同奇偶表是一一对应。对偶边上固定奇偶表后，两组求和彼此独立。Maxwell 项及新增二次项恰为
$$
\exp[-S^\mathsf T (c^{-1}I+T) S/4]\,
\exp[-D^\mathsf T (c^{-1}I+T) D/4].
$$

原格键 $b=xy$ 上，两角的相互作用指数相加为
$$
2(a_xa_y+\eta_x\eta_y)\cos B_b\cos C_b
-2(a_x\eta_y+\eta_xa_y)\sin B_b\sin C_b .
\tag{2}
$$
把每个指数函数按幂级数和二项式展开。余下径向测度包含两份单点势、Jacobian 和所有键的径向平方项，在每一点独立交换 $r_x,s_x$ 下不变。故 $\eta_x$ 次数必须逐点为偶数才有贡献。每取一个正弦对恰给一个 $\eta$，余弦对给零或两个，故总正弦对数为偶数，(2) 的负号全部抵消。积分之后每一项是非负实系数乘 $p(B)p(C)$，$p$ 为同一个实三角单项式。逐项绝对积分合法，因取绝对值后径向增益至多 $\exp[C\sum_x(r_x^2+s_x^2)]$，而单点势有严格正的四次系数，角及整数部分由有限维正定高斯和控制。

给定奇偶表 $\gamma$ 和这样的 $p$，令
$$
L_{\gamma,p}(u,f)=
\sum_{\partial m=u,\ m\equiv\gamma\bmod 2}
\int p(B) f(m+RB/\pi)
e^{-(m+RB/\pi)^\mathsf T(c^{-1}I+T)(m+RB/\pi)/4}\,dB .
$$
上面的分解把 (1) 写成
$\overline{L_{\gamma,p}(u,f)} L_{\gamma,p}(v,g)$ 的非负加权和，奇偶不合时同一 $\gamma$ 不能同时出现。证毕。这里各 $L_{\gamma,p}$ 内的三角单项式可变号，不需要条件概率解释。

## 扇区与源

先取 $T=0$。对实表 $t,s,h,k$，有
$$
\boxed{\begin{aligned}
|Z_q(h-it) Z_r(k-is)|^2
&\le G_{q+r}(t+s)G_{q-r}(t-s) Z_0(h+k)Z_0(h-k),\\
|Z_q(h-it)|&\le G_q(t) Z_0(h).
\end{aligned}} \tag{3}
$$
在 (1) 的两端用 $u=q+r,\ v=q-r$，取
$$
f(x)=\exp\langle (t+s-i(h+k))/2,x\rangle,\qquad
g(x)=\exp\langle (t-s+i(h-k))/2,x\rangle.
$$
非对角项正是左边模内乘积，对角项分别为 $G_u(t+s) Z_0(h+k)$ 和 $G_v(t-s) Z_0(h-k)$，故由 Cauchy–Schwarz 得第一行。第二行取 $r=0,\ k=s=0$。

记 $V_q(t)=\nabla^2\log G_q(t)$ 为 $q$ 扇区按 $e^{\langle t,X\rangle}$ 倾斜并归一后的协方差，$V=V_0(0)$。由 (3) 有
$$
\begin{gathered}
V_q(t)\succeq V,\qquad
G_q(t)\ge z_q\exp\big(\langle t,\mathbb E_q X\rangle+t^\mathsf T Vt/2\big),\\
\nabla^2(-\log Z_0)(h)\preceq V,\qquad
Z_0(h)\ge \exp(-h^\mathsf T Vh/2),\\
z_{q+r}z_{q-r}\ge z_q^2 z_r^2,\qquad z_{nq}\ge z_q^{\,n^2}\quad(n\in\mathbb Z).
\end{gathered} \tag{4}
$$
第一行沿 $h=0$ 对 (3) 第二行取对数和二阶导，再沿 $t$ 积分。第二行用 (3) 第一行的真空实角情形，在 $k=0$ 二阶微分。最后一行先令所有源为零，再对 $\log z_{nq}$ 作二阶差分归纳。前两行的真空结论也可对照 [XY 的和差定向法](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)。

另固定物质权，单独改变 Maxwell 代价 $a=c^{-1}>0$。设 $E_q=\langle q,(D_0^\mathsf T D_0)^+q\rangle$，$D_0$ 为对偶梯度。因 $\partial=-D_0^\mathsf T$，满足 $\partial x=q$ 的最小平方范数就是 $E_q$。于是
$$
\frac d{da}\log z_q
=-\tfrac12\left(\operatorname{tr}(V_q(0)-V)+|\mathbb E_q X|^2\right)
\le-E_q/2.
$$
即[分出 Coulomb 自能](../lattice/maxwell.md)后的正余因子 $e^{a E_q/2} z_q$ 也随 $a$ 不增。改变格距、同时调节标量参数时不能直接使用这一单调性。(3) 比单用自能给出了真实的 $z_q$ 因子，未提供随格距一致的单极重整化。

## 四阶张量及连续极限

在真空下，对任意有限组线性读数写 $V_{ij}=\mathbb E X_iX_j$。取 (1) 的真空块内 $f_{ij}(x)=x_ix_j-2V_{ij}$，得
$$
\boxed{\quad
K((0,f_{ij}),(0,f_{kl}))=
2\operatorname{cum}(X_i,X_j,X_k,X_l).
\quad} \tag{5}
$$
因为和差场的交叉协方差为零，四阶截断量按两原副本相加。故四阶截断张量以任意两槽对其余两槽均半正定，特别是
$$
0\le\kappa(X_A,X_A,X_B,X_B)
\le\sqrt{\kappa_4(X_A)\kappa_4(X_B)} .
$$
下界将两对均取 $(A,B)$，上界将两对取 $(A,A),(B,B)$。可任意固定线性读数，按[单位磁通和各阶矩](source.md#极限和全阶界)取原顺序的两次极限。于是 (1) 的真空块对连续柱函数成立，(3)–(5) 的真空结论对任意 $L^2$ 窗均成立。对 (1) 先用至多线性指数增长的连续函数，再按和场边缘律的 $L^2$ 逼近及普通 Cauchy–Schwarz 延至该空间。这里不要求外单极有极限。

[共同反项的非零截断四点](family.md#共同结论)结合 (5) 给单个实光滑紧支窗 $h$ 的严格 $\kappa_4(J(h))>0$。例如四个窗上的非零截断量可用极化分解到它们的带号和。还可由 (5) 逐对取 Cauchy–Schwarz，得到任意四窗的截断量模不超过各自自截断量四次方根的乘积。因此非零混合见证的每一个窗都有严格正的自截断量。

## 没有非零的高斯方向

取有[全旋转](../diagonal/rotation.md#结论)及[共同隙和非高斯见证](family.md#共同结论)的同一连续 GG 聚点。则对任意实 $h\in L^2(\mathbb R^3;\mathbb R^3)$，
$$
\boxed{\quad P_T h\ne0\quad\Longrightarrow\quad
\kappa_4(J(h))>0 .\quad} \tag{6}
$$
这里 $P_T$ 是到散度零子空间的投影。反向也成立，因为守恒使 $J(h)=J(P_T h)$。

记四阶截断量为 $T_4$。由上述四槽乘积界，若 $\kappa_4(J(h))=0$，则用 $h$ 的任意平移旋转作第一槽、任意三个紧支光滑测试 $g_2,g_3,g_4$ 作其余槽都有 $T_4=0$。固定后三槽，第一槽按 $L^2$ 连续性有 Riesz 代表 $w$，它散度为零，且在每个单位盒 $Q_z$ 内有
$$
\|w\|_{L^2(Q_z)}\le C_g e^{-a |z|}
$$
其中 $a>0$。这是[分离聚簇](infrared.md#两组分离时直接用净流的矩)逐项用于截断量，第一槽与后三槽隔开，二阶矩控制第一槽。故 $\widehat w$ 实解析。

对每个固定的外部正交变换 $R$，将上述正交性关于平移作 Fourier 变换。两个 $L^2$ 函数的乘积可积，故
$$
\widehat w(p)^*R\,\widehat h(R^{-1}p)=0
$$
对几乎处处 $p$ 成立，轴向量的行列式符号可消去。由 Fubini 换序，再作 $p=Rq$，对几乎处处 $q$ 及几乎处处 $R$ 此等式成立。固定这样的 $q\ne0$ 且 $\widehat h(q)$ 的横向分量非零，$\widehat w$ 的连续性允许使用所有 $R$。对任意固定的 $p$，$|p|=|q|$，所有将 $q$ 送到 $p$ 的 $R$ 把该横向向量张成整个复横截面，因二维正交群的标准表示在复数上不可约。于是 $\widehat w(p)=0$。若 $P_T h\ne0$，这给正测集上的消失，实解析性迫使 $\widehat w\equiv0$。这与存在四个紧支光滑见证矛盾。

同样有严格的特征函数及矩母函数比较
$$
\mathbb E e^{iJ(h)}>e^{-\mathbb E J(h)^2/2},\qquad
\mathbb E e^{J(h)}>e^{\mathbb E J(h)^2/2}
\qquad(P_T h\ne0).
$$
两边的对数差沿 $th$ 均是偶凸函数，见 (4)。在零处其四阶导数均为严格正的 (6)，故离原点严格为正。

## 加入有限秩正二次型

对真空中固定的一组线性读数 $Y=(Y_1,\ldots,Y_k)$，在原概率上乘 $e^{-tY^\mathsf T H Y/2}$ 再归一，$H\succeq0,\ t\ge0$，记协方差为 $V(t)$。由 (1) 的和差平方分离，这个新律仍满足 (5)。这一点对上述 GG 的连续聚点和 [XY 整数流](../../../ising-to-o-n/work/continuity/cumulant.md#共同无向图)都成立，后一模型的和差核由条件独立同律直接给出。于是
$$
-V'(t)_{ij}
=(V(t) H V(t))_{ij}+
\tfrac12\sum_{kl} H_{kl}\,\kappa_t(Y_i,Y_j,Y_k,Y_l)
\quad\Longrightarrow\quad -V'(t)\succeq V(t) H V(t)
$$
按矩阵序理解，最后一项用 $H$ 的秩一分解和 (5)。在 $V(0)$ 的像内所有 $V(t)$ 均可逆，因为倾斜密度严格正。对逆矩阵积分，再延拓至全空间，有
$$
\begin{aligned}
V(t)&\preceq V(0)^{1/2}(I+tV(0)^{1/2}H V(0)^{1/2})^{-1}V(0)^{1/2},\\
\mathbb E e^{-tY^\mathsf T H Y/2}&\ge
\det(I+tV(0)^{1/2} H V(0)^{1/2})^{-1/2}.
\end{aligned}
$$
第二行由对数导数 $-\operatorname{tr}(HV(t))/2$ 积分。此处是同一真空律的二次倾斜，未识别不同 GG 反项或 XY 温度间的 Radon–Nikodym 导数。
