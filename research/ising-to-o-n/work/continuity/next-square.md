# 纵向的下一阶涨落与横向 Wick 平方

取三维最近邻单位球面铁磁模型，固定有限整数 $N\ge2$ 及任一有正最大磁化 $m$ 的逆温度。记 $A$ 为[单个横向牛顿核系数](transverse.md)，$\rho=m^2/A$，$\lambda=A/m$。以下为研究证明，待复核。

沿用[非齐次弱场](weak-profile.md)的全套假设。在作用中加 $R^{-2}\sum_i a_{R,i} X_i$，$X_i=e\cdot s_i$，$e$ 为固定单位向量，$0<c\le a_R\le b<\infty$，小格延拓局部弱星趋于 $a$。每一 $R$ 先取自由穷竭。用 $Y^\alpha$ 表示正交的 $N-1$ 个横向坐标。记
$$
 \begin{aligned}
  Z_R(f_R)&=R^{-2}\sum_i f_{R,i}(X_i-\mathbb E X_i),\\
  \Phi_R^\alpha(g_R)&=R^{-5/2}\sum_i g_{R,i}Y_i^\alpha,\qquad
  C=m\left(-\lambda^{-1}\Delta+a\right)^{-1}.
 \end{aligned}
$$
测试允许一致有界、支撑在固定有界物理盒、局部弱星收敛的格点表，也允许采样固定实 Schwartz 函数，允许这两类的有限和，记极限为 $f,g$ 等。对后者，[弱场二点收敛](weak-profile.md#六联合涨落)只需先截去 Schwartz 尾再用行和界。横向极限 $\Phi$ 的分量为独立同律、协方差 $C$ 的中心高斯场。

## 结论

定义
$$
        Q(f)=-\frac1{2m}\sum_{\alpha=1}^{N-1}
                             :\!(\Phi^\alpha)^2\!:(f).
$$
对任意有限组测试和任意固定多项式 $P$，有
$$
 \begin{split}
  \lim_{R\to\infty}\mathbb E Z_R(f_R)P(\Phi_R)
       &=\mathbb E Q(f)P(\Phi),\\
  \liminf_{R\to\infty}\operatorname{Var} Z_R(f_R)
       &\ge\frac{N-1}{2m^2}\iint f(x)C(x,y)^2 f(y)\,dx\,dy .
 \end{split}                                                        \tag{1}
$$
这里 $P$ 两侧使用相应的测试。第二式右侧对每个非零实 $f$ 严格为正。对任何有限组 $Z_R$，只要有联合分布极限，连同横向场取极限时必有
$$
             \boxed{\qquad Z(f)=Q(f)+U(f),\qquad U\perp\!\!\!\perp\Phi.\qquad}
                                                                    \tag{2}
$$
独立性对整组成立，不要求纵向矩一致有界。因此每个非零极限测试的纵向边缘律都非高斯。即使没有紧性，也有
$$
       \limsup_R\left|\mathbb E e^{\mathrm i Z_R(f_R)}\right|
                   \le\left|\mathbb E e^{\mathrm i Q(f)}\right|.       \tag{3}
$$
在齐次场 $a_R=1$，写 $\nu_h$ 为正场平移不变态，$h=R^{-2}$，$M(h)=\nu_h X_0$，$L_h(x)=\operatorname{Cov}_{\nu_h}(X_0,X_x)$。有
$$
 \boxed{\begin{aligned}
   \liminf_{h\downarrow0}\sqrt h\,M'(h)
        &\ge d,\qquad d=\frac{N-1}{16\pi}\lambda^{3/2},\\
   \liminf_{h\downarrow0}\frac{M(h)-m}{\sqrt h}&\ge 2d .
 \end{aligned}}                                                      \tag{4}
$$
这将 [XY 的正场下界](../lee/goldstone.md)推广到任意有限分量。下文还给逐频率下界、沿轴逐点下界，以及仅由 (4) 首式取等的序列推出极限中的独立余项为零。没有假设或证明所有序列都取等。

## 一　Wick 平方的定义

正预解式展开给
$$
      0\le C(x,y)\le\frac{A e^{-\sqrt{\lambda c}|x-y|}}{4\pi|x-y|}.
$$
确实从常势 $b$ 作 Neumann 展开，每个因子 $b-a$ 以 $b-c$ 支配。故对上述测试，$H_f=C^{1/2} f C^{1/2}$ 为 Hilbert–Schmidt 算子，$f$ 在算子式中表示乘法。先看非负 $f$，$\sqrt f C\sqrt f$ 核的平方可积，且与 $H_f$ 有相同非零特征值，重数相同。再用正负部分及极化得到
$$
       \operatorname{Tr} H_f H_g=\iint f(x)C(x,y)^2 g(y)\,dx\,dy .
$$
$C^{1/2}$ 的值域稠密，故 $H_f=0$ 蕴含 $f=0$ 几乎处处。

令 $\Phi^\alpha(g)=W^\alpha(C^{1/2}g)$，$W^\alpha$ 为实等距高斯过程。以 $H_f$ 的二重 Wiener 积分定义 $:\!(\Phi^\alpha)^2\!:(f)$。它也等于将场以光滑紧支近似单位平滑、平方减均值、再与 $f$ 配对的 $L^2$ 极限。事实上两种平滑尺度间的协方差由 $C$ 在两变量分别平滑后平方、乘二并积分给出，局部用 $L^2$ 平移连续性，远处用上式的可积平方控制。与任一二次测试的配对也收敛至算子定义给出的配对。尤其当 $f$ 紧支时，可用只读其任意开邻域内横向测试的二次多项式作 $L^2$ 逼近。

## 二　纵向虚源

纵向加源 $z Z_R(f_R)$，横向同时加源
$R^{-2}w\sum_i g_{R,i}\cdot Y_i$，其中 $Y$ 及 $g$ 现在记横向向量。取
$$
 \mathcal D_R(z,w)=\frac1R\log\mathbb E
              \exp\!\left(z Z_R(f_R)+\sqrt R\,w\Phi_R(g_R)\right).
$$
在 $|\operatorname{Re}z|<\delta,\ |\operatorname{Im}w|<\delta$ 上从原点取解析分支，$\delta>0$ 与 $R$ 无关。由[锥管定理](cone-source.md)和 Hurwitz 可行，$\delta$ 取到 $\delta(\sup|f_R|+\sup|g_R|)<c$。实部上界在每个紧集一致，因为两表的 $R^{-3}\ell^1$ 范数有界。沿有限圆盘链用实部估计即得全纯函数局部一致有界。Schwartz 表在固定 $R$ 可先截断再取极限。

对实 $|z|<\delta$，$\partial_w^2\mathcal D_R(z,0)$ 是新背景 $a_R+z f_R$ 上的横向方差。因此在整条竖带内局部一致有
$$
   \partial_w^2\mathcal D_R(z,0)
       \longrightarrow\sum_\alpha (g^\alpha,C_z g^\alpha),\qquad
          C_z=m(-\lambda^{-1}\Delta+a+z f)^{-1}.                      \tag{5}
$$
实区间的收敛用[非齐次弱场 (1)](weak-profile.md#结论)，Schwartz 纵源在固定 $R$ 对原律作有界倾斜，与新背景上的自由穷竭相同。右边用双线性配对，在竖带内由实部严格正的预解式解析。余下用正规族及唯一性。任意多个纵、横源都可在小多圆盘内同样处理。

对 (5) 在零点求导并极化，
$$
    \lim_R\kappa\big(Z_R(f_R),\Phi_R^\alpha(g_R),\Phi_R^\eta(k_R)\big)
         =-\frac{\delta_{\alpha\eta}}m\int f(Cg)(Ck).
                                                                    \tag{6}
$$
一个纵源及 $q>2$ 个横源的累积量为 $O(R^{1-q/2})$，由同一全纯界得到。只有一个横源时由反射为零。用横向的矩收敛及 Wick 公式配对，得 (1) 第一式。对任意多项式展开 $\mathbb E(Z_R-P(\Phi_R))^2\ge0$，再用第一节的二次逼近，得 (1) 第二式。若沿一列方差收敛到右侧，则同一展开给沿该列的均方多项式逼近，任意有限组这样的测试与横向场一起收敛到 $(Q,\Phi)$。

更强地，在 $z=\mathrm i$，由 $w$ 的偶性及全纯界在 $w=\mathrm i/\sqrt R$ 展开，得
$$
 \frac{\mathbb E \exp(\mathrm i Z_R(f_R)+\mathrm i\Phi_R(g_R))}
      {\mathbb E \exp(\mathrm i Z_R(f_R))}
 \longrightarrow
       \exp\!\left(-\frac12\sum_\alpha(g^\alpha,C_{\mathrm i}g^\alpha)\right)
  =\frac{\mathbb E \exp(\mathrm i Q(f)+\mathrm i\Phi(g))}
          {\mathbb E \exp(\mathrm i Q(f))}.                            \tag{7}
$$
有限尺度分母由锥管无零点。最后的等号在 $H_f$ 的有限谱截断上为一维高斯积分相乘，极限使用
$C_{\mathrm i}=C^{1/2}(I+\mathrm i H_f/m)^{-1}C^{1/2}$。右侧分母的模为
$\det(I+H_f^2/m^2)^{-(N-1)/4}>0$。

若 $f\ne0$，则 $H_f$ 有非零特征值。在该特征向量展开 $Q(f)$，其中有一个非零倍数的中心化高斯平方，独立于其余项。故对某个实数 $u$ 有 $\mathbb E\exp(uQ(f))=\infty$，加独立实随机变量后仍成立，说明 (2) 中的纵向边缘非高斯。

沿左侧纵向特征函数收敛到 $l$ 的任一子列，把 (7) 乘回分母。由有限维 Fourier 唯一性，对任何有限组固定横向平滑测试的有界连续函数 $B$，
$$
 \mathbb E\left[e^{\mathrm i Z_R(f_R)} B(\Phi_R)\right]
         \longrightarrow
  \frac{l}{\mathbb E e^{\mathrm i Q(f)}}\,
                       \mathbb E\left[e^{\mathrm i Q(f)} B(\Phi)\right] .
$$
复测度的变差由相应横向分布控制，故有紧性。用第一节的二次逼近取 $B$ 趋向 $e^{-\mathrm i Q(f)}$，得到 (3)。若整组纵向量也有极限，则上式给出给定整个横向场的条件特征函数。将 $f_R$ 替换为纵向表的任意实线性组合，再移除 $Q$ 即得 (2)，可先在可数稠密测试与有理参数上读等式。

## 三　齐次场的下界

对每个固定 $h>0$，$|L_h|\le K_h$，其中 $K_h$ 是任意单位横向坐标的二点。由[实场标记路](real-wick.md)和[加权旋转](../ising-ii/positive.md#加权旋转)，比较和指数可和界已在偶周期上成立，在紧的正场区间一致。周期极限由[正场支撑面](face.md)唯一确定，于是先在有限体积微分再取极限，得 $M'(h)=\widehat L_h(0)$。确实对任意趋于正值的变场序列，局部聚点仍是该值的平移不变 Gibbs 态，故导数在紧区间上一致收敛。

用[一维条件谱](../infrared/sharpness/extension.md#条件一维谱)，$\widehat L_h$ 在基本盒 $[-\pi,\pi]^3$ 中对各 $|k_i|$ 分别不增，从而
$$
   0\le B_R(p):=R^{-1}\widehat L_{R^{-2}}(p/R)
                       \le B_R(0)=\sqrt h\, M'(h)
$$
对所有 $p$ 成立。这里坐标整面、半整面反射正性可从偶周期直接取得。条件谱的单调性从几乎处处延至连续代表，无须 $L_h$ 逐项非负。

在极限，$Q$ 的协方差密度及 Fourier 变换分别为
$$
   F^\vee(x)=\frac{(N-1)\lambda^2}{32\pi^2}
                          \frac{e^{-2\sqrt\lambda|x|}}{|x|^2},\qquad
   F(p)=\frac{(N-1)\lambda^2}{8\pi |p|}
                         \arctan\frac{|p|}{2\sqrt\lambda}.
$$
用 $\widehat f(p)=\int e^{-\mathrm i p\cdot x} f(x)\,dx$。第二式由球积分及
$\int_0^\infty e^{-a r}\sin(t r)\,dr/r=\arctan(t/a)$ 给出。于是
$$
          \boxed{\quad p_R\to p\ \Longrightarrow\
                      \liminf_R B_R(p_R)\ge F(p).\quad}                \tag{8}
$$
取实 Schwartz $f$，其 Fourier 支撑在 $p$ 附近满足 $|q_j|>|p_j|$ 对所有 $j$ 成立的小闭盒及其负盒。对充分大 $R$ 由 Poisson 求和无别名，
$$
      \operatorname{Var} Z_R(f)
          =\int |\widehat f(q)|^2 B_R(q)\frac{dq}{(2\pi)^3}
          \le B_R(p_R)\|f\|_2^2 .
$$
应用 (1)，取这样的盒趋于 $p$ 即得 (8)。取 $p_R=0$ 给出 (4) 第一式，再用 $M(0+)=m$ 积分即得第二式。

还有沿任一格轴的逐点界。若正整数 $n_R$ 满足 $n_R/R\to t>0$，则
$$
       \boxed{\quad\liminf_R R^2 L_{R^{-2}}(n_R\mathbf e_1)
                          \ge F^\vee(t\mathbf e_1).\quad}            \tag{9}
$$
为此令 $\theta$ 反射第一坐标，取实光滑 $f$ 紧支于严格正半空间。将 (1) 的多项式逼近改用反射内积，得
$$
    \liminf_R \mathbb E\,Z_R(\theta f)Z_R(f)
        \ge \iint f(x) f(y) F^\vee(\theta x-y)\,dx\,dy .              \tag{10}
$$
事实上对 $Z_R(f)-P(\Phi_R)$ 用反射正性，$P$ 只读正半空间，混合项由 (1) 第一式传递，最后用第一节的同半空间逼近。若 $f\ge0$ 支于 $x_1>t/2$，左边取极限前至多为
$R^2 L_h(n_R\mathbf e_1)(R^{-3}\sum_i f(i/R))^2$。因为间隔 $n\ge n_R$ 的任意横移二点，模由反射 Cauchy 控制在 $L_h(n\mathbf e_1)$，再用轴向正压缩的矩表示。取单位质量的 $f$ 趋于 $(t/2)\mathbf e_1$ 上的点质量，得到 (9)。

## 四　取等与余项

设沿一列 $B_R(0)\to d_*<\infty$。对 $B_R$ 的任一弱星极限 $B$ 有
$$
                 \boxed{\qquad 0\le B-F\le d_*-d
                                    \quad\text{几乎处处}.\qquad}     \tag{11}
$$
下界由 (8)。上界要用余项本身的反射正性，单用 $B\le d_*$ 不够。

令 $D=B-F$。沿此子列，$Z_R$ 在 Schwartz 测试上的二点收敛到乘子 $B$，由 Poisson 求和、快速衰减和一致上界即可。故 (10) 给 $D^\vee$ 沿每个坐标的反射正性。对任一坐标写 $x=(t,y)$。给定横向空间上的 Schwartz 测试 $g$，以 $g$ 和其共轭在两切向变量测试 $D^\vee$，即取时间乘子
$$
                   b(\omega)=\int D(\omega,q)|\widehat g(q)|^2
                                                  \frac{dq}{(2\pi)^2}.
$$
$b$ 有界、实偶。$b^\vee$ 在 $t>0$ 是正分布。确实对固定 $s>0$ 在 $s/2$ 处取时间近似单位，反射二次型正是用中心为 $s$ 的双重近似单位读 $b^\vee$。在 $s>0$ 的紧支非负测试上积分取极限即可。切向 Schwartz 测试可用截断和乘子界，复数情形用实部虚部拆分。

因此对 $\epsilon>0$ 和实 $u$，
$$
       \left\langle b^\vee,e^{-\epsilon t^2}(1-\cos(ut))\right\rangle
                    \ge0 .                                          \tag{12}
$$
先截去无穷远及原点。原点附近乘光滑截断 $\chi(t/\delta)$ 的部分，其 Fourier 的 $L^1$ 范数为 $O_{\epsilon,u}(\delta^2)$，由缩放后函数及前两阶导数估计即得。有界乘子故可去掉截断。

令 $D_\epsilon$ 为 $D$ 与质量一的三维高斯卷积，频率高斯取 $e^{-\epsilon |x|^2}$ 的 Fourier 变换除以 $(2\pi)^3$。选 $|\widehat g|^2$ 为相应二维高斯的任意平移，(12) 就是将剩余一坐标改为零不会减小 $D_\epsilon$。逐坐标使用，
$$
       0\le D_\epsilon(p)\le D_\epsilon(0)
                            \le d_* - F_\epsilon(0).
$$
送 $\epsilon\downarrow0$ 即得 (11)。

特别地，若 $B_R(0)\to d$，则 $B_R$ 弱星收敛到 $F$，对每个 Schwartz 测试 (1) 的方差取等。于是
$$
                  (Z_R,\Phi_R)\Longrightarrow(Q,\Phi)
                                                                    \tag{13}
$$
在强 Schwartz 对偶上联合成立。紧性由
$\operatorname{Var}Z_R(f)\le B_R(0)R^{-3}\sum_i |f(i/R)|^2$
及[横向紧性](weak-profile.md#六联合涨落)的 Hermite 论证。这里用通常的 Schwartz 采样，未将方差取等推广到任意弱星变化的测试表。独立项在 (13) 消失。

在 (11) 的假设下还可恢复离零的连续读数。具体地对 $|x|\asymp r\ge1$，在固定小锥内取三根格基方向 $v$，有
$$
        |\Delta_v^l L_h(x)|\le C_l M'(h)r^{-3-l},\qquad
        |\partial_k^\alpha\widehat L_h(k)|
                     \le C_\alpha M'(h)|k|^{-|\alpha|}
                          \quad(0<|k|<1).
$$
将[空间正则化](../infrared/decay.md#空间正则化)的 $\alpha=0$ 证明用于中心化单点读数，算子界用 $M'(h)$，两端不再有边位置偏移。坐标及面对角反射由[拼接](glue.md)给出。再用[格基差分及分壳求和](crossover.md#一谱的局部紧性)取指数三。故沿上述弱星收敛子列 $B_R\to B$ 在离零紧集光滑收敛，$R^2 L_h(\lfloor Rx\rfloor)\to B^\vee(x)$ 在离零紧集局部一致，固定阶差分乘对应的 $R$ 幂也收敛。若 $d_*=d$，在原点附近再用 (8) 和 $B_R\le B_R(0)$，即得 $B_R\to F$ 在包括原点的每个紧集一致。

例如沿任意 $B_R(0)$ 有界的列，设
$\gamma_h=-\lim_{n\to\infty}n^{-1}\log L_h(n\mathbf e_1)$，则
$$
                  \limsup_R R\gamma_h\le 2\sqrt\lambda .
$$
轴向正矩表示给极限存在及
$L_h(n\mathbf e_1)\le e^{-(n-j)\gamma_h} L_h(j\mathbf e_1)$，$n\ge j$。取 $j=\lfloor R\rfloor$，上面的空间界给 $R^2 L_h(j\mathbf e_1)\le C$。取 $n=\lfloor tR\rfloor$，用 (9) 后送 $t\to\infty$ 即得。
