# 极点余磁矩在各次数的误差

**研究推导，待复核。** 使用[余收缩的实场尾界](tilt.md)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W 和可积二荷纪录。单层以 $M$ 记 $N$ 维主磁读数，$X=P Y$ 记去掉主模的全读数。$G$ 是与 $X$ 同协方差的中心实高斯。给定 $u\in\mathbb C^N$，置 $h=u/\eta$，
$$
 \begin{aligned}
      d\nu_h&=e^{h\cdot M-h\cdot h/2}\,d\mathbb P,
      &l_R(u)&=\nu_h(1),\\
      A_j(u)&=\frac1{\sqrt{j!}}\int X^{\otimes j}\,d\nu_h,
      &A_j^*&=\frac1{\sqrt{j!}}\mathbb E G^{\otimes j}.
 \end{aligned}
$$
点积按复双线性使用，范数按 Frobenius 范数使用。保留当前格距的协方差及根剖面 $l_R$，不假定它们有定量极限。

## 实参数的估计

对任意固定 $L<\infty$，当 $u$ 为实且 $|u|\le L$，存在 $a,c>0$ 使
$$
 \boxed{\begin{aligned}
   \|A_j(u)-l_R(u)A_j^*\|_{\rm F}
                &\le C_L^{j+1}\eta^a && (0\le j\le\log(1/\eta)),\\
   \|A_j(u)\|_{\rm F}+\|A_j^*\|_{\rm F}
                &\le C_L e^{-c j}+C_L\eta^{-N}e^{-c\tau(T+j)}
                       &&(j\ge0),\quad T=\tau^{-1}\log^3(1/\eta).
 \end{aligned}}                                                     \tag{1}
$$
第二式中的 $\tau$ 出现在最近临界边界的一项。第一式的 $\eta^a$ 对整份 $j$ 阶张量成立，不能只在逐个固定分量上给出。

## 大次数

记 $B=\langle X,X'\rangle$，两份单层都用同一实场 $h$。有
$$
       \|A_j(u)\|_{\rm F}^2=
               \int B^j/j!\,d\nu_h^{\otimes2}.
