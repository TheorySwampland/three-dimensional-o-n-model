# 正场折叠把异常指数传给体刚度

三维最近邻 XY，$0<\beta\le\beta_c$。记零场自由态的点积为 $G$。用[磁化起点的严格幂 (1)](../xy/endpoint.md)，固定 $0<\delta<1/2$ 使 $G(x)\le C(1+|x|)^{-1-\delta}$。以下是研究推导，待复核。先固定 $\beta=\beta_c$，其余温度只需直接比较。这里不把 $\beta_\chi$ 与 $\beta_c$ 认同。

## 结论

全格齐次正场 $hX$ 的自由极限记为 $\nu_h$，$M=M(h)=\nu_h X_0$，$T_h(x)=\nu_h(Y_0Y_x)$，$X,Y$ 是正交两坐标。定义
$$
  \rho(h)=\frac{h^2}2\sum_x x_1^2 T_h(x),\qquad
  D=4-\delta+\delta^2,\quad
  \alpha=\frac{\delta(1+\delta)}D,\quad
  b=\frac{2\delta^2}D,\quad
  \sigma=\frac{3\delta^2}{4-\delta}.
$$
对 $0<h\le1$ 有
$$
 \boxed{\begin{aligned}
   \rho(h)&\le C\left(M^{2\delta/(1+\delta)}
                          +(hM)^{\delta/(2+\delta)}\right),\\
          M&\le C h^\alpha,\qquad \rho(h)\le C h^b.
 \end{aligned}}                                                     \tag{1}
$$
令 $\mathcal T_R$ 为[自由侧壁、双硬端角曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)，截面 $[-4R,4R]^2$，两端相距 $2R+2$ 步。$s_R$ 是两端相距 $R$ 步的全平面极限单位面曲率，$m_R^+$ 为正边界立方盒中心磁化，$g$ 为零场单平面化学势的体增压。对 $R\ge1$ 及 $|u|\le1$，
$$
  \boxed{\begin{aligned}
          \mathcal T_R+R^2s_R&\le C R^{1-\sigma},&
                g(u)&\le C |u|^{2+\sigma},\\
                   m_R^+&\le C R^{-(\delta+\sigma)/2}.&&
  \end{aligned}}                                                     \tag{2}
$$
这里 $\sigma>0$ 一般很小。未达 $g(u)=O(|u|^3)$ 或[任意边界的磁窗判据](../../../ising-to-o-n/work/uniform-phase-diagram/boundary/window.md)。

## 正场上的折叠

记正向实角流 $j_i(x)=\beta\det(s_x,s_{x+e_i})$，指标 $i=0,1,2$，$0$ 是时间方向。令
$$
  K_{ij}(x)=\delta_{ij}\mathbf1_{\{x=0\}}
                  \beta\nu_h(s_0\cdot s_{e_i})-\nu_h(j_i(0)j_j(x)).
