# 两条线上的磁测试把整锥拉回有限截锥

**研究推导，待复核。** 取三维自由 XY 在 $\beta_\chi$ 的 [W](../normalization.md)。记 $d=\Delta-1/2\in(0,1/4)$。采用[一次半径坐标](../atlas/causal.md)，外楔交半径为 $R=\widehat R$，一次半径为 $R_1$，质量重数空间上的嵌入为 $J$，全物理一次空间上的嵌入为 $\iota$。令
$$
    \ell(Y)=1-\|\mathfrak u(iY)\|^2,\qquad
    b_o(t)=1-\|\mathfrak u(t+i)\|^2,\qquad
    \delta=\|R_1g_1\|^2-\|RJg_1\|^2 ,
$$
$\mathfrak u$ 是外楔交的解析向量，$g_1$ 是[归一一次磁高斯](../copy/oscillator.md#高斯向量和半径误差)。由[贴边谱及详细平衡](../atlas/spectrum.md#结论)知道
$$
        \ell_\infty=\lim_{Y\to\infty}\ell(Y)=1-\rho(1),\qquad
        d\rho=e^{-\pi\lambda}d\eta .
$$
这里将形状积分掉，$\eta$ 为外整锥标准部分的偏移测度。允许 $\eta(1)<1$。

## 结论

有只依赖 $d$ 的常数，使
$$
       \boxed{\qquad \delta\asymp_d \ell(1)\ \le\ C_d\,\ell_\infty .\qquad}    \tag{1}
$$
同样的结论在**内部磁词截锥**和相应的内部整锥也成立，全部半径和偏移测度相应替换。证明只用一次嵌入、各自截锥实空间与整锥的包含，以及一次二点。特别没有从全磁共形反推外楔交取等。

更具体地，以 $F$ 表尖端 $(u,v,y)=(1,0,0)$、截面 $u=0$ 的外楔交，$C$ 为同尖端的外整锥。即采用[外整锥](../atlas/detector.md#结论)的记号，
$$
     F=T_u(1)N_{1,0}T_u(-1),\qquad C=T_u(1)N_0T_u(-1).
$$
记 $p_F,p_C$ 为相应自伴真空向量实闭包的实正交投影。下文给出一枚固定有限范数的一次向量 $\Psi$，使
$$
        c_d\ell(1)\le \|p_F\,i\iota\Psi\|^2
             \le \|p_C\,i\iota\Psi\|^2\le C_d\ell_\infty .           \tag{2}
$$
在使用内部磁词实空间时，$\Psi$ 原封不动。一次实空间自身的这两个投影均为零。因而只要在所选的一个有限截锥上有 $\|p_F\,i\iota\Psi\|=0$，就得全阶磁共形。未在 XY 上证明该投影为零。

## 一枚反楔向量

用一次质量坐标 $(p,k,m)$，测度取 $(dp/p)\,dk\,m^{2d-1}dm$，略去磁点共同的正常数。置
$$
  q=\frac{k^2+m^2}{4p},\qquad
  a=1-d/2,\qquad \beta=(d-1)/2,\qquad l=128 .
$$
取反楔中的实分布
$$
        f(u,v,y)=\mathbf1_{u<-1}|u|^{-a}
                  \mathbf1_{v>0}v^\beta\big(\delta_0(y)-\delta_l(y)\big).
$$
其一次向量及要用的测试为
$$
 \begin{aligned}
    \xi(p,k,m)&=(1-e^{ikl})\int_1^\infty h^{-a} e^{-iqh}dh
                                      \int_0^\infty v^\beta e^{ipv}dv,\\
    \Psi&=e^{-i\mathcal Q_1}\xi,\qquad
               \mathcal Q_1=p(Y^2+R_1^2),\qquad Y=-i\partial_k .
 \end{aligned}                                                      \tag{3}
$$
这里的相位只在一次空间上施加，由二点给定。

这些向量有有限范数。第一积分的绝对值至多为 $C_d\min(q^{a-1},q^{-1})$，第二积分至多为 $C_d p^{-1-\beta}$，同一上界适用于各自任意有限区间截断，由在振荡长度处分割和分部积分得到。换成 $p,k,q$ 后，谱密度为 $2(4pq-k^2)^{d-1}$，限于 $|k|<2\sqrt{pq}$。对 $k$ 积分，含横差平方的密度至多为
$$
             C_d(pq)^{d-1/2}\min(1,l^2pq).
$$
因 $d-1/2-2(1+\beta)=-3/2$，对 $p$ 积分使用
$\int_0^\infty p^{-3/2}\min(1,l^2pq)dp=C l\sqrt q$。只余
$$
          C_d l\int_0^\infty q^d\min(q^{2a-2},q^{-2})dq<\infty .
$$
故可按范数从紧支反楔测试趋至 (3)。先限制 $h>1,v>0$ 到内部紧段，在两条横线用同样的光滑近似恒等核，直线段的端点也可光滑化，最后按支配收敛撤去截断。这里用到横向两条线的差，单条线的低 $p$ 端不受上述估计控制。

在一次坐标对 $k$ 作 Fourier 变换至 $Y=y$，再用[一次 Hankel 对合](../atlas/causal.md#标量的一次坐标)至 $R_1=r$。原点平移到 $(u,v,y_0)$ 的一次点向量 $\chi_{u,v,y_0}$ 在此写成
$$
       \left(\frac{2p}{-iu}\right)^\Delta
         \exp\!\left(ip v-\frac{ip}{u}
                                   ((y-y_0)^2+r^2)\right).
                                                                    \tag{4}
$$
式中共同的正常数仍略去。可先令 $\Im u>0$ 用高斯公式，再在 $u\ne0$ 的区间上按分布取边值。由 (4)，若 $u<-1$，有
$$
 e^{-i\mathcal Q_1}\chi_{u,v,y_0}
   =e^{-i\pi\Delta}|1+u|^{-\Delta}
        \chi_{u/(1+u),\,v-y_0^2/(1+u),\,y_0/(1+u)} .
$$
当 $v>0$ 时，右侧点在尖端 $(1,0,0)$ 的严格未来锥。与该尖端的过去锥内任一点配对，二点的类时相位恰由 $e^{-i\pi\Delta}$ 抵消，见[类时相位](../modular/phase.md#一枚外腿)。因此 $\Psi$ 在同尖端的一次过去锥实空间的辛补。此处先在上述紧支光滑测试读 (4)，再由闭性送至 (3)。特别对一次整锥和一次截锥的实正交投影有
$$
                     p_C^1(i\Psi)=p_F^1(i\Psi)=0 .                  \tag{5}
$$

## 整锥的上界

由实投影的两份平方和等于[图第一槽](../equality/mean.md#从角均值取出一个固定区间)读数的两倍，及一次实空间的包含，(5) 给
$$
       \|p_C i\iota\Psi\|^2\le
          2\langle\Psi,(\iota^*G_C\iota-G_C^1)\Psi\rangle ,
         \qquad G_C=(1+\Delta_C)^{-1},
$$
复退化部上 $G_C=1$。将锥尖平移回原点，由[整锥联合谱的图读数](../atlas/spectrum.md#在图补中识别测度)，以物理伸缩的谱变量 $x$ 写差即为
$$
    (1-\eta(1))(1-g(x))+
        \int\big(g(x-\lambda)-g(x)\big)d\eta(\lambda),\qquad
                    g(x)=\frac1{1+e^{2\pi x}} .
$$
内部版本用[内部整锥的偏移律](../atlas/cone.md#结论)。物理伸缩与一次空间的压缩交织，平移也保持其范数。由于 $d\eta=e^{\pi\lambda}d\rho$ 且 $\rho$ 偶，积分的被积式按 $\lambda$ 和 $-\lambda$ 平均后，对 $d\rho$ 的系数在 $|\lambda|\le1$ 上至多为 $C\lambda^2$，只需 $g$ 的一、二阶导数有界。其余处至多为 $2\cosh(\pi\lambda)$。两段都可用 $C(\cosh(\pi\lambda)-1)$ 控制。又
$$
      1-\eta(1)+\int(\cosh(\pi\lambda)-1)d\rho=\ell_\infty .
$$
由此得 (2) 的最后一个不等式。中间的不等式用 $F\subset C$。

## 有限截锥的实轮廓

令 $\mathscr R$ 为[实楔形的半轴变换](../coboundary/real.md#实楔形)，同时用一次 Hankel 对合将最后一个质量变量置于 $r^{2d-1}dr$。在 (4) 的坐标中，
$$
     \mathscr R\zeta(s,y,r)
        =\sqrt2\Re\left(\frac{e^{-i\pi/4}}{\sqrt{2\pi}}
                 \int_0^\infty p^{-1/2}e^{isp}\zeta(p,y,r)dp\right).
$$
断言在 $s>y^2$，有某一固定正常数 $c_d'$ 使
$$
 \boxed{\begin{aligned}
      \mathscr R(i\Psi)(s,y,r)
         &=c_d'\,\mathbf1_{r^2>s-y^2}
             \left((r^2+y^2)^{-(1+d)/2}
                         -(r^2+(y-l)^2)^{-(1+d)/2}\right).
 \end{aligned}}                                                      \tag{6}
$$

逐条横线计算，令 $y_0=0$ 或 $l$，$A=r^2+(y-y_0)^2$，$w=r^2+y^2-s$。取 $u=-h$，把 (4) 乘 $e^{-ip(y^2+r^2)}$，用
$$
    \int_0^\infty v^\beta e^{ipv}dv
                   =e^{i\pi(\beta+1)/2}\Gamma(\beta+1)p^{-1-\beta}.
$$
再令 $z=1/h$，利用 $a+\Delta-2=\beta$ 以及 $d-\beta-1=\beta$，所得实轮廓是正常数乘
$$
     \Re\left(
          e^{-i\pi\beta/2}\int_0^1 z^\beta dz
                     \int_0^\infty p^\beta e^{ip(Az-w)}dp\right).
$$
内层边值在 $Az-w>0$ 时乘上这份相位后实部为零，在 $Az-w<0$ 时实部为 $\Gamma(1+\beta)\cos(\pi d/2)(w-Az)^{-1-\beta}$。这里 $-1<\beta<0$，故奇点局部可积。可在 $p$ 端先乘 $e^{-\epsilon p}$，内层有 $C|Az-w|^{-1-\beta}$ 的上界，在 $s$ 的紧段上积分后对 $0<z<1$ 一致有界。在 $p>0$ 端的原变换先用截断的 $h,v$，代入 (4) 后 $h^{-a-\Delta}$ 可积，$v$ 端用 (3) 的截断上界。这些步骤也说明公式作为分布成立，不需要单条线各自在 Hilbert 空间中有范数。若 $s>y^2$，则 $w\le r^2\le A$，于是
$$
        \int_0^1 z^\beta(w-Az)_+^{-1-\beta} dz
                =\mathbf1_{w>0} A^{-1-\beta}\,
                                   \mathrm B(1+\beta,-\beta) .
$$
相减得到 (6)。

## 用一小片轮廓下控半径亏损

令 $D(r_0^2)=J^*\mathbf1_{R\le r_0}J-\mathbf1_{R_1\le r_0}$。由[同阈值的谱序](../atlas/causal.md#三种半径)，$D\ge0$，并在 $R_1\le r_0$ 消失。按[压缩实投影公式](../coboundary/real.md#压缩实投影)及 (5)，
$$
 \|p_F i\iota\Psi\|^2
       =\int_{\mathbb R}dy\int_{s>y^2}ds\,
          \langle \mathscr R(i\Psi)(s,y,\cdot),
                  D(s-y^2)\mathscr R(i\Psi)(s,y,\cdot)\rangle .
                                                                    \tag{7}
$$
该公式对外楔交也适用，因[外抛物线的模群](../action/moment.md#无穷远不留权)有相同的半侧相位表示，楔模共轭保持半径，见[实结构](../atlas/limit.md#不必选择子列)。这两点正是半轴实投影证明所用的条件。

取 $1\le r_0=\sqrt{s-y^2}\le2$，$0\le y\le1/10$，令 $r=r_0 e^x$。把一次输入按等距乘 $r^d$，伸缩将 $D(r_0^2)$ 换成 $D(1)$。于是 (7) 的被积式除去 $(c_d')^2$ 为 $\|A_1 f_{r_0,y}\|^2$，其中
$$
 \begin{aligned}
      A_1&=\mathbf1_{R\le1}J\mathbf1_{x>0},\\
      f_{r_0,y}(x)&=\mathbf1_{x>0}\,r^d
             \left((r^2+y^2)^{-(1+d)/2}
                         -(r^2+(y-l)^2)^{-(1+d)/2}\right).
 \end{aligned}
$$
基本窗 $h(x)=e^{-x}\mathbf1_{x>0}$ 有
$\|A_1 h\|^2=\ell(1)/2$，由[贴边指数窗](../atlas/edge.md#真截锥的解析向量)。以下误差也含同一个 $\ell(1)$。对右半轴上 $f\in W^{1,1}$，以零延拓至左半轴，设
$$
          N(f)=\|f\|_1+\|f'\|_1+|f(0+)| .
$$
导数范数取在开右半轴。则
$$
                \|A_1 f\|^2\le\tfrac12\ell(1)\,N(f)^2 .             \tag{8}
$$
事实上从 $J f$ 减去正半径表示中的常向量函数 $\mathfrak u(i)f(x)$，不改变 $A_1 f$。在整个空间计差的平方范数，由[实边分解及 Poisson 方差](../atlas/causal.md#质量差与零半径)是
$$
 \int_{\mathbb R}
       \big(1-\|\mathfrak u(t)\|^2+\|\mathfrak u(t)-\mathfrak u(i)\|^2\big)
                                                  |\widehat f(t)|^2dt .
$$
由分部积分，$2\pi(1+t^2)|\widehat f(t)|^2\le N(f)^2$；括号按 $dt/(\pi(1+t^2))$ 的平均正是 $\ell(1)$，得 (8)。

在上述小片上
$$
                  N(f_{r_0,y}-r_0^{-1}h)\le\tfrac14 .
$$
确实第一项与 $r^{-1}$ 的差在 $x>0$ 至多为 $\frac58 y^2 r^{-3}$，导数至多为此上界的三倍，故在 $N$ 中付出小于 $0.02$。第二项的绝对值至多为 $\min(e^{-x},1/127)$，导数绝对值至多为原项，故在 $N$ 中至多付出 $(3+2\log127)/127<0.11$。因 $r_0^{-1}\ge1/2$，由 (8) 有 $\|A_1 f_{r_0,y}\|\ge\sqrt{\ell(1)/2}/4$。在这片正面积上积分即得 (2) 第一项。

最后 $\delta$ 是[质量差乘子](../atlas/causal.md#质量差与零半径) $b_o(t)$ 按 $|\widehat{e^x g_1}(t)|^2dt$ 的积分，这里的 $g_1$ 已在 $dx$ 坐标。由[高斯的 Schwarz–Pick 界](../copy/oscillator.md#对一枚温度导数的控制)，$e^{-|t|}\ell(1)\le b_o(t)\le e^{|t|}\ell(1)$ 且该权具有一阶指数矩，所以 $\delta\asymp_d\ell(1)$。这证明 (1)。
