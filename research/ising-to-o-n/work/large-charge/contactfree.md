# 从首个分离协方差出发的滑动界与平坦磁谱的相遇下界

以下先证明一条三维反射正性引理。它把块观测的长程衰减系数从单块方差降到**两个已分离块的协方差**。对双副本 XY 的局部荷二乘积，这一步可以去掉规模远大于目标量的零距离项。结合[界面奇偶条件](signcut.md)，可定量联系当前壳的荷二二点、累积荷二磁化率和同窗相遇的一阶矩。

## 去掉接触项

用[任意局部标量的滑动红外估计](../continuity/block.md)的假设。三维格点态平移混合、立方对称，对坐标整面、坐标半整面与面对角面反射正。实中心化平方可积观测 $U$ 支撑在 $[-d,d]^3$，在绕零点的带符号坐标置换下不变。取 $l=8(d+1)$，记 $U_x$ 为其平移。对于 $m\ge1$，
$$
 \boxed{\quad
 0\le c_m:=\mathbb E U_0 U_{lm e_1}
 \le C\frac{1+\log m}{m}\,c_1 .
 \quad}                                                              \tag{1}
$$
常数绝对。对于整数 $s\ge l$，左边的 $lm$ 也可换成 $s$，右边用 $m=\lfloor s/l\rfloor$。确实，跳过重叠层后，$s\mapsto\mathbb E U_0U_{se_1}$ 递减非负。可直接对支撑分离的轴向平移用反射正性，两个 Hankel 矩阵分别取间隔 $l$ 与 $l+1$，得到从 $l$ 开始的 $[0,1]$ 矩表示。

