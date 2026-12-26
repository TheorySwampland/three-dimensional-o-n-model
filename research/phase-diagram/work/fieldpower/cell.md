# 任意大小观测盒中的二荷比与真实响应

研究推导，待复核。三维最近邻，固定 $N\ge3$。用[邻温传递](reach.md)的 $A=M_{\beta_*}(t)$、$d=A\log(2/t)$ 及[外腿](outer.md)的 $g_l,b_l,X_r,B(r),\theta_r$，令 $a_r=X_r/r^3$。固定 $3/2<\rho<3$。

## 结论

设 $|\beta-\beta_*|\le t\ll1$，$m_*(\beta)=0$。任意 $0<h\le t$ 和整数 $r\ge1$ 有
$$
 \boxed{\qquad
       \frac{\langle z_0 z_j\rangle_{\beta,h}}{M_\beta(h)^2}
            \le C\left(\theta_r+\frac{d}{\sqrt{a_r}}\right),
                              \qquad |j|_1\le1 .
       \qquad}                                                      \tag{1}
$$
取 $h=t$ 可撤去 $m_*(\beta)=0$。取 $\beta=\beta_*$ 时可用 $d=\int_0^t M_{\beta_*}(s)\,ds/s$。在 $\beta$ 处零场可和时，(1) 也适用于[外腿式 (2)](outer.md#真实正场与真实零场)第二行的同体积比值取周期上极限。这里没有把任何无限磁化率的比值定义为一个数。

因此，若 $d^2\ll a_r$ 而 $\theta_r$ 小，则原模型的真实同号响应比小。可以直接使用这个盒的平均，毋须在更大的盒边缘另给下界。即便只用 $X_r\gtrsim r$，场引入的误差也至多为 $C r d$。

## 用普通配对处理弱轴值

对给定 $r,t,\beta,h$ 先在任意充分大周期的共同鬼点图上工作，$h=0$ 时不加鬼点。按[格内读数 (3)](reach.md#共同鬼点的格内读数)，在整个所需固定大倍数的盒上
$$
   |\sqrt{\widehat G(x)}-\sqrt{g(x)}|\le C d,\qquad
                  \widehat b_l\le b_l+C d\sqrt{g_l}+C d^2 .
                                                                    \tag{2}
$$
有限体积的加性误差可吸收，因为固定参数时只有有限多个位置。若使用 $\beta=\beta_*$ 的积分版，$M_{\beta_*}(t)\le d$ 由 $M(s)/s$ 不增。额外写
$$
   \widehat B(l)=\max_{1\le q\le l}(q/l)^\rho\widehat b_q,\qquad
                   B_+(l)=\widehat B(l)+d^2 .
$$
断言[弱腿矩 (1)](../../../ising-to-o-n/work/non-gaussianity/twoplane/weak.md)在所需各胞中成立，原处的 $m(l)$ 改成 $l^3 B_+(l)$，常数统一。用到的周期大小可依赖固定观测盒及参数。

只须核对该文的分离标记式 (2)。选定其奇数阶 $m$。两端为 $w,t'$，$m$ 个标记互距及到两端的距离至少为 $l$，鬼点作端时忽略到它的格距。$I$ 表正双荷标记。设 $h_x=F_{wx}$ 仍用该文记号，$w$ 先为单点。

1. 若 $g_{\lfloor l/4\rfloor}\le C_0 d^2$，直接在实际图展开为普通配对上界。负端 $w$ 必配到某个正标记 $x_j$。余下 $m$ 对均在原格点中相隔至少 $l$，因为各处标签同号。每对由 (2) 及临界态的最大坐标反射至多为 $C d^2$。故总上界为
   $$
                   C_m B_+(l)^m\sum_{j\in I} h_{x_j}.
   $$
   已是分离式第一项。
2. 否则固定 $C_0$ 足够大，用临界 $g$ 按[首个倍增轴距](../../../ising-to-o-n/work/non-gaussianity/twoplane/envelope.md#分离多点)选择辅助距离 $q\le l/64$。记 $D_0^2=g_{\lfloor l/4\rfloor},\,A_0=g_q,\,V=\widehat b_{q/64}$。在 $q$ 的选取中保证 $A_0/D_0^2$ 为所需的大常数以上。所有跨中心的普通上界仍为 $C D_0^2$。在 $q/16$ 到 $4q$ 的轴值与 $A_0$ 一致可比，胞内每个辅助点集合中有至少 $c q^3$ 个位置与本中心的二点至少 $c A_0$。这两项先按临界值取得，再用 (2) 保留固定比例。相对误差只对下界已足够大的二点使用。

   先在实际图的体极限中使用[轴点链 (8)、辅助三腿 (9) 及多个偶极 (10)](../../../ising-to-o-n/work/large-charge/tensorhardy.md#一个双荷与两个普通端)。正场先固定鬼点方向，取空间对称自由盒的唯一态极限作整面和面对角面反射，随后再平均方向。零场无磁化用[全格反射正性](../../../ising-to-o-n/work/continuity/endpoint.md)。两侧分开的三腿取中间的反射面，以 Cauchy 和自反射配对随镜距不增作压缩。将这些不含远端的局部比较以任意小的加性误差转回充分大周期，因为各固定阶标签的数目有限，$V$、$A_0$、$D_0$ 各有依给定几何和场参数的正下界。这里不在普通有限周期上直接作面对角面折叠。故原来的逐腿递推可直接使用实际二荷值。特别带反号辅助腿的双荷连同该腿付 $C V\sqrt{A_0}$，裸双荷付 $C V D_0/\sqrt{A_0}$。

   由于 $V\le(64l/q)^\rho\widehat B(l)$，选距的历次未倍增仍给
   $$
       V D_0/\sqrt{A_0}\lesssim B_+(l),\qquad
                  D_0^2/A_0\lesssim(q/l)^3.
   $$
   故交换外端后两类输出和平均辅助点时的 $q^{-3}$ 都与[原分离式 (2)、(3)](../../../ising-to-o-n/work/non-gaussianity/twoplane/weak.md#从外端交换时保留小比例)同样处理，$H_{wz}$ 保留实际值。

小于固定门槛的 $l$ 用 $\widehat b_1$ 的统一正下界即可。$B_+(l')\le(l/l')^\rho B_+(l)$ 于 $l'\le l$，由[分格自洽](../../../ising-to-o-n/work/non-gaussianity/twoplane/weak.md#分格自洽)得断言。选辅助距离时若需取更大的固定试探公比，取成二的幂，倍增阈值相应选成大于公比的 $2\rho$ 次方。

## 合并

轴向二荷不增给 $B_+(4r+1)\le C B_+(r)$。由[轴值与盒和 (6)](../../../ising-to-o-n/work/large-charge/tensorhardy.md#轴值和与盒内和)，$g_l\lesssim a_r(r/l)^3$ 于 $l\le r$。由于 $\rho>3/2$，(2) 给
$$
          B_+(r)\lesssim B(r)+d\sqrt{a_r}+d^2.
$$
若 $d\le c\sqrt{a_r}$，(2) 的普通根号差取盒内二范数得 $\sum_{Q_r}\widehat G\ge X_r/2$。代入[两次用同一外腿 (3)、(4)](outer.md#两次使用同一枚外腿)即得 (1)。余下的 $d$ 用同号响应比的常数上界。上述论证在零场时也允许 $w$ 为周期上的均匀和。有限周期足够大之后取极限，得到所述范围。