$$
将[严格尾率 (3)](tilt.md#三个估计)用于 $B,-B$，取 $l=0$。在 $|B|\le T/2$ 的部分，$e^{(1+c)|B|}$ 的积分一致有界，$c>0$ 充分小。因为 $|u|\le L$，起始门槛有固定上界。因而这段的贡献至多 $C_L(1+c)^{-j}$。在余段用[略微超临界的界 (2)](tilt.md#三个估计)，若该界的常数为 $b>0$，则贡献至多
$$
           C\eta^{-N} e^{-b\tau T/4}(1+b\tau/2)^{-j} .
$$
高斯部分因 $\|\operatorname{Cov}G\|\le\theta<1$ 和二范数一致有界，直接有 $(1+c)$ 倍正负重叠的指数矩。开根并缩小常数，得 (1) 第二式。

## 低阶张量的高空间模式

令 $F$ 为逐胞主磁投影，取胞相对边长 $\delta=\eta^\kappa$，固定 $0<\kappa<1/20$，逐色作用。$D=I-F$，$F_0=F P$。有
$$
           \|D K D\|_{\rm F}\le C\delta^{(3-2\rho)/2}.
$$
确实[双差分核估计 (9)](cell.md#在核的两个变量上同时取差分)平方求和即可，$\rho<3/2$。在 $\delta R<1$ 时取 $F=I$。由[实场核的平方速度 (5)–(7)](strong.md#两次正分解)和[纵轴均值 (3)](longitudinal.md#同号与异号的区别)，对 $\mu_h=\nu_h/l_R(u)$ 有
$$
         \|\mathbb E_{\mu_h}(D Y)^{\otimes2}\|_{\rm F}
                       \le C_L\eta^{a_0}
$$
其中 $a_0>0$。对高斯 $DG$ 也成立。

先只把一个张量指标投在 $D$ 上，其范数平方至多
$$
      \frac1{j!}\,
          \|\langle D Y,DY'\rangle\|_{L^2(\mu_h^{\otimes2})}
                         \|B\|_{L^{2(j-1)}(\mu_h^{\otimes2})}^{j-1}
             \le C_L^{j+1}\eta^{a_0}.
$$
$j=1$ 时第二个因子取一。这里第一因子就是二阶张量的范数，第二因子用[未相互作用的矩 (4)](tilt.md#有限个观测量与低空间模式)。在各指标依次投到 $F_0$ 的像上，合计的范数误差最多是上述平方根的 $j$ 倍。高斯同理。

## 低空间模式的累积量

取 $F_0$ 像的实正交单位基，维数至多 $C\delta^{-3}$，每根在每处的模至多 $C\delta^{-3/2}v_i$。这是因为 $v_i^2\asymp R^{-3}$，胞的质量至少为 $c\delta^3$。以 $\kappa_j$ 记 $F_0 X$ 在 $\mu_h$ 的 $j$ 阶累积量张量，以 $\kappa_j^*$ 记 $F_0 G$ 的版本。由上述均值、协方差界及[实轴各阶累积量 (1)](../continuation/response/ising.md#单层与实场)，缩小 $a_0$ 后
$$
 \begin{aligned}
       \|\kappa_1\|_{\rm F}+\|\kappa_2-\kappa_2^*\|_{\rm F}
            &\le C_L\eta^{a_0},\qquad \|\kappa_2^*\|_{\rm F}\le C,\\
       \|\kappa_3\|_{\rm F}&\le C_L (\eta\delta^{-3})^3,\\
       \|\kappa_j\|_{\rm F}&\le j!(C\eta\delta^{-3})^j
                                  \qquad(j\ge4).
 \end{aligned}
$$
三阶从零场沿主磁方向积分一次四阶即可。对 $j\ge3$ 的每个指标，一次 $\delta^{-3/2}$ 来自基向量的逐点界，另一次来自维数开根。

张量的对称乘积在二范数下次乘性成立。用矩与累积量的分划公式，把各阶绝对误差放到指数母函数中，取变量 $z=\sqrt j$，$1\le j\le\log(1/\eta)$。则
$$
 \begin{aligned}
    D(z)&=\sum_{k\ge1}\frac{z^k}{k!}\|\kappa_k-\kappa_k^*\|_{\rm F}
                                                 \le C_L\eta^{a_1},\\
    \frac{\|\mathbb E_{\mu_h}(F_0 X)^{\otimes j}
                      -\mathbb E(F_0 G)^{\otimes j}\|_{\rm F}}{\sqrt{j!}}
        &\le \frac{\sqrt{j!}}{z^j}
                 e^{C z^2}\big(e^{D(z)}-1\big)\le C_L^{j+1}\eta^{a_1}
 \end{aligned}
$$
某个 $a_1>0$。确实两式的差可展开为所有至少一块选取累积量差的分划。乘 $l_R(u)\le1$ 及合并高模误差，得 (1) 第一式。

## 极点参数的小复邻域

以下把实空间结果传到按 $u$ 求导的尺度。对任意固定 $L,B<\infty$ 和任何固定非负整数 $n$，存在 $c_0,c_1>0$，使
$$
 \boxed{\quad
   \sum_{j\ge0}(1+j)^n(1+c_0\tau)^j
        \|A_j(u)-l_R(u) A_j^*\|_{\rm F}^2
                      \le C_{L,B,n}\eta^{c_1}
 \quad\left(
      |\Re u|\le L,\quad
      |\Im u|\le B\eta\sqrt{\log(1/\eta)}
          \right).
      \quad}                                                       \tag{2}
$$
对每项先作任意固定次 $u$ 的复导数仍成立，常数可依赖导数阶。$c_0,c_1$ 可不随 $B,n$ 及导数阶变化。证明给出足够估计更大的复邻域，但这里只取上式的宽度。

### 先看次数超过对数常数倍

对复参数平方范数可在两层分别插入相反的主磁相位，另付 $e^{|\Im u|^2/\tau}$。取绝对值时算 $|B|^j$，故[大次数](#大次数)的同一估计仍可用，只有这一额外因子。$l_R(u)$ 取模至多同实部的值乘 $e^{|\Im u|^2/(2\tau)}$。对任何固定次 $k$ 的 $u$ 导数，在半径 $\eta$ 的多圆周用 Cauchy，至多再付 $C_k\eta^{-k}$。故在 (2) 中，$j>D\log(1/\eta)$ 的总费用可小于 $\eta$ 的任意指定正幂，只要先按 $B,n,k$ 和指定正幂选足够大的固定 $D$，并取 $c_0$ 小于 (1) 余尾的指数常数。因为第二项的 $e^{-c\tau T}$ 吸收 $1/\tau$ 的任意固定幂。

### 次数不超过对数常数倍时的复大圆

令 $E_j=A_j-l_R A_j^*$。对 $j\le D\log(1/\eta)$ 和任意固定半径 $R_*>1$ 有
$$
     \sup_{|u|\le R_*,\,u\in\mathbb C^N}\|E_j(u)\|_{\rm F}
                              \le (C_{R_*}/\eta)^{j+1}.             \tag{3}
$$
先设 $u=\eta z e_1$，令 $t=R_*/\eta$。任取 $j$ 个位置及垂直于 $e_1$ 的实单位向量 $b_l$，用
$$
     f_j(z)=\mathbb E\left[e^{zM^1}
                    \prod_{l=1}^j (Y_{i_l}^1+\mathrm iY_{i_l}\cdot b_l)\right].
$$
沿[同一纵轴的锥](../insert/phase.md#同一纵轴和多种横向零向量)，多项式逼近、取荷腿及右半平面正实部的步骤适用于任意 $j$。用[两侧计数](point.md#一份可在极点尺度展开的量)，略去 $z=0$ 的幂后，$f_j$ 和 $f_0$ 的根因子分别为 $1+\mu_i z^2$ 和 $1+\lambda_i z^2$，参数非负降序且
$$
       \lambda_{i+2j}\le\mu_{i+j}\le\lambda_i,\qquad
               \sum_i\lambda_i=1/2,\quad
               \sum_i\lambda_i^2=\eta^4/4 .
$$
确实每加一腿，两侧根计数至多相差一，原点重数可增可减。非零性的核实也简单，因为各腿可在本点接到磁窗。各式去掉原点幂后在 $z^2$ 上为阶至多 $1/2$ 的整函数，故乘积没有额外指数。

特别 $\sum_i\mu_{i+j}$ 与 $1/2$ 相差至多 $2j\lambda_1\le j\eta^2$。由 $\log|1+w|\le\Re w+|w|^2/2$，
$$
      \left| e^{-z^2/2}\prod_{i\ge1}(1+\mu_{i+j} z^2)\right|
                                      \le e^{C_{R_*}(1+j)}
                                  \quad(|z|\le t).
$$
在 $z=t$ 用 $\log(1+w)\ge w-w^2/2$ 得对应下界 $e^{-C_{R_*}(1+j)}$。剩下的至多 $j$ 个根因子、常数和原点幂组成为非负系数多项式，在圆盘上的模不超过 $z=t$ 时的值。因此
$$
          |e^{-z^2/2} f_j(z)|\le e^{C_{R_*}(1+j)}
                                           e^{-t^2/2} f_j(t).
$$
对位置取二范数，右边至多 $C_{R_*}^{j+1}(t+\sqrt j)^j$。由[中心化单腿的张量界](longitudinal.md#同号与异号的区别)给每阶中心张量 $(C\sqrt j)^j$ 上界，添回均值时其范数至多 $t+C$。任一实颜色腿可用两枚锥向量的线性组合，逐层标号相加只付 $C_N^j$。最后将空间投到 $P$，即得轴向 (3)。高斯项由 (1) 及 $j=0$ 的根乘积估计即可。

对一般复向量 $u$，先沿实方向 $e_1$ 移到 $w=u+\xi e_1$，$|\xi|=4R_*+4$。则 $|w\cdot w|\gtrsim |w|^2$。写 $w=z_* a$，$a\cdot a=1$，$\|a\|\le C$。有复正交阵 $O$ 使 $O e_1=a$ 并有 $\|O\|\le C$。具体在 $e_1-a,e_1+a$ 中取自身双线性平方的模较大者作反射法向，必要时再整体反号。
对 $w$ 的张量读数等于对 $z_* e_1$ 的张量读数逐个指标作用 $O$。由零场整体旋转不变性，在任意固定次数的矩上反射恒等式是法向量的有理恒等式，因而对上述复法向也成立，随后把整函数级数求和即可。轴向估计多出的 $C^j$ 可吸收。回到 $\xi=0$ 用最大值原理，完成 (3)。

### 由实区间上界取导数

实球 $|u|\le L+2$ 上，对所有 $j\le D\log(1/\eta)$ 有
$$
                         \|E_j(u)\|_{\rm F}\le C_L\eta^\alpha
$$
某个 $\alpha>0$。因为可先在 $j\le c_L\log(1/\eta)$ 用 (1) 第一式，选 $c_L$ 足够小，再用第二式。$\alpha$ 不需要随 $D$ 改变。

任取 $|u_0|\le L+1$ 的实向量和实单位列 $b$，把 $E_j(u_0+t b)$ 在 $|t|\le2$ 展开，取 $n_0=\lceil C_{D,L}\log^2(1/\eta)\rceil$ 次截断。由 (3)，在 $|t|\le1$ 的误差至多 $\eta^{2\alpha}$。截断多项式在实区间 $[-1,1]$ 上范数为 $O_L(\eta^\alpha)$，每个 Chebyshev 系数由余弦积分也有此界。对 $t$ 为纯虚且 $|t|\le1/n_0$，每个基函数的模为 $O(1)$，直接用 $\cos(k\arccos t)$ 即得。因此
$$
             \|E_j(u)\|_{\rm F}\le C_L(n_0+1)\eta^\alpha
           \qquad (|\Re u|\le L+1,\ |\Im u|\le 1/n_0).
$$
在 (2) 所用的小邻域取导数，只须用半径 $c_N/n_0$ 的多圆周。付出的固定对数幂以及对 $j$ 求和的对数幂都可吸收，(2) 得证。
