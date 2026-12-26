# 四阶主项的径向交换公式

**研究推导，待复核。** 本页只计算经典能量的导数。沿用[末层 Hessian 的记号](hessian.md)及[粗面截断量命题](expansion.md#命题)，$w$ 可取任意实粗面表。计算不要求驻点为全局极小。写 $L=5^N,\ \epsilon=d/L,\ g=e_f=e\sqrt\epsilon,\ \rho=\epsilon/g$。细格外差分 $D_f$ 和站点梯度 $\nabla_f$ 均不除以格距。

## 消去粗标签

令
$$
a=D^*w,\quad v=H^{-1}a,\quad b=U_3(v,v,\cdot),\quad
D U(x(t))=t a,\qquad x(0)=0 .
$$
由于 $H$ 正定，有限维隐函数定理给原点附近光滑的 $x(t)$。取加源驻点值
$$
S(t)=U(x(t))-t a^\mathsf T x(t).
$$
由 $x'(0)=v,\ x''(0)=-H^{-1}b$ 得
$$
S''(0)=-a^\mathsf T H^{-1}a,\quad
S'''(0)=U_3(v,v,v),\quad
S^{(4)}(0)=U_4(v,v,v,v)-3 b^\mathsf T H^{-1} b .
\tag{1}
$$

由[给定标签的驻定性](hessian.md#所用驻定性)，令粗键标签 $l=\eta_b^{-1}\mathcal B_N A$，$\eta_b=E_0/L$，粗站标签 $r$ 独立保留。沿 $x(t)$ 的细构形对下式的全部 $(\psi,A,r)$ 方向驻定，
$$
g^{-2}\mathcal S(\psi,A,\epsilon+\eta_b r)
-t\eta_b^{-1}\langle w,D\mathcal B_N A\rangle .
$$
确实，任意变分先取其诱导的粗标签变分，用临界构形对标签的微分提升，原变分减去此提升就保持粗数据。两部分分别由加源的粗驻定和 [`SR_stat`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGSev.lean#L1012-L1025) 消失。这里用于提升的构形在真空附近光滑，见[`sol_smooth`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGSev.lean#L1179-L1210)。

在真空附近写 $\psi_x=g R_x e^{i\varphi_x}$，$A=g B-\nabla_f\varphi$，$R_x>0$。除去
$$
K_Ng^{-2}\|\epsilon+\eta_b r-\mathcal P(e^{i\theta(A)}\psi)\|^2
$$
以外的所有项只依赖 $(R,B)$，源也如此，因为[粗细差分恒等式](hessian.md#只对曲率作对偶)给 $D\mathcal B_N=L^{-1}\mathcal Q_N D_f$。上述平方中的复残差，在真空处对实 $r$ 和逐块常值的 $\varphi$ 分别有微分 $\eta_b I$ 与 $-i\epsilon I$。这里用 $\mathcal P\theta(A)=0$，故块平均中的角修正不产生线性项。这两组方向给到粗复站数据的满秩实映射，小邻域内仍满秩。驻定使残差本身为零。此论证只需每个有限环面上某个非空邻域，不要求隐函数邻域对格距一致。

于是 $S(t)$ 正好是下式在真空附近的驻点值，
$$
\begin{aligned}
&\tfrac12\|D_f B\|^2+\tfrac12\|\nabla_f R\|^2
+\sum_{l=xy} R_xR_y(1-\cos(gB_l))+\kappa g^2\sum_x(R_x^2-\rho^2)^2\\
&\hspace{45mm}-t\langle f,B\rangle,\qquad
f=L^{-1/2}D_f^*\mathcal Q_N^*w .
\end{aligned}\tag{2}
$$
真空为 $(R,B)=(\rho,0)$，Hessian 的两块均正定。故局部解唯一，$B$ 关于 $t$ 奇而 $R$ 偶。特别是 $U_3(v,v,v)=0$，且所有源导数在 $w$ 作整体粗格平移时不变。

## 细格公式

写
$$
A_f=D_f^* D_f+\epsilon^2 I,\quad
G_f=(\nabla_f^*\nabla_f+8\kappa\epsilon^2 I)^{-1},\quad
u=A_f^{-1}f,\quad s_x=\sum_{l\ni x} u_l^2 .
$$
由 (2) 的驻定方程，
$$
B=t u+O(t^3),\qquad R=\rho-t^2\,\tfrac{g^2\rho}{2}G_f s+O(t^4).
$$
在四次项中 $B$ 的三次修正乘 $A_f u-f$ 而消失。取 $y$ 为 $R-\rho$ 的二次项系数，则剩下的四次项为
$$
\tfrac12 y^\mathsf T G_f^{-1}y+\tfrac{g^2\rho}2 y^\mathsf T s
-\tfrac{g^4\rho^2}{24}\sum_l u_l^4 .
$$
代入 $y$，由 $g^4\rho^2=e^2\epsilon^3$ 及 (1)，得
$$
\boxed{\quad
3 b^\mathsf T H^{-1} b-U_4(v,v,v,v)
=e^2\epsilon^3\left(\sum_l u_l^4+3 s^\mathsf T G_f s\right).
\quad} \tag{3}
$$
第一项来自离散余弦的四次项，第二项来自站点模长对两次键场的响应。两项都非负。

## 连续极限

对固定有限粗面测试 $w$，令 $h=h_w$ 为[帐篷乘指标测试](axis.md#有限个面上的下界)。定义
$$
B_h=(1-\Delta)^{-1}\operatorname{curl}h,\qquad
\mathcal T(h)=12\left\langle |B_h|^2,(8\kappa-\Delta)^{-1}|B_h|^2\right\rangle_{L^2}.
\tag{4}
$$
在固定 $d,\ell$，先令 $M\to\infty$ 再令 $N\to\infty$，(3) 趋于 $e^2\mathcal T(h)$。下面给出收敛的细节。

固定 $N$ 时先过环面极限。$f$ 为有限支撑，$A_f^{-1},G_f$ 是有正下界、有限作用距离的矩阵的逆，故对固定 $N$ 均指数衰减，常数可依赖 $N$。可取 $\Lambda_0$ 大于相应矩阵范数，用 $\Lambda_0^{-1}\sum_{j\ge0}(I-A_f/\Lambda_0)^j$ 及标量版本看出。故 (3) 收敛到全格的同一公式。

以 $\ell^p_\epsilon$ 表示带 $\epsilon^3$ 体积元的格点范数。令 $h^\epsilon$ 为 $\epsilon^{-3/2} L^{-1/2}\mathcal Q_N^*w$ 经星号写成的向量，面心按自身偏移。将每一分量在各采样点周围边长 $\epsilon$ 的小立方体上作常值延拓。[面平均到帐篷窗的换算](axis.md#有限个面上的下界)给 $h^\epsilon\to h$ 于 $L^2$。令 $B^\epsilon_l=u_l/\sqrt\epsilon$。它在 Fourier 侧等于 $h^\epsilon$ 乘
$$
\frac{i k_\epsilon(p)\times}{1+|k_\epsilon(p)|^2},
\qquad
(k_\epsilon(p))_j=\frac2\epsilon\sin(\epsilon p_j/2) .
$$
这里 $D_f^**^{-1}$ 是以 $i\epsilon k_\epsilon\times$ 为乘子的伴随旋度，值在横向子空间。因而 $B^\epsilon$ 的常值延拓趋于 $B_h$ 于 $L^4$。

为验证末句，用 $p\in[-\pi/\epsilon,\pi/\epsilon]^3$ 及各偏移的物理 Fourier 变换，每分量变换在区外补零。$L^2$ 收敛等价于这些变换在 $\mathbb R^3$ 上的 $L^2$ 收敛，先对 Schwartz 函数采样用 Riemann 和与 Parseval，再用等距性逼近。由 $|k_\epsilon(p)|\asymp |p|$，上述乘子给变换在带权 $(1+|p|^2)\,d^3p$ 的 $L^2$ 收敛，故也在 $L^{4/3}$ 收敛，因为 $(1+|p|^2)^{-1/2}\in L^4$。取任意 Fourier 紧支的 Schwartz 近似，细格上的采样变换在足够小格距时恰为其连续变换。离散逆 Fourier 的 Hausdorff–Young 界 $\ell^4_\epsilon\leftarrow L^{4/3}$ 常数与格距无关，由 $L^1$ 到上确界和 Parseval 插值得到。先逼近再送格距为零，即得所需的 $L^4$ 收敛。

相邻半格平移在此极限中无影响，故 $s/\epsilon\to2|B_h|^2$ 于 $L^2$。标量算子 $\epsilon^2 G_f$ 的乘子为 $(8\kappa+|k_\epsilon|^2)^{-1}$，一致有界且逐点收敛。于是
$$
\epsilon^3 s^\mathsf T G_f s
\longrightarrow 4\left\langle |B_h|^2,(8\kappa-\Delta)^{-1}|B_h|^2\right\rangle,\qquad
\epsilon^3\sum_l u_l^4=\epsilon^2\sum_i\|B^\epsilon_i\|_{\ell^4_\epsilon}^4\longrightarrow0 .
$$
这给出 (4) 中的常数及 (3) 的极限。

## 对真实聚点的推论

令 $Y=J/c_e$，$c_e=e/(2\pi)$。在[末层展开 (1)](expansion.md#命题)允许的粗面组上，
$$
\boxed{\begin{aligned}
\mathbb E Y(h_w)^2&=Q_{\rm P}(h_w,h_w)+O(E_0^2),\\
\kappa_4(Y(h_w))&=e^2\mathcal T(h_w)+O(E_0^3(1+\ell)^K).
\end{aligned}} \tag{5}
$$
这里 $Q_{\rm P}$ 为[质量一的 Proca 协方差](weak.md#参考高斯场的连续极限)。二阶用[二次型恒等式](hessian.md)，真实侧由[环面矩和测试逼近](source.md#极限和全阶界)逐次过极限。每个给定 $\ell$ 的可用相对位置集有限，以上常数一致。式 (5) 对任意固定有限个粗面也可按四槽极化再求和，误差乘相应的系数绝对和之积。这里 $e$ 是连续电荷，$E_0=e\sqrt d$，$Y$ 是去掉磁通单位因子的读数。