**证明。** 可设 $\mathbb E U^2>0$。取子格 $U_{lx}$ 的谱密度 $f$，用概率 Haar 测度，保留 $\int f=\mathbb E U^2$。由[跳过零层的条件谱](../continuity/block.md#跳过零层)，沿任一坐标 $t$、固定其余两频率 $q$，有
$$
 f(t,q)=f(\pi,q)+
 2(1+\cos t)\int_{[0,1)}
 \frac{1-u}{(1+u)(1-2u\cos t+u^2)}\,d\nu_q(u),                        \tag{2}
$$
这里已把切向边缘密度乘入 $\nu_q$，且 $\int\int u^{m-1}d\nu_q\,dq=c_m$。所以 $f$ 在每个变量 $x_i=\cos p_i$ 上分别递增且凸。轴外可用该文的连续代表。令 $a=\operatorname{ess\,inf} f$，$\bar f=\int f$。先证
$$
 \int(f-a)\le C c_1 .                                                 \tag{3}
$$
把 $p$ 的三个坐标逐个换成独立 Haar 副本，利用每个坐标的最小值在 $\pi$，得
$$
 \int |f-\bar f|\le
 2\sum_{i=1}^3\int[f(p)-f(p\text{ 的第 }i\text{ 坐标换成 }\pi)]\,dp
 \le12 c_1 .
$$
末步因 (2) 右边积分核对 $t$ 平均为 $2/(1+u)$，三方向由立方对称相同。

写 $B(x_1,x_2,x_3)=f(\arccos x_1,\arccos x_2,\arccos x_3)$。取 $x=-1+1/12$，$y=0$。在固定内点 $(x,x,x)$、$(y,y,y)$，单调性把各自与 $\bar f$ 的差控制在 $C\int|f-\bar f|$ 以内，因为逐坐标在它上方和下方的区域都有固定正 Haar 质量。另一方面，从 $(-1,-1,-1)$ 逐坐标换到 $(x,x,x)$，每次由凸性所得增量至多为
$$
 \frac{x+1}{y+1}\,[B(y,y,y)-a] .
$$
端点值可从内部单调趋近，角点的极限为 $a$。因此 $B(x,x,x)-a\le [B(y,y,y)-a]/4$，代入两处内点估计即得 (3)。

现在对 $f_0=f-a\ge0$ 重做[块标量频率界](../continuity/block.md#频率界)。减常数只动零位移 Fourier 系数，(2) 的非恒定项不动，$f_0(\pi,q)\ge0$。在面对角子格上密度为两原像的平均，也仅减去常数 $a$。因此该文的坐标单调性、$t^2 f_0(t,q)/(1+\cos t)$ 递增性与面对角比较全部保留。具体地，令 $F_0(t)=\lim_{\epsilon\downarrow0}f_0(t,\epsilon,\epsilon)$。在三个正频率之和小于 $\pi/2$ 时，面对角比较给 $F_0(p_1+p_2+p_3)\le4 f_0(p)$。故 $F_0(1)\le C\int f_0$，沿轴用上述修正比值及坐标单调性，得
$$
 0\le f_0(p)\le C c_1 |p|_\infty^{-2}.                               \tag{4}
$$
这里不需要把减过常数的密度实现为另一个格点模型。

对 $m\ge2$，(2) 的非恒定核在 $0\le t\le1/m$ 上至少为 $c(1-u)/((1-u)^2+t^2)$，其积分至少为 $c' u^{m-1}$。后者由 $\arctan(1/(m(1-u)))\gtrsim\min(1,1/(m(1-u)))$ 得到。故
$$
 c_m\le C\int_{|p_1|\le1/m} f_0(p)\,dp
 \le C c_1(1+\log m)/m .
$$
最后一步在另外两频率作二维壳求和，证毕。

## XY 的尺度与结论

取三维最近邻铁磁 XY，零场 $\beta=\beta_\chi$，自由边界。写 $z_x=e^{i\theta_x}$，
$$
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,
 \quad k(s)=K(se_1),\quad X_s=\sum_{Q_s}G,\quad Y_s=\sum_{Q_s}K ,
$$
$Q_s=[-s,s]^3\cap\mathbb Z^3$。用[同窗相遇量](shellcost.md)
$$
 M_s=\frac{\sum_{p\in Q_s}z_p}{\langle|\sum_{p\in Q_s}z_p|^2\rangle^{1/2}},
 \qquad P_s=\sum_{u\in Q_s}\langle M_s^2\bar z_u^2\rangle^2 .
$$
假设[轴向磁谱量](projectionlimit.md)在全列二进半径上 $S(2R)/S(R)\to1$。取[半空间预测](interfaceprediction.md#尺度与半空间)的无穷列半径 $R=2^j$，使 $w_i=2^{3i}k(2^i)$ 满足 $w_j\to\infty$、$w_i\le 2^{|i-j|/4}w_j$。置 $x=Re_1$，$b^2=k(2R)$，$a_R=X_R/|Q_R|$。该文给出
$$
 R^3 b^2\asymp w_j,\qquad k(d)\le C b^2(R/d)^{13/4}\quad(1\le d\le R).
                                                                         \tag{5}
$$
将证明沿这列充分大的半径，
$$
 \boxed{\qquad P_{32R}\,Y_R\ge c\,w_j^2 .\qquad}                     \tag{6}
$$
常数与 $R$ 无关。相比只从双荷二点上界三点，这里有从二点反推相遇量的下界。临界性和全列平坦用于选取这些尺度以及下文界面磁矩的极限。

## 界面条件二阶矩的波动

用两个独立副本，$q_v=\cos(2\theta_v)$，$Q_v^*=q_v+q'_v$。在对称自由盒 $[-N,N]^3$ 的第一坐标零面按[界面奇偶条件](signcut.md#两套角和界面正表示)给定记录 $\xi$，真空概率记为 $\nu_N$，右半条件平均为 $\mathbb E_\xi$。这里只需该文的两条性质。第一，$Q_v^*$ 只依赖折叠后的振幅，故在条件律下可直接相乘并用 Jensen。第二，对右侧的这些变量组成的任意实多项式 $D$，
$$
 \int (\mathbb E_\xi D)^2 d\nu_N=\mathbb E_{\Lambda_N}^{\otimes2}D\,\vartheta D,          \tag{7}
$$
$\vartheta$ 为零面反射。以下二范数记号默认先固定尺度，取 $\limsup_{N\to\infty}\|\cdot\|_{L^2(\nu_N)}$。右端可直接取自由极限。

先记一个四点估计。两个右侧点 $u,u+h$ 的距离 $d=|h|_\infty\ge1$，且它们到镜面均至少 $3d$ 时，
$$
 \left\|\mathbb E_\xi(Q_u^* Q_{u+h}^*)\right\|_2
 \le C k(\lfloor d/8\rfloor).                                        \tag{8}
$$
按 (7) 展开。两副本各含两枚 $q$ 时用位置单调性，含一枚的副本均值为零。四枚在同一副本时，展开成指数。若右侧异号，用[两盒反射估计 (11)](pointmirror.md#两盒各自只付轴向点值)，包括将镜像端符号对调时用反射 Cauchy–Schwarz。若右侧同号，则左侧同号且相反。此项至多为相应的右侧异号、左侧镜像共轭项。事实上写 $\theta_v=\alpha_v+\gamma_v,\ \theta_{\vartheta v}=\alpha_v-\gamma_v$，异号项减同号项是
$$
 2\langle\sin(4\gamma_u)\sin(4\gamma_{u+h})\rangle\ge0 .
$$
按[任意荷的同侧反射](../infrared/reflection.md#折叠)逐边展开，$\alpha$ 积分非负，$\gamma$ 积分由该文式 (3) 取两荷均为四即得非负性。有限图可取关于相应面反射对称的自由穷竭。因而 (8) 对任意方向的 $h$ 都成立。

令 $\mathcal C$ 为带符号坐标置换群，构造以 $u$ 为锚点的立方标量
$$
 D_h(u)=|\mathcal C|^{-1}\sum_{\pi\in\mathcal C}
       [Q_u^* Q_{u+\pi h}^* - K(h)] .
$$
这在无限双副本态中居中。该态混合且反射正，见[临界自由态](../infrared/scale.md)及[两窗混合估计](../continuity/window.md)，独立乘积保留这些性质。取 $l=8(d+1)$，在距两锚点各 $l/2$ 的中面作反射。由 (8) 与三角不等式，
$$
 \mathbb E D_h(0)D_h(l e_1)\le C k(\lfloor d/8\rfloor)^2 .
$$
结合 (1)、(7)，对 $u_1\in[R/2,2R]$、$1\le d\le R/32$，
$$
 \|\mathbb E_\xi D_h(u)\|_2
 \le C k(\lfloor d/8\rfloor)
          \left(\frac dR\log\frac{eR}d\right)^{1/2}.                 \tag{9}
$$
在这里使用 (1) 的非整倍间距版本，实际锚点间隔为 $2u_1$。对 $d=0$ 的居中式直接用有界性。

取固定充分小的 $0<\delta<1/128$，在 $x+Q_{\lfloor\delta R\rfloor}$ 内取一个非负光滑窗的格点权 $p_u$，总和为一，满足 $p_u\le C_\delta R^{-3}$、$|p_{u+h}-p_u|\le C_\delta d R^{-4}$。写
$$
 A=\sum_u p_u Q_u^*,\quad
 \bar t=b^{-1}\mathbb E_\xi A,\qquad t=b^{-1}\mathbb E_\xi Q_x^* .
$$
由 (7)、$K(v)\ge k(|v|_1)$ 和 $k$ 轴向递减凸，(5) 给出
$$
 \|t-\bar t\|_2\le C\sqrt\delta .                                   \tag{10}
$$
具体地，对各点 $u$，差的范数平方乘 $b^2$ 是 $k(2R)+k(2u_1)-2K(x-\vartheta u)$，由 $[R,3R]$ 内的差商上界 $C k(\lfloor R/2\rfloor)/R$ 得到。

关键的均方估计为
$$
 \left\|\mathbb E_\xi A^2-\mathbb E^{\otimes2}A^2\right\|_2\le C_\delta b^2,
 \qquad \mathbb E^{\otimes2} A^2\le C_\delta Y_R/R^3 .                \tag{11}
$$
第二式的普通平均直接用 $\mathbb E Q_u^*Q_v^*=K(u-v)$。对第一式，展开为 $p_u p_{u+h}$ 加权的条件居中乘积，位移取到 $2\delta R$。把 $p_{u+h}$ 换成 $p_u$ 后，在每个完整的位移壳上可对 $h$ 作群平均，因而能用 (9)。替换误差用 (8) 与权的 Lipschitz 界。故左侧至多
$$
 C_\delta R^{-3}\left[1+
 \sum_{1\le d\le 2\delta R}d^2 k(\lfloor d/8\rfloor)
 \left(\sqrt{(d/R)\log(eR/d)}+d/R\right)\right].
$$
按 (5) 及 $k(0)=1$，含 $k$ 的项可用 $C b^2(R/d)^{13/4}$ 替代。每个二进壳相对于 $b^2$ 的贡献至多为
$C_\delta (d/R)^{1/4}\sqrt{\log(eR/d)}$，可和。零距离项由 $R^3 b^2\asymp w_j\to\infty$ 控制。这证明 (11)。必须在波动中扣除普通平均，因为 $Y_R/(R^3 b^2)$ 可能很大。

## 从条件上界到相遇下界

沿用[界面磁多项式](signcut.md#任意磁多项式乘以-u-后与真空的重叠)中的 Walsh 向量 $Z,T=Zt,U$ 与乘法算子 $\mathcal M$。取一个固定非负非零光滑 $f$ 支于平面单位方块，以
$$
 M=\sum_{p\in\mathbb Z^2}\frac{f(p/R)}{R^2\sqrt{a_R}}z_{(0,p)},
 \quad P=|M'|^2-|M|^2,\quad
 H=\frac{\mathcal M_P U}{Z}\ \ (Z>0)
$$
定义 $H$，其余处置零。由 $d\nu_N=Z^2d\lambda$ 和 $T=0$ 在 $Z=0$ 处成立，
$$
 \int tH\,d\nu_N=\langle T,\mathcal M_P U\rangle_\lambda,\qquad
 \int H^2\,d\nu_N\le \|\mathcal M_P U\|_{L^2(\lambda)}^2 .
$$
[界面磁矩公式 (6)](signcut.md#确定逃向小概率集合的比例)给沿所选半径
$$
 \liminf_R\liminf_N \int tH\,d\nu_N>0,\qquad
 \limsup_R\limsup_N\int H^2\,d\nu_N<\infty .                           \tag{12}
$$
确实在任意子列再取磁矩收敛子列，首个极限为该文记号中的 $v\rho>0$，因为两个独立标准指数变量之差的平方均值为二。次式对应固定多项式的有限矩。

另记 $\eta_R=\limsup_N\int |H|d\nu_N$。该文式 (4) 的取绝对值步骤在此只涉及二次多项式。写 $M=X+iY$，则
$$
 P=(X'-X)(X'+X)-(Y-Y')(Y+Y'),\qquad
 P_*=(X'-X)(X'+X)+(Y-Y')(Y+Y')=\operatorname{Re}((M')^2-M^2).
$$
由 $U\ge0$ 和这四个基本量的 Walsh 乘法逐项非负，$\int Z|\mathcal M_P U|d\lambda\le\langle Z,\mathcal M_{P_*} U\rangle_\lambda$。两物理副本独立，含单个 $q$ 的非零项只能有同一副本的两枚普通端与之配平。于是
$$
 \eta_R\le b^{-1}\langle z_x^2\bar M^2\rangle\le \frac{C}{a_R b}\sup_{|p|_\infty,|s|_\infty\le R}
       \langle z_x^2\bar z_{(0,p)}\bar z_{(0,s)}\rangle
 \le C\sqrt{P_{32R}/w_j}.                                             \tag{13}
$$
最后用[同窗三点比较 (4)](shellcost.md#把固定端的访问换成同窗访问)及 (5)。[平坦磁谱的三点消失](projectionlimit.md)还给 $\eta_R\to0$。

固定 (10) 中的 $\delta$ 充分小，由 (12) 和 Cauchy–Schwarz，换成 $\bar t$ 后 (12) 首个下界仍为正。由条件 Jensen 和 (11)，有
$$
 |\bar t|^2\le C_\delta Y_R/w_j + |B|,\quad
 B=b^{-2}(\mathbb E_\xi A^2-\mathbb E^{\otimes2} A^2),\quad
 \limsup_N\|B\|_{L^2(\nu_N)}\le C_\delta .
$$
故由 Hölder 及 $\|H\|_{4/3}\le\|H\|_1^{1/2}\|H\|_2^{1/2}$，
$$
 0<c\le\limsup_N\int |\bar t H|\,d\nu_N
 \le C_\delta\sqrt{Y_R/w_j}\,\eta_R+C_\delta\sqrt{\eta_R}.
$$
对充分大的所选半径吸收末项，再用 (13) 即得 (6)。

这里无条件的反射估计 (1) 只用标量块的分离二点。应用于真实 XY 的 (6) 是对平坦分支的必要条件。它仍允许 $w_j/Y_R\to0$ 且 $P_{32R}/w_j\to0$，没有给出所需的一致相遇概率，也尚未排除高斯极限。
