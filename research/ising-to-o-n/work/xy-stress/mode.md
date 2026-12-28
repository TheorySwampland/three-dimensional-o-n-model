# 原生磁对的低频正号与能量滤波反号

**研究推导，待复核。** 取[常数定标](unit.md)的三维临界全格自由 XY 及 W。以下对原生单站自旋作 Fourier 变换，先取应力投影，再在相对位置上分频。与[过缝的多线频率表](frequency.md)所用的变量不同。

两种最短一圈的投影各自是一个可积函数在三维频环上的积分。在充分小的低频球内，除两张零镜以外被积函数处处严格为正。改沿第三轴作时间转移时，低横频上的结论取决于时间滤波。以 $P$ 记一步正转移，$P^t$ 给正号，$P^t(1-P)^2$ 在 $t|p|$ 充分小时给负号。后者扩大横频积分盘后又转正。下面给出这个转号的唯一尺度及滤波的原格含义。

## 一圈的全频积分

约定 $\mathbb T=(-\pi,\pi]$，以 $d\bar k=d^n k/(2\pi)^n$ 记 $\mathbb T^n$ 或 $\mathbb R^n$ 上的积分元。写 $k=(p,\omega)$，$p=(k_1,k_2)$。空间 Fourier 变换取 $e^{-i k\cdot x}$，正向不带常数。采用[两个极化](../xy-cft/stress/fixed.md#两个测试)，记
$$
     a_\tau=A_\tau:A_\tau,\qquad Q_\tau(k)=k^t A_\tau k,\qquad
     Q_\tau(p)=Q_\tau(p,0).
$$
下表的 $b_\tau$ 使 $\mu_\tau(p)=-b_\tau Q_\tau(p)(1+O(|p|^2))$，亦约定在零镜上两边均为零。

| $\tau$ | $X_\tau$ | $a_\tau$ | $Q_\tau(p)$ | $\mu_\tau(p)$ | $b_\tau$ |
| --- | --- | --- | --- | --- | --- |
| $D$ | $P_1-P_2$ | $2$ | $p_1^2-p_2^2$ | $\cos p_1-\cos p_2$ | $1/2$ |
| $F$ | $F_{12}$ | $1/2$ | $p_1p_2$ | $-2\sin p_1\sin p_2$ | $2$ |

用[有号 Gibbs 泛函](../xy-cft/stress/dual.md)及其[常数单位](unit.md)，令
$$
    \mathcal L_\tau=l_\tau\mathscr L_\tau,\qquad
    g_\tau(x)=\frac{A_\tau:\mathcal L_\tau(s_0\cdot s_x)}{a_\tau},
         \qquad W_\tau(k)=\mu_\tau(p)\widehat g_\tau(k).
$$
这里 $g_\tau$ 是一个标量，$g_\tau(0)=0$。$\widehat g_\tau$ 先按周期分布理解。令 $q=2\Delta\in(1,3/2)$，$z_R=z(1/R)$，$B$ 为[磁对的自旋二质量](../xy-cft/stress/shortleg.md)，置
$$
    c=\frac{16\pi B}{3\Delta},\qquad
    K_q=c(4-q)(6-q)\,2^{4-q}\pi^{3/2}
                  \frac{\Gamma((4-q)/2)}{\Gamma((q-1)/2)}>0 .
$$
则 $W_\tau\in L^1(\mathbb T^3)$，在穿孔频环光滑，并有
$$
 \boxed{\begin{aligned}
    L_{X_\tau}&=\int_{\mathbb T^3} W_\tau(k)\,d\bar k,\\
    W_\tau(k)&=(K_q b_\tau+o(1))\,
          \frac{Q_\tau(k)^2}{a_\tau |k|^8 z_{1/|k|}^2}
                                             \qquad (k\to0),\\
    \lim_{R\to\infty}\frac{z_R^2}{R}
       \int_{|k|<1/R} W_\tau(k)\,d\bar k
         &=\frac{K_q b_\tau}{15\pi^2(q-1)} .
 \end{aligned}}                                                     \tag{1}
$$
第二行的相对误差对所有非零方向因子一致，允许任意贴近零镜。第一行没有零频接触项。

### 分布在零频的取法

由[磁对系数逐阶差分 (1)](../xy-cft/stress/shortleg.md)及 $w_\tau(R)\to l_\tau$，在任意固定正距紧环上
$$
   \frac{z_R^2}{R^{3-|\alpha|}}\nabla^\alpha g_\tau(x)
       =\left.\frac c{a_\tau}\partial^\alpha
                    \big(|y|^{1-q} Q_\tau(y)\big)\right|_{y=x/R}+o(1).
                                                                    \tag{2}
$$
整数 $R$ 到实 $R$ 用[磁单位正则变化](../xy-cft/normalization.md#标度和指数)。取光滑径向二幂分割，记 $g_{\tau,l}$ 为 $|x|\asymp l$ 的一片，最内有限点并入第一片。对任意多指标 $\alpha$ 和非负整数 $N$，
$$
    |\partial^\alpha \widehat g_{\tau,l}(k)|
        \le C_{\alpha,N} l^{6+|\alpha|} z_l^{-2}(1+l|k|)^{-N}.
                                                                    \tag{3}
$$
这是先乘 $(-ix)^\alpha$，再在 $|k_j|\gtrsim |k|$ 处按第 $j$ 坐标作 $N$ 次格点分部求和，见[长波读数 (2)](wave.md#原格自旋)。从而各片在零点外可以逐阶相加。

对任意光滑周期测试 $\varphi$，取支在频胞内部且在零附近为一的径向截断 $\chi$。每片对 $\chi(k)\varphi(0)$ 的积分为零，因有一张反号镜。每片对 $\chi(k)\,k\cdot\nabla\varphi(0)$ 的积分也为零，因中心反演偶。以 $\langle\,,\,\rangle$ 表按 $d\bar k$ 的双线性配对，故
$$
   \langle\widehat g_\tau,\varphi\rangle
     =\int_{\mathbb T^3\setminus\{0\}}\widehat g_\tau(k)
       \big[\varphi(k)-\chi(k)\{\varphi(0)+k\cdot\nabla\varphi(0)\}\big]\,d\bar k.
                                                                    \tag{4}
$$
确实括号是 $O(|k|^2)$，由 (3) 每片绝对积分至多 $C_\varphi l/z_l^2$，按二幂可和，因为 $q>1$。这从原格系数本身确定分布延拓。换成 $\mu_\tau\varphi$ 时两个减项自动为零，且 (3) 直接给 $W_\tau$ 的 $L^1$ 可和性。

特别地，对所有整数 $t$，令
$$
  L_\tau(t)=\int_{\mathbb T^3} e^{it\omega}W_\tau(k)\,d\bar k.
$$
按前两坐标同时反号的对称性和 Fourier 反演，有
$$
 \begin{aligned}
      L_D(t)&=g_D(e_1+t e_3)-g_D(e_2+t e_3),\\
      L_F(t)&=g_F(e_1+e_2+t e_3)-g_F(e_1-e_2+t e_3).
 \end{aligned}                                                      \tag{5}
$$
原来的一圈在 $t=0$ 处正好给这两式。确实前后键平均或四个入射面的平均在 $\mathcal L_\tau$ 中只用平移不变性，且 $\mathcal L_\tau(X_\tau)=L_{X_\tau}A_\tau$。因此 $L_\tau(0)=L_{X_\tau}$，包括面元型的 $a_F=1/2$ 所给的因子。

### 低频球的方向

由 (2)–(3) 有
$$
  \frac{z_R^2}{R^6}\widehat g_\tau(k/R)
       \ \longrightarrow\ -\frac{K_q}{a_\tau}\,Q_\tau(k)|k|^{q-8}
       \quad\text{在 }C^\infty_{\rm loc}(\mathbb R^3\setminus\{0\}).
                                                                    \tag{6}
$$
事实上对缩放后变量作 $m$ 阶导数，每片的上盖为 $C(l/R)^{6+m}(z_R/z_l)^2(1+l|k|/R)^{-N}$。由正则变化的 Potter 界，两尾均可在正距紧环上一致删去。中段按 (2) 作 Riemann 和，故极限为 $(c/a_\tau)|x|^{1-q} Q_\tau(x)$ 的分布 Fourier 变换在零外的限制。先用 Gaussian 积分变换 $|x|^{1-q}$，得到 $2^{4-q}\pi^{3/2}\Gamma((4-q)/2)|k|^{q-4}/\Gamma((q-1)/2)$，再作用 $-A_\tau:\partial_k^2$。无迹性消去一项，余项就是 (6)。

在单位球面上，(6) 的误差对 $D$ 型关于 $k_1-k_2$ 和 $k_1+k_2$ 的零面分别为奇，对 $F$ 型关于 $k_1,k_2$ 的零面分别为奇。若一坐标靠零，用法向一阶导数，若两坐标都靠零，用两次积分及混合二阶导数。此时相应的小矩形都在固定正距环内，故误差是 $o(1)|Q_\tau(k)|$，参见[原位置的逐方向控制](../xy-cft/stress/sign.md)。取 $R$ 为频率模长的倒数，乘 $\mu_\tau$ 得 (1) 第二行。径向再用一次 Potter 界，在单位球上有可积上盖 $C|k|^{q-4-\epsilon}$，$0<\epsilon<q-1$。用总面积 $4\pi$ 的面元有 $\int_{S^2}Q_\tau(n)^2\,dS(n)=8\pi a_\tau/15$。这给 (1) 第三行。

## 固定横频和正转移

令 $p\ne0$ 为横频，$t\ge0$ 为整数时间，记
$$
  I_\tau(p,t)=\int_{\mathbb T}e^{it\omega} W_\tau(p,\omega)\,d\bar\omega,\qquad
  D_t^2 I_\tau(p,t)= I_\tau(p,t)-2I_\tau(p,t+1)+I_\tau(p,t+2).
$$
两者均为实数。对 $u\ge0$ 置
$$
         \nu=4-q/2,\qquad
         H(u)=\int_{\mathbb R}\cos(u v)(1+v^2)^{-\nu}\,d\bar v .
$$
在 $R\to\infty$、$t/R\to u$ 时，对二维 $y\ne0$ 有
$$
 \boxed{\begin{aligned}
   \frac{z_R^2}{R^3} I_\tau(y/R,t)
       &\ \longrightarrow\
           \frac{K_q b_\tau}{a_\tau} Q_\tau(\widehat y)^2
                        |y|^{q-3} H(u|y|),\\
   \frac{z_R^2}{R}D_t^2 I_\tau(y/R,t)
       &\ \longrightarrow\
           \frac{K_q b_\tau}{a_\tau} Q_\tau(\widehat y)^2
                        |y|^{q-1} H''(u|y|).
 \end{aligned}}                                                     \tag{7}
$$
在横向正距紧环和有界 $t/R$ 上一致，右边可直接取 $u=t/R$。离开零镜还可同除 $Q_\tau(\widehat y)^2$ 后保持一致。

证明时令 $\omega=v/R$。第二式比第一式多乘 $R^2(1-e^{iv/R})^2$，上盖 $v^2$，极限 $-v^2$。置 $s=(|y|^2+v^2)^{1/2}$，由 (1) 第二行、Potter 界及远离零频的光滑性有
$$
      \frac{z_R^2}{R^4}|W_\tau(y/R,v/R)|
         \le C_\epsilon Q_\tau(y)^2 s^{q-8}
                              \max(s^\epsilon,s^{-\epsilon}) .       \tag{8}
$$
这里 $|v|\le\pi R$，$y$ 在固定有界域内。频率模长离零有固定下界时，同样用两张镜面的奇性将 $\widehat g_\tau$ 提出一个 $Q_\tau(y/R)$ 因子。用 (6) 后将积分变量再除以 $|y|$，即得 (7)。对无界 $v$ 的尾，(8) 乘 $1+v^2$ 仍可在 $y$ 的有界域和整个 $v$ 轴上积分，原点只须 $\epsilon<q-1$。

由 Gaussian 积分
$$
      H(u)=\frac{1}{2\sqrt\pi\,\Gamma(\nu)}
           \int_0^\infty r^{\nu-3/2}e^{-r-u^2/(4r)}\,dr>0,
      \qquad H''(0)=-\int_{\mathbb R}v^2(1+v^2)^{-\nu}d\bar v<0 .
                                                                    \tag{9}
$$
故有 $u_0,\epsilon_0>0$，使 $0<|p|<\epsilon_0,\ 0\le t|p|\le u_0$ 且 $Q_\tau(p)\ne0$ 时，$I_\tau(p,t)>0$ 而 $D_t^2I_\tau(p,t)<0$。这是对原生磁对的应力投影取完全部期望后的严格反号。

### 正转移滤波的含义

说明为何可以在原格磁腿之间插入正算子 $P^t(1-P)^2$ 来读第二式。$P$ 是沿坐标时间的一步真空正转移，谱在 $[0,1]$。先对有限个 $x\in\mathbb Z^2$ 及时间作运算。令 $Y$ 为极化 $A=A_\tau$ 的一枚固定模板，$L_Y=1$，由[固定基准](unit.md)可取。令 $w=(-1,-1,-8)$，$I_w=1-2\widehat w\widehat w^t$，$h_A=A:(I_w A I_w)>0$。最后的正性由 $A e_3=0$ 和 $h_A\ge A:A-4|A\widehat w|^2$ 得到。写 $\mathcal G$ 为全立方群，$d_\tau$ 为相应表示的维数。按[矩阵元投影](../xy-cft/stress/moving.md#移动的磁点对)和[定标分离核](unit.md)，有
$$
 \begin{aligned}
   g_\tau(x+t e_3)
     &=\lim_{M\to\infty}\frac{|Mw|^6}{C_T h_A}
         \sum_{g\in\mathcal G}\chi_g\,
                   E[Y(Mw)\,s_0\cdot s_{g x+t g e_3}],\\
    \chi_g&=\frac{d_\tau}{|\mathcal G|\,a_\tau}(A:g A g^t).
 \end{aligned}                                                      \tag{10}
$$
若 $g e_3=e_j$，沿 $e_j$ 读时间，$Y(Mw)$ 在过去。对每个颜色，两磁乘子之间是 $P^t$。取前向二阶差分即换为 $P^t(1-P)^2$。

若 $g e_3=-e_j$，先把这组的所有插入平移 $t e_j$，使较早磁点的时刻仍为零。此时可在 (10) 的极限中把移后的 $Y$ 换回 $Y(Mw)$。给出该步所需的小量。记
$$
         B_j(x,t)=\sum_{g:\,g e_3=-e_j}\chi_g\,
                               s_{g x}\cdot s_{t e_j}.
$$
这是一枚固定内部单态，关于垂直 $e_j$ 的横截面内的一张镜为奇。确实先固定一份 $g_0 e_3=-e_j$，写 $g=g_0 h$，$h$ 固定 $e_3$。有 $h A h^t=\pm A$，故取第三轴原横面内使 $A$ 反号的镜，再用 $g_0$ 共轭即可。对 $F$ 可取坐标镜，对 $D$ 可取交换横向两轴的镜。

这给 $m_l(B_j(x,t))=O_{x,t}(l^{-2-\eta})$，某个 $\eta>0$。坐标镜直接用[原格镜奇增益 (2)](../xy-cft/oddgain/mirror.md#结论)。说明交换镜的版本。沿 $e_j$ 取距离 $l$ 的切向反射平方，用[固定块的一次折叠及两端接根](../xy-cft/mirror/fixed.md#两块只留一枚根)。交换镜仍是站镜，无边直接从一开侧通到另一开侧，闭半侧及开半侧各自连通，故同样可把两端各个允许奇偶表沿有限路径接到一枚 $U^1 V^2$。取根 $u$ 在交换镜的第一层，镜像为 $u'$。由该文的单根恒等式，反射平方的上盖为固定常数乘
$$
         K(2l e_j)-K(2l e_j+u-u'),\qquad
                   K(b)=E[\cos(2\theta_b-2\theta_0)] .
$$
按[真实谱锥](../ward/flux/cone.md#联合谱的下界)，一次切向对称差的乘子 $1-\cos((u-u')\cdot p)$ 在留一半热隙后至多付 $C/l^2$，故差至多 $C l^{-2} K(l e_j)$。由[二次球谐 (2)](../dimer-hit/cubic/angle.md#结论)及 $q>1$，平方根是 $O(l^{-1}z_l^{-2})=O(l^{-2-\eta})$。再用[单镜到六壁 (11)](../xy-cft/screen/crossbox.md#任意幂的传递)即可。以上路径和常数只在 $x,t$ 固定时使用。

另一方面 $m_l(Y(\,\cdot+t e_j)-Y)=O_t(l^{-4})$，由三次界及[整体格差 (5)](../xy-cft/copy/stress.md#格差与单镜的基本估计)和同一单镜传递得到。两端各在 $l\asymp M$ 的小盒先预测再[切盒](../xy-cft/screen/period.md)，(10) 中这次更换只付 $O_{x,t}(M^{-\eta})$。于是负轴组也能在固定的过去探针与相同的两份磁乘子下用 $P^t(1-P)^2$，仅交换两个磁点的时间次序。

最后，(5) 及所有横移版本给出 $I_\tau$ 的横向 Fourier 系数，故任一三角多项式横频测试都是上述有限和。要在一处非零横频或一只小开盘取符号，可先用非负 Fejér 核或非负光滑窗的 Fejér 逼近，按 (10) 先取远探针极限，再撤横向逼近。由可积性及非零处光滑性可取此极限。$P^t(1-P)^2$ 的乘子在 $P=e^{-E}$ 处为 $e^{-tE}(1-e^{-E})^2\ge0$。读数含远探针及立方投影，因而是混合矩阵元。这里没有把 $g_\tau$ 本身当作某个向量的正谱测度。

## 扩大横频盘时的唯一转号

对任意 $b>0$，取整数 $T\to\infty$。有
$$
 \boxed{\quad
       \lim_{T\to\infty} T z_T^2
            \int_{|p|<b/T}D_t^2 I_\tau(p,T)\,d\bar p
          =\frac{K_q b_\tau}{8\pi}\int_0^b r^q H''(r)\,dr .
 \quad}                                                             \tag{11}
$$
确实用 (7)–(8) 取 $R=t=T$，二维角积分为 $\int_{S^1}Q_\tau(n)^2\,dS(n)=\pi a_\tau/2$。两种极化在 (11) 中有相同的转号半径 $b_*(q)$。右侧对 $0<b<b_*(q)$ 严格负，对 $b>b_*(q)$ 严格正。

为证唯一性，对 (9) 的积分作二阶导数。$u>0$ 时，$H''(u)$ 的符号是 $2E_u X-1$ 的符号，其中 $X=u^2/(4r)$，概率密度在变量 $r$ 上正比于 $r^{\nu-5/2}e^{-r-u^2/(4r)}$。换成 $X=x$ 后密度正比于 $x^{1/2-\nu} e^{-x-u^2/(4x)}$。增加 $u$ 后新旧密度比关于 $x$ 严格递增，故 $E_u X$ 严格递增。由 (9) 在零点的严格负号和
$$
       \int_0^\infty r^q H''(r)\,dr
                =q(q-1)\int_0^\infty r^{q-2}H(r)\,dr>0
$$
知二阶导数恰转号一次，故 (11) 的积分也恰有一个正零点。分部积分在零端用 $q>1$，在无穷远用 (9) 的指数尾。

全横频的同一极限是
$$
        \lim_{T\to\infty} T z_T^2 D_t^2 L_\tau(T)
                         =2c b_\tau q(q-1)>0 .                      \tag{12}
$$
由 (5) 及 (2) 直接取差。$D$ 型用前两轴的中心二阶差之差除以二，$F$ 型用两轴中心一阶差的乘积乘二，再各取时间二阶差。作用在 $|y|^{1-q} Q_\tau(y)/a_\tau$ 上，前两轴的运算在正时间轴给 $2 b_\tau t^{1-q}$，再二次微分即得。也可核对 (11) 在 $b\to\infty$ 给同一常数，因为 (9) 给
$$
       \int_0^\infty r^{q-2} H(r)\,dr
               =\frac{2^{q-2}\Gamma((q-1)/2)}{\sqrt\pi\,\Gamma(\nu)}.
$$

因此，即使真空转移本身为正，原生磁对投影也不能按任意非负的能量与横频滤波分别取正号。另一方面，(1) 中三维低频球的正贡献按 $R/z_R^2$ 趋于零。对 $t=0$ 的一圈，尚须控制该球外的净积分，才可决定全频符号。
