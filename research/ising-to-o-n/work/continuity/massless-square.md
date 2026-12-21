# 从正向指数矩返回严格零场

固定三维最近邻单位球面铁磁模型、有限整数 $N\ge2$，在所取逆温度有正的最大磁化 $m$。用[齐次全尺度极限](crossover.md)的记号，$\nu_0$ 是磁化为 $me$ 的平移遍历态，$\nu_h$ 是正场 $he$ 的平移不变态，$M(0)=m$。沿任意实尺度 $R\to\infty$ 取
$$
        h_R\ge0,\qquad R^2h_R\longrightarrow a\in[0,\infty).
$$
本页特别允许 $h_R\equiv0$。记 $X=e\cdot s$，$Y$ 为其余 $N-1$ 个正交坐标，$\lambda=A/m$，$A$ 为单个横向牛顿核系数。在 $\nu_{h_R}$ 下写
$$
 \begin{aligned}
 Z_R(f)&=R^{-2}\sum_i f(i/R)(X_i-M(h_R)),\\
 \Phi_R(g)&=R^{-5/2}\sum_i g(i/R)\cdot Y_i,\qquad
 C_a=A(-\Delta+\lambda a)^{-1}.
 \end{aligned}
$$
极限横向场 $\Phi$ 的各分量独立同律，为协方差 $C_a$ 的中心高斯场。用[二重积分](next-square.md#一wick-平方的定义)定义
$$
                 Q_a(f)=-\frac1{2m}\sum_{\alpha=1}^{N-1}
                                             :\!(\Phi^\alpha)^2\!:(f).
$$
$a=0$ 时也可用此定义。对紧支测试，牛顿核在有界盒的平方可积，对 Schwartz 测试再分 $|x-y|\le1$ 和其补集即可。以下为研究证明，待复核。

## 结论

先固定任一非负、非零的有界紧支 Riemann 可积函数 $f$，非零按几乎处处的意义。若 $Z_R(f)$ 沿给定序列紧，则对每个 $t>0$ 有
$$
                     \sup_R\mathbb E e^{tZ_R(f)}<\infty .
                                                                    \tag{1}
$$
对 $Z_R(f)$ 的任一分布聚点，在与 $f\,dx$ 支持上的横向场一起取极限时，有
$$
                     Z(f)=Q_a(f)+U(f),\qquad U(f)\ \text{独立于该横向场}.
                                                                    \tag{2}
$$
此处横向场具体指 $\Phi(fg)$ 生成的 $\sigma$ 域，$g$ 取光滑测试。$Q_a(f)$ 可由这些测试恢复。$U(f)$ 可积且 $\mathbb E U(f)\ge0$。所以边缘律非高斯。若对所有非负紧支测试均有此紧性，整个余项族独立于全部横向场。这里只需对有限组取极限，含有符号测试时取正负部分。

不需要紧性假设就有
$$
  \boxed{\quad
   \liminf_R\log\mathbb E e^{Z_R(f)}
       \ \ge\ -\frac{N-1}2\log\det{}_2(I+\sqrt f\,C_a\sqrt f/m).
     \quad}                                                        \tag{3}
$$
$\log\det{}_2(I+H)=\sum_j[\log(1+\eta_j)-\eta_j]$，其中 $\eta_j$ 是非负 Hilbert–Schmidt 算子 $H$ 的特征值。还有 $\liminf_R\operatorname{Var}Z_R(f)\ge\operatorname{Var}Q_a(f)$。

记 $p(h)$ 为每点压强，$d=(N-1)\lambda^{3/2}/(16\pi)$。在给定序列上置
$$
     q_R(t)=R^3\left[p(h_R+t/R^2)-p(h_R)-tM(h_R)/R^2\right],\qquad
     q_a(t)=\frac{4d}3\left[(a+t)^{3/2}-a^{3/2}
                                       -\frac32\sqrt a\,t\right].
$$
每个固定 $t>0$ 有 $\liminf q_R(t)\ge q_a(t)$。而且

* 只要对某个 $t_0>0$ 有 $\sup_R q_R(t_0)<\infty$，则 $Z_R$ 在强 Schwartz 对偶紧，(2) 对整个场成立。
* 只要对某个 $t_0>0$ 有 $q_R(t_0)\to q_a(t_0)$，就有全列联合收敛
$$
             \boxed{\qquad (Z_R,\Phi_R)\Longrightarrow(Q_a,\Phi)
                        \quad\text{于强 Schwartz 对偶}.\qquad}       \tag{4}
$$

例如严格零场时，若 $M(h)-m=O(\sqrt h)$，则全部尺度紧。若 $M(h)-m\sim2d\sqrt h$，则 (4) 对所有上述 $h_R$ 成立。本页不给出所需的磁化增量上界，也不从 (4) 直接推断纵向的各阶矩收敛。

## 一　有界变量的半平面估计

设 $V$ 是任意有界中心实变量，$L(z)=\mathbb E e^{zV}$ 在 $\operatorname{Re}z>0$ 无零点。取在正轴实的对数，则
$$
                    \operatorname{Re}\frac{\log L(z)}{z^2}\ge0
                    \qquad(\operatorname{Re}z>0).                    \tag{5}
$$
事实上令 $b\ge\|V\|_\infty$，$H(z)=b z-\log L(z)$ 实部非负。在右半平面作 Herglotz 表示，对称性 $H(\bar z)=\overline{H(z)}$ 消去虚常数并将边界测度对称化，给
$$
   H(z)=\gamma z+\int_{[0,\infty)}\frac z{z^2+u^2}\,\sigma(du),
            \qquad \gamma\ge0,\quad
                 \int(1+u^2)^{-1}\,\sigma(du)<\infty .
$$
在正轴令 $z\downarrow0$，$H(z)/z\to b$，故 $\gamma+\int u^{-2}\sigma(du)=b$。相减即得
$$
        \frac{\log L(z)}{z^2}
                  =\int_{(0,\infty)}\frac z{z^2+u^2}
                                             \frac{\sigma(du)}{u^2}.
$$
被积核是 $1/(z\pm\mathrm i u)$ 的均值。因此正轴上 $\log L(x)/x^3$ 不增。

若一族这样的 $V$ 紧，即使上界 $b$ 随变量变化，也有 $\sup\log L(x)<\infty$ 对每个固定 $x>0$ 成立。由紧性，存在公共 $\delta>0$ 使 $|L(\mathrm i s)-1|\le1/2$ 对 $|s|\le2\delta$ 成立。对数沿此段与原点附近的分支一致。令 $F=\log L(z)/z^2$，$G=(F-1)/(F+1)$。则 $|G|\le1$，而在 $\delta\le s\le2\delta$ 上 $|F(\mathrm i s)|\le C_\delta$，故
$$
     1-\operatorname{Re}G(\mathrm i s)
       =2\frac{1+\operatorname{Re}F(\mathrm i s)}{|1+F(\mathrm i s)|^2}
                \ge c_\delta>0 .
$$
对有界调和函数 $1-\operatorname{Re}G$ 用 Poisson 公式，$1-G(x)$ 有统一正下界，即得所需上界。反向只需一个 $x>0$ 上统一控制 $L(x)$，因 $\mathbb E|V|=2\mathbb E V_+\le 2L(x)/x$。

用于 $V=Z_R(f)$ 时，每个固定 $R$ 变量有界。[球面锥管](cone-source.md)和 Hurwitz 给出无零点。确实先用齐次正场的偶周期近似，零场时取正场趋零以选出[指定磁化态](face.md)。中心化不改零点。这证明 (1)。

## 二　正向局部倾斜

固定 (1) 中的紧列，取聚点 $(Z(f),\Phi)$，用 $e^{t Z_R(f)}$ 归一化倾斜，$t\ge0$。由 (1) 及[横向的各阶矩收敛](crossover.md)，对每个固定 $t$，有限个横向测试的各阶矩都传至以 $e^{t Z(f)}$ 倾斜的聚点。需要时可同时取紧支、有界 Riemann 可积的横向测试，用 $C/(1+|i-j|)$ 二点界和[周期位移的次高斯界](weak-profile.md#二紧支扰动后仍取最大长度)逼近。后者对一般有限表可先减掉大周期盒上的均值再穷竭，或对固定 $\nu_h$ 在无限格减去同总量的大盒均值表，利用遍历性和三维格林核能量趋零。故这些测试在任何固定盒内有按格胞 $L^2$ 范数控制的统一全部矩。记倾斜后期望为 $\mathbb E_{R,t}$，极限为 $\mathbb E_t$。

在实 Hilbert 空间 $\mathcal H=L^2(f\,dx)$ 读给定一根横轴 $Y^1$ 的协方差，
$$
      (g,T(t)k)_{\mathcal H}
           =\mathbb E_t\,\Phi^1(fg)\Phi^1(fk),\qquad
         T(0)g=C_a(fg)\quad(f\,dx\text{ 几乎处处}).
$$
在任意有界 $t$ 区间用 (1) 及高斯四阶矩，双线性型一致有界。在 $t\downarrow0$ 甚至有算子范数连续，由
$\|e^{tZ(f)}/\mathbb E e^{tZ(f)}-1\|_2\to0$ 及同一四阶矩界即可。

下文证明 $t>0$ 时这个横向场在倾斜下仍是高斯，且
$$
              T'(t)=-T(t)^2/m,\qquad
              T(t)=T(0)(I+tT(0)/m)^{-1}.                             \tag{6}
$$
核心是把[长度微分](weak-profile.md#三对长度约束求导)只用在 $f$ 的支撑上。外面不必有正场下界。

### 只在源所在区域微分

取 $t$ 在正紧区间，$g$ 为实紧支光滑测试，记 $f_i=f(i/R)$，$g_i=g(i/R)$。在纵向倾斜上再加 $wR^{-2}\sum f_i g_i Y_i^1$。配分比的对数除以 $R$ 在实 $w=0$ 附近对两个参数一致解析有界。确实只需 $\operatorname{Re}t>|\operatorname{Im}w|\|g\|_\infty$，用第一节的穷竭和实部上界，同[虚源证明](next-square.md#二纵向虚源)。同样允许多个 $w$ 及一致有界的 $g_i$ 表。因此倾斜后的横向测试 $\Phi_R(fg)$ 的 $q$ 阶累积量为 $O(R^{1-q/2})$，$q\ge3$ 时趋零，得所称高斯性。

在实 $w$ 写均值为 $x_i(w)e+y_i(w)e_1$，$e_1$ 指横轴。对任一点 $i$，
$$
   x_i(w)\ge0,\qquad
      R^{-2}\sum_j f_j\|\operatorname{Cov}_{R,t,w}(s_i,s_j)\|_{\rm op}
                                                   \le 1/t .          \tag{7}
$$
在有限正背景直接用[标记路和末腿](probe-field.md#一只留一个方向的两端比较)读纵向分量，然后取极限，适用于 $N=2$。故 $|y_i(w)|\le |w|\|g\|_\infty/t$。上面的多参数解析界用多加的 $R^{-2} f_i$ 倍任意有界表作一次导数，得均值各阶 $w$ 导数在 $R^{-3}\sum f_i|\cdot|$ 下统一有界。

对固定实 $w$，在此加权范数内
$$
                 \sqrt{x_i(w)^2+y_i(w)^2}\longrightarrow m.          \tag{8}
$$
说明[块平均估计 (4)–(5)](weak-profile.md#二紧支扰动后仍取最大长度)的局部化。相对于 $\nu_{h_R}$，改动的熵为 $O(R)$，故均值的格点梯度平方和 $O(R)$，且对固定有界物理盒 $B$ 和格点移动平均 $A_l$，有
$$
    \mathbb E_{R,t,w}\|(A_k-A_l)s\|_{L^2(B)}^2
                      \le C_B(1/k+l^2/R^2),\qquad 1\le k\le l\le R .
$$
这两步只用齐次参考态的梯度次高斯界，允许 $h_R=0$。再取任一有界开盒，其闭包在一个 $f\ge\eta>0$ 的开盒内。对 $R^{2/3}\ll l\ll R$，在小盒中由 (7) 得 $A_l s$ 的方差至多 $C R^2/(t\eta l^3)$，其均值由梯度界在 $L^2$ 逼近单点均值。小盒内均匀移根的任意局部聚点是零场平移不变 Gibbs 态，因场一致趋零。其遍历分量有[相同磁化长度](sphere.md)。先对固定 $k$ 取极限再送 $k\to\infty$，即得小盒上的结论。所有 $f>0$ 的连续点都在这样的盒内。用有限个有理盒覆盖至剩余 $f\,dx$ 质量任意小，剩余格点质量同样小，因 $f$ Riemann 可积。即得 (8)。在同样小盒内固定 $w$ 时均值由梯度界强 $L^2$ 相对紧。

### 识别导数

取 $w$ 足够小。由 (7)–(8)，在加权 $L^1$ 内 $x_i(w)-\sqrt{m^2-y_i(w)^2}\to0$。按上述解析界先固定 $w$ 再令 $w\to0$，
$$
       R^{-3}\sum_i f_i\left|x_i''(0)+y_i'(0)^2/m\right|\to0 .
$$
具体地，$2(x(w)-x(0))/w^2$ 与 $x''(0)$ 在该范数下至多差 $O(|w|)$，$y(w)/w$ 与 $y'(0)$ 同样且二者一致有界。又 $y'(0)$ 在上述每个小盒内强 $L^2$ 相对紧，由固定 $w$ 时 $y(w)/w$ 的紧性及同一误差界。对它与光滑 $k$ 的加权配对取极限正是 $(k,T(t)g)_{\mathcal H}$。所以
$$
             R^{-3}\sum_i f_i y_i'(0)^2\longrightarrow
                                               \|T(t)g\|_{\mathcal H}^2 .
$$
在此用小盒内的强收敛和权表的小格几乎处处收敛，再用一致有界性处理小盒以外的任意小质量。另一方面 $R^{-3}\sum f_i x_i''(0)$ 是 $\mathbb E_{R,t}\Phi_R^1(fg)^2$ 对 $t$ 的导数，由交换配分比的三次微分得到。正紧区间上可传导数，由解析一致有界和已知的实轴收敛，或用 (1) 直接微分。由极化和稠密性得 (6) 的微分式。右端在有界算子球上 Lipschitz，按配对积分再取上确界得范数唯一性，初值在零处连续，故 (6) 成立。

## 三　独立项

在 $\mathcal H$ 中，$T(0)$ 由乘 $\sqrt f$ 等距等价于 $\sqrt f C_a\sqrt f$ 在 $\{f>0\}$ 上的限制，值域稠密。取其特征基，记非零特征值为 $\tau_j$。相应的 $\Phi^\alpha(fg_j)$ 是 $\sqrt{\tau_j}\xi_{\alpha j}$，$\xi$ 为独立标准实高斯变量。则
$$
        Q_a(f)=-\frac1{2m}\sum_{\alpha,j}\tau_j(\xi_{\alpha j}^2-1)
                                                           \quad(L^2).
$$
这与局部光滑平滑的定义一致，二者在每对一次测试上的配对相同且都在第二齐次混沌。由 (6)，$e^{tZ(f)}$ 和 $e^{t Q_a(f)}$ 经各自归一化后给上述全部横向读数完全相同的律。对后者用一维高斯积分，非负 $t$ 时有
$$
        \log\mathbb E e^{t Q_a(f)}
             =-\tfrac{N-1}2\log\det{}_2(I+tT(0)/m).
$$
有限谱截断的指数矩在任意正参数一致有界，故可传极限。于是给定该横向场，
$$
         \mathbb E[e^{t(Z(f)-Q_a(f))}\mid\Phi|_f]
                           =\mathbb E e^{tZ(f)}/\mathbb E e^{t Q_a(f)}.
$$
正半轴的 Laplace 变换唯一确定分布，可在任一内点倾斜后用 Fourier 唯一性。故有 (2)。纵向正部一致可积，负部用 Fatou 得 $\mathbb E Z(f)\ge0$ 且有限，故 $\mathbb E U(f)\ge0$。非高斯性由一个非零特征方向的负平方项独立于其余项，某个负指数矩必无限。

对有限组非负 $f_j$，对每个严格正线性组合使用上述论证，生成的横向域总是 $\{\sum f_j>0\}$ 上同一个域。确实有界函数的 $L^2$ 逼近及截去 $f$ 很小部分可读出这个集合上任一 $L^2$ 测试。多元 Laplace 唯一性给出独立性。若还需要其它横向测试，把支撑它们的一个较大盒的指示函数也列入纵向测试即可，此处需要该盒的紧性。

对 (3) 若左边有限，沿达到下极限的列用第一节反向推出紧性。再用 (1)、(2) 和 Jensen 得所需界。对方差同样先取有界子列，以二阶矩有界得到极限均值为零，最后用下半连续性及独立性。

## 四　每点压强与大盒

由[正场纵向下界](next-square.md#三齐次场的下界)，$M'(s)\ge(d-o(1))/\sqrt s$。积分两次，即得对每个 $t>0$ 有
$$
           \liminf_R q_R(t)\ \ge\
               d\int_0^t\frac{t-u}{\sqrt{a+u}}\,du=q_a(t).
$$
由第一节，$q_R(t)/t^3$ 对 $t>0$ 不增。确实在齐次正场有限周期上取中心化总自旋的一维 Laplace 变换，应用 (5) 后除以体积，送周期趋于无穷。$h_R=0$ 时先从正场送至零。又 $q_R$ 凸，$q_R(0)=0$，故一点有界给出 $q_R(t)\le C(t+t^3)$，常数与 $R$ 无关。

对非负有限支撑表 $v_i$，反射正给
$$
       0\le\log\mathbb E_{\nu_{h_R}}
           \exp\left(R^{-2}\sum_i v_i(X_i-M(h_R))\right)
                         \le R^{-3}\sum_i q_R(v_i).                  \tag{9}
$$
为说明右界，在正场、二幂边长周期上将每点的正因子除以该因子铺满周期后的期望的体积次方根。对这些归一化因子的任意排布取乘积期望最大者。按半整面反射 Cauchy，两半各自镜像铺满也都最大。选任一点，从单点开始把相同因子的长方体逐方向倍增，每次所保留的半周期包含旧长方体，直至全环面铺满。此时期望为一。还原因子，取极限及必要的正场选态即得 (9)。

若 $q_R(t_0)$ 一致有界，则 (9) 在任意正倍数的有界紧支测试上一致有界。由第一节和正负拆分，$Z_R$ 在实 Schwartz 测试上有统一的一阶绝对矩连续半范数界。例如将 $f$ 除以 $\sup_x (1+|x|)^5|f(x)|$，两部分在 (9) 右端均有常数界。Hermite 基上取足够大的负幂权，坐标绝对值的加权和期望有界，这些加权 $\ell^1$ 球紧嵌入更负阶的 Hilbert 空间，给出所称强对偶紧性。紧支测试的逼近还允许连同任意可数个固定有界紧支 Riemann 可积窗一起取子列。

### 高斯平方的单位体积读数

对立方盒 $B$，置 $Q_a(B)=Q_a(\mathbf1_B)$。下式也适用于 $a=0$，
$$
               \lim_{B\uparrow\mathbb R^3}
                 |B|^{-1}\log\mathbb E e^{tQ_a(B)}=q_a(t).
                                                                    \tag{10}
$$
只要求盒边长趋于无穷。事实上令 $G=C_a/m$，$G_B$ 为限制在盒内的积分算子。由第三节，对数为
$$
      \frac{N-1}2\operatorname{Tr}\big[tG_B-\log(I+tG_B)\big].
$$
先只保留乘子 $\lambda/(|p|^2+\lambda a)$ 的光滑紧支频率截断，消去低频 $|p|\le\delta$ 和高频 $|p|\ge K$，在 $2\delta\le |p|\le K/2$ 原样保留，其余处乘 $[0,1]$ 中的数。固定截断时算子范数有界，连续函数 $(t x-\log(1+t x))/x^2$ 可在相应谱区间一致多项式逼近，误差由单位体积的二次迹控制。对每次幂 $n\ge2$，迹积分以首点锚定，其余用相对位移，除体积后交盒比例趋于一，Schwartz 核给可积支配。故单位体积极限即相应乘子函数对 $dp/(2\pi)^3$ 的积分。

低频余项是正算子，迹至多 $C|B|\delta$，因谱密度在零点可积。函数 $t x-\log(1+t x)$ 的斜率在 $[0,t]$ 内，故用有序特征值或有限秩压缩可付出 $Ct|B|\delta$ 的误差。对高频余项，Hilbert–Schmidt 范数至多 $C(|B|/K)^{1/2}$，剩余去低频部分的同一范数至多 $C(|B|/\delta)^{1/2}$，用斜率至多 $t^2x$ 及迹 Cauchy 即可先送 $K\to\infty$。具体可在有限秩压缩上沿正算子线段积分迹导数，再用平方可和的特征值取极限。最后送 $\delta\downarrow0$。所得积分对 $t>0$ 的二阶导为
$$
        \frac{N-1}2\int
            \frac{\lambda^2}{(|p|^2+\lambda(a+t))^2}
                                   \frac{dp}{(2\pi)^3}
            =\frac d{\sqrt{a+t}} .
$$
亦可先对每个频率将二阶导从零积分两次，再用 Tonelli。即得 (10)。

### 取等消去余项

设 $q_R(t_0)\to q_a(t_0)$。固定半开立方盒 $B$，同时取其任意有限次向相邻位置倍增及平移所用的可数盒族和 $\Phi$ 的联合聚点。记 $U(B)=Z(\mathbf1_B)-Q_a(B)$。这些盒上 $U$ 可加、平移同律，且对于两个跨面镜像的相邻相等长方体 $B_1,B_2$，有
$$
       \mathbb E e^{t_0 U(B_1\cup B_2)}
                  \ge\big(\mathbb E e^{t_0 U(B_1)}\big)^2 .            \tag{11}
$$
说明反射在极限中的含义。格盒作有界格步的平移或舍入，只改变有限个厚度有界的面条带。每条带对 $Z_R$ 的贡献方差为 $O(R^{-1})$，由 $|L_{h_R}(x)|\le C/(1+|x|)$ 及每点在带内的行和 $O(R)$。因此对给定镜面对可选恰好互为半整面反射的格盒。横向取盒内部光滑测试及其镜像，反射正性对这些和纵向盒读数的有界连续函数传至极限。$Q_a(B_i)$ 可由盒内部横向读数均方逼近，先取稍小盒再平滑，故同样可用于有界连续测试。对 $\min(e^{t_0 U},n)$ 用反射正性减去均值，再送 $n\to\infty$ 即得 (11)。可积性来自第三节的独立性和 (9)。

把三方向都倍增 $j$ 次所得盒记为 $B_j$。由 (11)、(2) 及 (9)，
$$
   0\le |B|^{-1}\log\mathbb E e^{t_0U(B)}
       \le |B_j|^{-1}\log\mathbb E e^{t_0U(B_j)}
       \le q_a(t_0)-|B_j|^{-1}\log\mathbb E e^{t_0Q_a(B_j)} .
$$
第一处用 $\mathbb E U(B)\ge0$。令 $j\to\infty$ 用 (10)，由 Jensen 的严格性 $U(B)=0$ 几乎处处。取可数个有理二进盒及其倍增，故阶梯测试都成立。固定有界盒内，一致逼近的误差由 (9) 后的一阶绝对矩界控制，得到任意紧支光滑测试的等式。强对偶紧性及稠密性给出 (4)。
