# 临界球面体积等式的双曲跳过程模型

**研究推导，待复核。** 接[临界体积点 O23](../oddgain/volume.md)与[双曲卷积平方根](../pulserow/hyperbolic.md)。下面在一个具体的无穷测度空间上，同时实现 O23 的标量二点核、正热步、保球作用、全部严格内子球的正嵌入，以及[互离子球不等式](../oddgain/carrier.md#母球只允许一个子球)。因此仅用这批条件，不能把三次底态判作常数乘事件指标。模型未给出原格实现、真实磁场或所有球的联合记录。它并不反驳整球稀有事件在临界能级也应消失的猜想。

## 空间与向量

写 $\kappa=4\pi/3$。在曲率 $-1$ 的双曲三空间取双曲面坐标
$$
       X=\{x=(x_0,x'):\ x_0^2-|x'|^2=1,\ x_0>0\},\quad o=(1,0).
$$
球坐标、距离和测度为
$$
 \begin{gathered}
   y_z=\left(\frac{1+|z|^2}{1-|z|^2},\frac{2z}{1-|z|^2}\right),
    \quad |z|<1,\quad t=d(o,y_z)=2\operatorname{artanh}|z|,\\
   \cosh d(x,y)=x_0y_0-x'\cdot y',\\
   d\sigma(y_z)=\frac{d^3z}{\kappa(1-|z|^2)^3}
                   =\frac{3}{32\pi}\sinh^2t\,dt\,d\Omega .
 \end{gathered}
$$
$d\Omega$ 是面积 $4\pi$ 的角测度。用[双曲卷积平方根](../pulserow/hyperbolic.md)中的正径向函数 $\varphi$，即球变换为
$$
              F(p)=\sqrt{\Gamma(2+ip)\Gamma(2-ip)/2}.
$$
其积分为一，$\varphi*\varphi(t)=\operatorname{sech}^{6}(t/2)$。$\varphi$ 光滑，连同每个固定阶导数在 $t\ge1$ 为 $O_\epsilon(e^{-(3-\epsilon)t})$。后一条也直接由 $\sinh(t)\varphi(t)$ 的 Fourier 变换为 $16ip F(p)/3$ 得到，向 $|\Im p|=2-\epsilon$ 移线即可，Gamma 在该开带无零点和极点。用 Fourier 约定 $\widehat u(p)=\int e^{ipt}u(t)\,dt$。

令 $V h(x)=\int\varphi(d(x,y))h(y)\,d\sigma(y)$，并置
$$
           v_z(x)=(1-|z|^2)^{-3}\varphi(d(x,y_z)),\qquad v=v_0 .
$$
于是
$$
 \boxed{\begin{aligned}
       \kappa^{-1}\int_{B_1}v_z(x)\,d^3z&=1,\\
       \langle v_z,v_w\rangle&=(1-2z\cdot w+|z|^2|w|^2)^{-3},\\
       \int v_z\,d\sigma&=(1-|z|^2)^{-3}.
 \end{aligned}}                                                     \tag{1}
$$
第二行用 $\cosh^2(d(y_z,y_w)/2)=(1-2z\cdot w+|z|^2|w|^2)/[(1-|z|^2)(1-|w|^2)]$。特别 $v>0$、$\|v\|_1=\|v\|_2=1$，$\sigma(X)=\infty$。

$V$ 是自伴收缩，且无核。下面只需用径向变换。对紧支径向 $h$，写 $u_h(t)=\sinh t\,h(t)$ 并奇延拓，球面平均公式给
$$
                       \widehat{u_{V h}}(p)= F(p)\widehat{u_h}(p).
                                                                    \tag{2}
$$
确实在距 $o$ 分别为 $t,r$ 的两球上，固定第一角后，第二角积分把 $\varphi(d)$ 换成
$2\pi\int_{|t-r|}^{t+r}\varphi(l)\sinh l\,dl/(\sinh t\sinh r)$。
故 $u_{Vh}$ 为 $u_h$ 与 $\frac3{16}\int_{|t|}^\infty\varphi(l)\sinh l\,dl$ 的一维卷积。(2) 由前述 Fourier 公式即得。$V$ 与全部双曲等距作用交换，若 $V h=0$，则 $h$ 关于任意中心的球平均为零，由 (2) 的 $L^2$ 版本和 $F(p)>0$ 得到。再用趋于点的径向平均便知 $h=0$。因此 $\{v_z:|z|<1\}$ 的线性包稠密。

## 正热步的跳率

我们要求 $S_s v_z=s^3 v_{s z}$，$0<s<1$。由 (1) 可在 Taylor 分量上写出正自伴收缩，但这本身不说明对点态次序保正。下面构造有显式正跳率的实现。

对实变量动量 $p$ 置 $A(p)=\sqrt{p^2+9/4}$。有
$$
 \begin{gathered}
       A(p)=\tfrac32+\int_{\mathbb R}(1-\cos(pr))c(r)\,dr,\\
       c(r)=\frac1{4\pi}\int_0^\infty a^{-2}
                       \exp(-9a/4-r^2/(4a))\,da\qquad(r\ne0).
 \end{gathered}                                                     \tag{3}
$$
由高斯积分及对 $p$ 求导直接验证。$c$ 偶且在正轴严格递减。零端 $c=O(r^{-2}),\ c'=O(r^{-3})$，在 $r\ge1$ 有
$|c|+|c'|\lesssim r^{-3/2}e^{-3r/2}$。例如后式取 $a=(r/3)e^u$，指数变成 $-3r\cosh u/2$。定义
$$
       J(r)=-\frac{8}{3\sinh r}\frac{d}{dr}
                             \left(\frac{c(r)}{\cosh(r/2)}\right)>0
                                                     \qquad(r>0).
$$
于是 $J=O(r^{-4})$ 在零端，$J=O(r^{-3/2}e^{-3r})$ 在无穷远。特别
$$
      \int_0^\infty \min(r^2,1)(1+\cosh r)J(r)\sinh^2r\,dr<\infty .
                                                                    \tag{4}
$$

写 $m(x)=x_0$。在 $L^2(\sigma)$ 上取正闭形式
$$
        \mathfrak d[f]=\tfrac12\iint |f(x)-f(y)|^2
                (m(x)+m(y))J(d(x,y))\,d\sigma(x)d\sigma(y)
$$
及其全体有限值域。稠密性由光滑紧支函数及 (4)，闭性由二阶收敛子列与 Fatou。取实部后截到 $[0,1]$ 不增加这个形式。故非负自伴算子 $D$ 的热半群保持非负与上界一。具体先看 $(1+aD)^{-1}h$ 为 $\|f-h\|_2^2+a\mathfrak d[f]$ 的唯一极小点，$0\le h\le1$ 时可对 $f$ 截幅，随后用预解式的幂逼近。称此为次 Markov 性。后面会看到 $s^D1$ 未必等于一。

对 $f\in C_c^\infty(X)$ 和 $f(x)=\varphi(d(x,y_z))$ 及其有限阶中心导数均可用
$$
     Df(x)=\operatorname{pv}\int(f(x)-f(y))
                         (m(x)+m(y))J(d(x,y))\,d\sigma(y).         \tag{5}
$$
确实截去 $d(x,y)<\epsilon$。近处在 $x$ 作法坐标，线性项球平均为零，余项由 (4) 乘 $m(x)$ 及一阶、二阶导数在单位邻域的上确界控制。对上述函数该上盖平方可积，因 $m(x)\le e^{d(o,x)}$ 且中心在紧部时的双曲导数保留 $\varphi$ 的远端衰减。远处用 $m(x)\le e^{d(x,y)}m(y)$，$f(y)$ 的贡献由一个可积径向卷积作用在 $m|f|$ 上，按 Schur 估计平方可积。故截断积分二阶收敛。与任一有限形式向量极化，截断形式用 Cauchy 传极限，即得算子域及 (5)。相同论证允许在 $m$ 位置代入任意实线性坐标 $w(x)$，所得积分记作 $D^w f$，不要求 $w$ 非负。它对中心参数连续可微。

## 径向奇函数上的计算

写 $A$ 为 (3) 的一维 Fourier 乘子。在上述中心为 $o$ 的径向函数及光滑紧支径向函数与 $V$ 的卷积上，
$$
       u_{Df}=\tfrac12\left(e^{t/2} A e^{t/2}
                                  +e^{-t/2} A e^{-t/2}\right)u_f .
                                                                    \tag{6}
$$
为看清常数，把右端的 $u_f$ 换成 $\sinh t$ 时结果是零。按 (3) 的积分读，$A e^{at}=\sqrt{9/4-a^2}\,e^{at}$ 对 $|a|\le3/2$ 成立，端点由 $c$ 的尾界可取极限。因此减去同一点的 $f(t)$ 倍这一零式，右端恰为
$$
       \operatorname{pv}\int_{\mathbb R}
             c(t-r)\cosh((t+r)/2)\sinh r\,(f(t)-f(r))\,dr .
$$
把负轴折回正轴，两个系数之差化成
$$
      \frac{\cosh t+\cosh r}{2}
      \left(\frac{c(t-r)}{\cosh((t-r)/2)}
                         -\frac{c(t+r)}{\cosh((t+r)/2)}\right).
$$
这正是 (5) 的角积分再乘上 $\sinh t$ 时，在 $\sinh r(f(t)-f(r))dr$ 前的因子，使用 (2) 的角换元即可。固定 $t>0$，按双曲距离截断时会在 $|t-r|<\epsilon$ 把第一份商换成 $c(\epsilon)/\cosh(\epsilon/2)$；其额外积分是 $O_t(\epsilon)$，由一次项奇性消去。故两个主值相同。

若 $h$ 为光滑紧支径向函数，将 (6) 作用在 $V h$，得到
$$
                   D Vh=V(-\sinh t\,\partial_t h).
                                                                    \tag{7}
$$
事实上右端括号在奇函数上为
$-\sinh t\,u_h'+\cosh t\,u_h$。对 (6) 作 Fourier 变换，$\widehat u_{Vh}(p-i)$ 的系数为
$\tfrac12 A(p-i/2)=\tfrac12\sqrt{(2+ip)(1-ip)}$，另一系数以 $p$ 换成 $-p$。由 Gamma 递推，
$$
                  A(p-i/2)F(p-i)=(2+ip)F(p).
$$
相反移位同理。代入即得 (7)。所有移线都在 $F$ 的 $|\Im p|<2$ 和 $A$ 的 $|\Im p|<3/2$ 内；可在每一步用解析带内的快降先作 Fourier 逆变换。

## 用两种半径恢复非径向式

对任意线性坐标 $w$，有
$$
       (D^w_x\varphi(d(\,\cdot\,,y)))(x)
          =3w(y)\varphi(d(x,y))
               +\nabla_y w(y)\cdot\nabla_y\varphi(d(x,y)).
                                                                    \tag{8}
$$
这里点积用双曲度量。证明如下。右边是 $V(-\nabla w\cdot\nabla h)$ 对 $h$ 积分分部的核，因为 $\Delta_X w=3w$，可直接在 $w=m$ 时用球坐标计算，再作等距搬动。两边都关于 $w$ 线性，并在 $x,y,w$ 一同按双曲等距搬动时不变。故差在 $x\ne y$ 处必为
$$
                    a(d(x,y))w(x)+b(d(x,y))w(y).
$$
确实固定 $x,y$ 的正交群在它们的共同 Lorentz 正交补上无不动向量，$a,b$ 在正轴连续。取 $w=m$，用 (7) 和 (5) 的局部共同界，差对每个紧支径向测试的积分为零。于是对任意 $t,r>0,\ t\ne r$，有
$$
         \int_{|t-r|}^{t+r}
                   (\cosh t\,a(l)+\cosh r\,b(l))\sinh l\,dl=0 .
$$
将 $t,r$ 互换，两个系数矩阵可逆，每一项的积分分别是零。这些区间遍历全部内紧区间，故 $a=b=0$，连续性补上对角。这个步骤避免假定只验径向向量即可决定一般旋转不变算子。

取 $w=m$，由 $\nabla m\cdot\nabla=\sinh t\,\partial_t=z\cdot\partial_z$，(8) 就是
$$
               D v_z=(3+z\cdot\partial_z)v_z,\qquad
                         S_s v_z=s^3 v_{s z},\quad S_s=s^D .        \tag{9}
$$
最后一式可直接将 $s=e^{-a}$ 代入，右侧是初值 $v_z$ 的强热方程解。由 (1)，$z\mapsto v_z$ 在单位球内二阶实解析，在零点的 $n$ 阶 Taylor 系数张成能量 $3+n$ 的有限维本征空间，全部层的和稠密。具体可用 (1) 分别对两个变量作差商，范数与余项由显式核的收敛幂级数给出，再用稠密性。每层维数至多 $\binom{n+2}{2}$，底层只含 $v$，从而热步紧且底投影作用于 $1$ 的单调极限确为 $v$。

## 任意子球

保球 Möbius 变换 $g$ 在 $X$ 上给保测作用，记 $U_g f(x)=f(g^{-1}x)$，并以 $|g'(z)|$ 表局部长度倍率。则
$$
                U_g v_z=|g'(z)|^3 v_{g z}
$$
由双曲距离不变及 $1-|gz|^2=|g'(z)|(1-|z|^2)$。对 $\psi(w)=z+s w$ 且 $|z|+s<1$，将 $\psi$ 写成保球变换、同心缩小、保球变换的复合。确实严格内球是某只双曲球，用保球变换把它的双曲中心送到 $o$ 后再除以所得欧氏半径便得到保球变换。用对应 $U$ 和 $S$ 的乘积定义 $J_{z,s}$。由 (9) 在稠密张成上
$$
                    J_{z,s}v_w=s^3 v_{z+s w},
$$
故与选择无关，嵌套复合律也成立。它是保正、次 Markov 的紧收缩。将 (1) 的第一式先在内球积分，再递增到整个球，有
$$
        J_{z,s}1=\kappa^{-1}\int_{B_s(z)} v_w\,d^3w .
$$
这里可对任意非负二阶测试用伴随和单调收敛。于是互离子球的和至多一，球内体积点等式全部成立。

这个模型的底态不是指标。更一般地，若某归一事件指标 $\mathbf1_E/\sqrt{\sigma(E)}$ 对保球单参数群 $U_t$ 可在二阶中微分，则
$\sigma(E\triangle g_t E)=O(t^2)$。把 $t$ 等分成 $n$ 步，保测性和三角不等式给该量至多 $O(t^2/n)$，故指标不动。对 (1) 的非零正维底态，任何移动球心的保球推进都有非恒定的矩阵元，因而指标性本可直接排除。上述实现说明，若要得到这种排除，还须从真实球面或原格另取输入。