$$
用[正场角流的格点换元](../../../ising-to-o-n/work/continuity/warm.md#正场的二阶矩上界)。该处到零频等式为止的论证只需 $h>0$，不要求 $M(0+)>0$。有 $K$ 可和，采用边中点 Fourier 约定时
$$
  0\preceq\widehat K(k)\preceq\beta I,\qquad
  v^*\widehat K(k)v=hM-h^2\widehat T_h(k)\le hM,\quad v_i=2\sin(k_i/2),
  \qquad \widehat K_{00}(0)=\rho(h).
                                                                      \tag{3}
$$
其中指数可和性来自 $T_h$ 的指数尾以及条件于各点 $X$ 后 $Y$ 的符号正相关。

对 $t\ge1$，
$$
    \sum_{z\in\mathbb Z^2}|K_{00}(t,z)|
       \le\beta\,\nu_h(s_0\cdot s_{2te_0})
       \le\beta(G(2te_0)+M^2).                                      \tag{4}
$$
第一步是[零场平面和 (1)](../../../ising-to-o-n/work/infrared/plane.md#平面不等式)的正场版本。为核对额外一项，在关于 $t=1/2$ 对称的有限自由盒中令 $U_x=(s_x+s_{\bar x})/2$，$V_x=-J(s_x-s_{\bar x})/2$，$J(X,Y)=(-Y,X)$，$x$ 属于右半。齐次场只多加 $2h\sum_x U_x^X$。由[折叠单项式正性](../../../ising-to-o-n/work/ising-iii/current.md#有限盒中的正性与总和)，坐标单项式均值仍非负。对右减左的总角变分除以二，$DU=-V/2,\ DV=U/2$，场项的变分是 $-h\sum_x V_x^X$。故 $F=U_u\cdot V_v$ 满足
$$
  \sum_{d\text{ 穿面}}\langle j_d F\rangle
       +h\sum_x\langle V_x^X F\rangle
        =\tfrac12\langle s_u\cdot s_{\bar v}\rangle .
$$
左边各项非负。取 $u=(t,0)$，$v=(t+1,0)$，再互换 $u,v$。面右侧的 $j_{uv}$ 与 $j_d$ 配对时只留 $\beta(U_u\cdot V_v-U_v\cdot V_u)$，故先在任一有限组穿面边取绝对值求和，取热力学极限再增大组即得第一步。第二步由[正场逐点响应](../../../ising-to-o-n/work/lee/response.md#正场与分离源)的
$\operatorname{Cov}_h(X_0,X_x)\le T_h(x)\le G(x)/2$。

## 只在非零横频截去常数

写
$$
  c_t(p)=\sum_z e^{ip\cdot z} K_{00}(t,z),\qquad p\in[-\pi,\pi]^2 .
$$
有某个 $c>0$ 对一切 $h$ 一致，使
$$
  0\le c_t(p)\le C e^{-c|p|_\infty t}
                             (t^{-1-\delta}+M^2)\qquad(t\ge1).      \tag{5}
$$
确实以整数面 $0$ 作反射，在正半空间取 $F=j_0(0)$，反射像为 $-j_0(-e_0)$。故 $c_t(p)\,dp/(2\pi)^2$ 是 $F$ 的时间转移、横向平移联合谱测度乘 $e^{-(t-1)E}$ 后投影到横频，$t=1$ 包括 $E=\infty$。这也直接给出 $c_t\ge0$。由[联合谱锥 (1)](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)，
$$
    c_t(p)\le e^{-c_0(t-l)|p|_\infty}c_l(p)\qquad(t\ge l\ge1).
$$
可和性使几乎处处的比较变为逐点比较。取 $l=\lceil t/2\rceil$ 用 (4)，得到 (5)。

说明这里用的谱锥在齐次正场上仍成立。该证明只用[分离解析图 (1)](../../../ising-to-o-n/work/ward/flux/chart.md#结论)的一般有界局部插入版本。坐标整面、半整面和面对角面反射正性全保留，场只在两半中添加镜像的正乘因子，在固定面上添加正权。直接对全格 $\nu_h$ 作这些反射即可。沿每个 $u=e_i,e_i\pm e_j$ 平移整步的正转移由相距半个 $u$ 步的两个平行反射给出，面角平分方向用相邻两张顶点斜面。相距 $k$ 步的两组有界词在两端保留固定比例空隙后，以正收缩的复幂插值中间整步，模上界是两个词的上确界之积。由此该文的整组平移、插值及退化投影消除逐字可用，常数与 $h$ 无关。等价地，对此处的单个边词，只要把相距 $t$ 的两组沿横向 $j$ 作 $2m$ 阶中心差分，就有
$$
  \int e^{-tE}|2\sin(p_j/2)|^{2m}d\nu_F(E,p)
      \le C\beta^2[(C m/t)^{2m}+4^m e^{-c_1t}],\qquad 1\le m\le c_2t.
$$
限制 $|2\sin(p_j/2)|\ge w>0$，取 $m=\lfloor c_3wt\rfloor$，$c_3$ 固定充分小，除以 $w^{2m}$ 即给 $O(e^{-c_4wt})$，所以支撑上 $E\ge c_4 w$。由可数 $w$ 得所需结论。这里没有使用正场的质量关于 $h$ 的下界。

## 横频递推

记 $f(a)=\widehat K_{00}(0,a,a)$。对角谱关于自身方向频率在零最大，关于两个横频的绝对值各自不减。前者由 $c_t\ge0$，后者用[横向正转移](../../../ising-to-o-n/work/infrared/current.md#两种正性)，场只添加了层内乘子。亦可将实流视作横向传播时的层内读数，它的自相关 Fourier 密度是 Poisson 核的正混合，再用接触项减去此密度。

由 (5)，对 $0<a\le\omega\le1$，
$$
 0\le f(a)-\widehat K_{00}(\omega,a,a)
   =2\sum_{t\ge1}(1-\cos(\omega t))c_t(a,a)
      \le C(\omega^\delta+M^2/a).
$$
对 $k=(\omega,a,a)$ 在 (3) 的半范数中作三角不等式，两只横向对角元各不超过 $f(\omega)$，所以
$$
  \widehat K_{00}(\omega,a,a)
           \le C hM/\omega^2+C(a/\omega)^2 f(\omega).
$$
取 $\omega=H a$，固定 $H$ 充分大使 $C H^{\delta-2}<1/2$，迭代至 $Ha>1$ 时用 $f\le\beta$，得到
$$
  \rho(h)\le f(a)\le C(a^\delta+M^2/a+hM/a^2),\qquad 0<a\le1.       \tag{6}
$$
取 $a=\max(M^{2/(1+\delta)},(hM)^{1/(2+\delta)})$ 得 (1) 首行。若在 (4) 中直接将 $M^2$ 沿全部时间层相加，会失去这一估计。

## 反馈到磁化与固定端

令 $\xi^2=\rho/(hM)$。横向核行和为 $M/h$，各轴二阶矩为 $2\xi^2 M/h$。在半径 $\lceil4\xi\rceil$ 内至少留下半数质量。由 $2T_h\le G$，
$$
          M/h\le C(1+\xi)^{2-\delta}.
$$
当 $\xi<1$ 时 $M\le C h$。否则
$$
          M^{4-\delta}\le C h^\delta\rho^{2-\delta}.
$$
若 $M<h^{(1+\delta)/(3+\delta)}$ 则已有所需磁化上界。反之 (1) 首行的两项由第一项控制，代入后
$$
           M^{D/(1+\delta)}\le C h^\delta .
$$
故 $M\le C h^\alpha$。代回 (1) 首行，用 $\alpha\le(1+\delta)/(3+\delta)$ 得 $\rho\le C h^b$。

在 $\mathcal T_R$ 为历史纪录时，用[单频比较 (2)](../../../ising-to-o-n/work/large-charge/frequency.md#单点估计)的第一组比较。该处对任一固定逆温度均成立，证明只用有限图比较和全格正场极限。由 $\mathcal T_R\le C R$，在充分大纪录上
$$
       \mathcal T_R\le C R\rho(\sqrt{\mathcal T_R}/R^2)
                    \le C R^{1-2b}\mathcal T_R^{b/2}.
$$
所以 $\mathcal T_R\le C R^{1-\sigma}$，其中 $\sigma=3b/(2-b)$。取此前最大纪录得全尺度。由[长柱分片及增压 (5)](../../../ising-to-o-n/work/lee/potential.md#切成接线层)的
$R^2 s_R\le C\mathcal T_{\lfloor R/8\rfloor}$ 及 $g(u)\le C R^{-3}\mathcal T_{\lfloor R/8\rfloor}(\cosh(Ru)-1)$ 得相应两式。最后用[体积一臂 (5)](../../../ising-to-o-n/work/os/vector/twist.md#同样的柱体给出完整体积的一臂估计)的
$(m^+_{5R})^2\le C R^{-3}\mathcal T_R\sum_{|x|\le2R}G(x)$。

至此只用 $\beta=\beta_c$。由 Ginibre 和[实角](../../../ising-to-o-n/work/lee/phase/rayleigh.md)、[纯虚角](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)的比较，$M,\rho,\mathcal T_R,s_R,m_R^+,g$ 均随 $\beta$ 不减。故所有纯幂界在 $0<\beta\le\beta_c$ 一致。(1) 首行本身在各温度分别用 (3)–(6)，常数仅需 $\beta$ 的上界及统一的 $G$ 估计。
