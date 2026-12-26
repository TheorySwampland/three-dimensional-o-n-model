# 正半轴的真实粗标量与小盒平方均值

**研究推导，待复核。** 固定 GG 的 $\kappa,d,e$、锐窗与[有限体积配平中心](../diagonal/period.md)。沿用[高层小场事件](../diagonal/guard.md)的记号，
$$
 a_j=d5^{-j},\qquad g_j=e\sqrt{a_j},\qquad \ell_j=-\log g_j,
 \qquad \epsilon=a_N,\qquad n=5^N M .
$$
$t$ 表示在细格作用中另加 $\epsilon^2\sum_x t(x)\rho_x^2/2$。$Z_j$ 始终为[真实增广律的复标量](../diagonal/witness.md#正律上的径向读数)，从 $N$ 向下逐层用圆周键平均及独立圆高斯噪声生成，**不截断**。

## 结论

固定任意 $T\ge0$，允许逐站 $t(x)\ge -T$，没有上界。取 $N\ge h$，$h$ 充分大，$M$ 为该层充分大的容许偶边长。常数和门槛不依赖 $t$ 的上界。令 $Q$ 为高度 $h$ 上任意平移的格立方，边长 $u$ 按格步计。对 $1\le u\le \ell_h^b$，$b\ge3$ 任意固定，有
$$
  \boxed{\quad
     \left\|\frac1{|Q|}\sum_{q\in Q}|Z_h(q)|^2\right\|_{L^p(\mathbb P_t)}
       \le C\left(1+\frac p u\right),\qquad
                       1\le p\le c\ell_h^3 .
  \quad}                                                        \tag{1}
$$
边长的整数取整和任一固定倍数都允许。特别，$u=1$ 给出 $\|Z_h(q)\|_p\le C\sqrt p$，$1\le p\le c\ell_h^3$。下文 (12) 还有带自由标量首项的上界。

给定任意固定物理立方 $V$，在同一份真实历史上取以下要求的交。可以同时取[原守卫的八个方向](../diagonal/guard.md#闭盒中的读数)。

* 所有触及 $V$ 的闭 $d$ 盒通过原守卫 $A_B$，包括每层 $j\ge h$ 的标量上限 $C_0\ell_j^2$ 与粗面分割读数上限 $\ell_j^2$。可再取任一固定物理宽度的扩大，因而包括内部各实际窗口为一、面主角等于真粗曲率等条件。
* 每个 $h\le j\le N$，在 $V$ 内有键主角至多 $C_1g_j\ell_j^2$ 的共同实小规范。规范可逐层选择。
* 每个 $h\le j\le N$，所有与 $V$ 相交的边长 $\lceil\ell_j^b\rceil$ 的格立方 $Q$ 同时满足 $|Q|^{-1}\sum_{q\in Q}|Z_j(q)|^2\le C_2$。

则联合失败概率满足
$$
                \boxed{\quad \mathbb P_t(\text{失败})
                     \le C_V e^{-c\ell_h^3}=O_{m,V}(g_h^m)
                                  \quad (m>0).\quad}              \tag{2}
$$
在 (2) 中也可以要求边长在 $\lceil\ell_j^3\rceil$ 至 $\lceil\ell_j^b\rceil$ 的全部整数。估计按每层先取热力学极限、再送 $N\to\infty$、最后送 $h\to\infty$ 使用，允许 $t$ 随 $h$ 发散。统一性指失败概率对所有允许的质量表取上确界，不要求在一个耦合中同时对无穷多个质量实现事件。

**依赖。** 先由 G8 的双副本与 G30–G31 的径向序得到理想读数的比较 (5)。只在固定基线 $-T$ 使用 D24 的原守卫、D7 的单点尾及 G34 的内盒比较。两份高斯的旋转把内盒比较加强为 (9)，结合更粗守卫得到 (11)。最后由 (5) 和曲率尾把 (11) 传回所有更大质量的真实读数。整条半轴上都不需要有隙假设。

## 实面提升与角字符

在[原格径向规范](../lattice/maxwell.md#有限环面和方向)记键角为 $b_l$，整数面为 $m$，真面角为 $F_N=db+2\pi m$，$dm=0$。先定义实粗面角 $F_{j-1}=\mathcal Q_1 F_j$，其中 $\mathcal Q_1$ 对每个偏移取 $5\times5$ 的平行面和，再对 $125$ 个偏移取平均。于是
$$
    F_j=g_j X_j,\qquad
    X_j=5^{-(N-j)/2}\mathcal Q_{N-j}\mathfrak f,\qquad
    \mathfrak f=F_N/g_N .
$$
由[真粗面的闭性和收缩](../diagonal/reconstruct.md#局部小规范)及[逐站质量下的 Maxwell 界](../gauge/order.md#有限环面)，$F_j$ 闭，$(v,X_j)$ 为参数 $\|v\|_2$ 的中心次高斯。这里和下文都保留全部周期扇区。

修改[原来的键平均](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAv.lean#L48-L78)。从 $\widetilde U_N=e^{ib}$ 起，对高度 $j-1$ 的键 $l$ 和偏移 $v$，用高度 $j$ 的有向面链 $S_{l,v}$ 填充源码的 $\mathrm{loop}$。可将块角点到偏移点的三段路径沿键方向扫过五格，平行段不给面积，所用面数至多 $60$，都在两个端点块中。设 $R_l$ 为从角点起的五步直路，取
$$
  \widetilde U_{j-1}(l)=\widetilde U_j(R_l)
      \exp\left(\frac{i}{125}\sum_v\langle S_{l,v},F_j\rangle\right).
                                                                  \tag{3}
$$
用这些键和同一噪声生成 $\widetilde Z_j$。

理想键的面环量精确为 $\exp(i F_j)$。归纳时，绕粗面四边把固定偏移的 $S_{l,v}$ 按取向相加，边界中的树路相消，余下偏移方圈与角点方圈之差。与两个 $5\times5$ 方片之差相比只多一条局部闭面链，在坐标盒内是三链的边界，和 $F_j$ 的配对为零。角点直路的乘积正补回角点方片的环量，故 (3) 给下一层的结论。这里的局部盒可以跨周期缝，按整数坐标提升即可。

在一固定物理扩大盒内，若所有 $j\ge h$ 的 $|F_j|\le 1/100$，则每个填面的和都在主支内部。由细到粗，真实与理想键、标量在内盒的全部这些层上逐项相等。递推所用支撑只需在所读粗站点或粗键端点的后代块中，取固定扩大即够。由次高斯界，例外概率至多
$$
          C_V\sum_{j=h}^N a_j^{-3}\exp(-c/g_j^2)
                            \le C_V\exp(-c'/g_h^2).                \tag{4}
$$
这一比较只需真曲率，不读标量。

## 理想模长的乘积序

对于任意有限个层、站点与非负整数 $k_i$，在同一有限环面有
$$
   t\le t'\quad\Longrightarrow\quad
   \mathbb E_{t'}\prod_i|\widetilde Z_{j_i}(x_i)|^{2k_i}
             \le \mathbb E_t\prod_i|\widetilde Z_{j_i}(x_i)|^{2k_i}.
                                                                    \tag{5}
$$
证明需要混合的角字符。固定所有 $\rho$，跳跃系数为 $J_l=\rho_x\rho_y$。对
$$
        Y=\langle k,b\rangle+\langle v,F_N\rangle,
                \qquad k\in\mathbb Z^{\text{键}},\quad v\in\mathbb R^{\text{面}}
$$
有 $\mathbb E_\rho\cos Y\ge0$，且对每个 $J_l$ 不减。

具体地，在[双副本的和差变量](../gauge/duplicate.md#和差核)中，两份键角由 $B+C,B-C$ 折回，整跳吸收到两份面整数中。令 $m_+,m_-$ 为换标后两整数表的和差，它们闭且同奇偶。写
$$
     y(B,m_+)=\langle k,B\rangle+
                          \langle v,dB+\pi m_+\rangle .
$$
两份 $Y$ 模 $2\pi$ 分别为 $y(B,m_+)\pm y(C,m_-)$，这里必须用 $k$ 的整数性。给定共同奇偶表，Maxwell 权已分离为两份相同的函数。展开 $\exp(2\sum_l J_l\cos B_l\cos C_l)$，每项是非负系数乘两份相同的余弦单项式。单项式和单份权在 $(B,m_+)\mapsto(-B,-m_+)$ 下不变，所以插入第一副本的 $\cos Y$ 后每项给实平方，正弦积分为零。再对 $J_l$ 求导，得到 $\operatorname{Cov}_\rho(\cos Y,\cos b_l)$，即两个副本差的乘积期望的一半。两差相乘给两份相同的 $\sin y(B,m_+)\sin B_l$ 乘正系数，仍为平方。这补上了[纯面字符比较](../gauge/return.md#径向序给联合比较)中的整数键项。

在径向规范下，$\widetilde Z_N=\rho$。逐次使用 (3)，各理想键及树路相位都是上述 $e^{iY}$，因为只有角点直路累加原键的整数系数，圈的平均只加实面系数。每个理想标量是原半径和各层噪声的线性组合，系数为正实数乘这种相位。展开 (5) 的乘积，积分每枚圆高斯噪声时只有正反次数相等的项留下，因子为正的阶乘。余项取角平均，得到关于半径的非负单项式乘 $\mathbb E_\rho\cos Y$ 的正组合。它逐坐标不减，由[径向 FKG 序](../gauge/limit.md#热场的全律)即得 (5)。无界读数可先截断已作角平均的非负递增函数，有限体积的四次势给各阶可积性。恢复原标量相位只旋转各层相应噪声，不影响模长的联合律。

## 逐层失败与未截断矩

以下基线取固定的 $t=-T$，记为 $\mathbb P_*$。先证明
$$
  \sup_q\big(\|Z_h(q)\|_{L^p(\mathbb P_*)}
        +\|\widetilde Z_h(q)\|_{L^p(\mathbb P_*)}\big)
          \le C\ell_h^2,\qquad 1\le p\le c_0\ell_h^3 .             \tag{6}
$$
若只对最细场用三角不等式，粗值会多出 $5^{(N-h)/2}$，去格距时无法使用。

对一枚高度 $h$ 的站点，记 $M_j$ 为它在高度 $j$ 的全部后代中真实与理想标量模长的最大值，$U_j$ 为同处一步噪声的模长最大值。令 $E_j$ 为 $M_j\le C_0\ell_j^2$，且 $j<N$ 时 $U_j\le\ell_j^2$。由[原单盒守卫](../diagonal/guard.md#结论)、(4) 及噪声的直接尾界，
$$
                \mathbb P_*(E_j^c)\le C e^{-c\ell_j^4}.
$$
所读的后代始终在固定物理盒内，噪声每级至多 $5^{3(j-h)}$ 枚。到 $j=N$ 时，实际和理想都是原半径，由[细格单点高斯尾的有限体积证明](../diagonal/density.md#零背景的常模和涨落)得到 $\|\rho_x\|_r\le C\sqrt r$。该证明只要求势中二次系数为 $O(\kappa g_N^2)$ 和 $\kappa g_N^2n^3\ge1$，前者由[反项上界](../diagonal/counterterm.md#由局部相互作用限制二次系数)及固定 $T$ 给出。故 $E_N$ 同样有上述尾界，且
$$
         \|M_N\|_{2p}\le C\sqrt{p+\ell_N},\qquad
         \|U_j\|_{2p}\le C\sqrt{p+\ell_j}
$$
由对单点高斯尾求并后积分得到。

逐层用 $M_j\le\sqrt5 M_{j+1}+U_j$，遇 $E_j$ 即停。放大指示函数，得到
$$
 M_h\le C_0\ell_h^2+
   \sum_{j=h+1}^N 5^{(j-h)/2}C_0\ell_j^2\mathbf1_{E_{j-1}^c}
   +\sum_{j=h}^{N-1} 5^{(j-h)/2} U_j\mathbf1_{E_j^c}
   +5^{(N-h)/2} M_N\mathbf1_{E_N^c}.
$$
由 Hölder，常数项以外每项的 $p$ 次范数至多 $C(\ell_j^2+\sqrt p)\exp(C(j-h)-c\ell_j^4/p)$。取 $c_0$ 充分小，因 $\ell_j=\ell_h+(j-h)\log(5)/2$，指数至多 $-c'\ell_j$，求和得 (6)。各层守卫同时用到时，在固定 $N$ 只需把体积门槛取有限次最大值。

## 内盒的完整高斯比较

仍只在基线工作。简记 $a=a_h$，$g=g_h$，$l=\ell_h$。取[内盒比较](../gauge/cavity.md#尺度)的
$$
      R=a^{-1/1000},\qquad L=\lceil R^8\rceil,\qquad
      B=5^r\asymp R^4,\qquad D=[-L,L]^3\cap\mathbb Z^3.
$$
平移内盒使待测小盒在 $[-B,B]^3$。可在待测小盒旁选一枚与粗化网格对齐的 $B$ 块 $\Lambda\subset[-2B,2B]^3$。只需 $h-r\ge c h$ 与 $\ell_{h-r}\asymp l$，由以上选取成立。

先设 $h<N$。按[固定外部下的密度](../gauge/cavity.md#一份固定外部下的密度)，取只由键决定的小规范，在 $D$ 上用旋转后的 $Z=Z_h$。引用该页 (3) 的对数比较和[去误差的正律](../gauge/cavity.md#不对截断高斯作归一化下界)，记
$$
       d\mathbb Q=\mathcal N^{-1} W\Xi(Z)e^{-E}\,d\mathbb P_*,
       \quad
       \Xi=\prod_{q\in D}\chi(Z_q/l^3),
       \qquad |E|\le C a^{1/4} .                                  \tag{7}
$$
其中 $W$ 含外部限制和无违反因子，$0\le W\le1$。有 $\mathbb P_*(W\Xi\ne1)\le C e^{-c l^4}$。确实[正活动积分的守卫](../gauge/boundary.md#只保留一份无违反的权重)在固定扩大盒成立，[实小规范的概率](../diagonal/bulk.md#开边界盒)取阈值 $C g l^2$，$\Xi$ 在原守卫内也为一。三项只用原守卫与真曲率尾。$E$ 的界在 $|Z_q|\le 2l^3$ 的整个改变域上成立，因此也覆盖 $\Xi$ 的一次导数支撑。$\mathcal N$ 趋一，$\mathbb Q$ 对原律密度有界，在 $W\Xi=1$ 上反向密度也有界。

以 $w$ 表示内盒比较中固定的外部变量。给定 $w$，$Z_D$ 的条件律为
$$
       \frac{\Xi(z)\,d\Gamma_m(z)}{\Gamma_m(\Xi)},\qquad
       \Gamma_m=\mathcal N_{\mathbb R}(m,C_D\oplus C_D).           \tag{8}
$$
用[自由软钉核](../gauge/green.md#限制盒和条件均值) $A,C_D$，按两实分量读，$Am=0$ 于 $D$，$m$ 在 $D$ 外为小规范下的标量表，在固定物理邻域以外取零，满足 $\|m\|_{\infty,D^c}\le C l^2$。$\xi=Z_D-m_D$。

**最细层。** 当 $h=N$，以 $A=\mathcal L$、$C=G$ 取代软钉核，$C_D$ 是 Dirichlet 逆。格林核界和调和梯度界仍由[同一证明](../gauge/green.md#限制盒和条件均值)给出，所用条件是核衰减、二次型界及 $G$ 的一二阶差分界。恢复原复标量相位，给定全部键、整数及盒外标量，$Z_D$ 有普通复 Lebesgue 密度。键的实小规范和盒外限制仍用前述选择，不需无违反因子。把涉及 $D$ 的梯度作用换成普通梯度，并去掉单站势，差的振幅至多
$$
         C L^3\big(g l^8+g^2 l^{12}\big)\le C a^{1/4}.
$$
这里每条键角为 $O(g l^2)$，势的二次及四次系数为 $O(g^2)$。故 (7)–(8) 同样成立。细格守卫的单点尾已在 (6) 中给出。

**旋转两份高斯。** 以 $\mathbb Q_w$ 表外部边缘。则在外部和内盒的联合空间上
$$
       \left\|\mathbb Q_{w,Z_D}-\mathbb Q_w(dw)\Gamma_{m(w)}(dz)
                         \right\|_{\rm TV}\le C e^{-c l^4}.        \tag{9}
$$
取 $X,Y$ 为两份独立中心高斯，协方差 $C_D\oplus C_D$。置 $X_\theta=X\cos\theta+Y\sin\theta$。$X_\theta$ 和 $\partial_\theta X_\theta$ 仍是独立同律的两份。由 Jensen 和 $0\le\theta\le\pi/2$ 上的积分，逐实坐标记导数 $\partial_i$，
$$
 \begin{aligned}
 \Gamma_m|\Xi-\Gamma_m\Xi|
 &\le \mathbb E|\Xi(m+X)-\Xi(m+Y)|\\
 &\le C\sum_i\Gamma_m|\partial_i\Xi| .
 \end{aligned}
$$
最后一步只用 $C_D$ 的一致对角上界。将右侧除以 $\Gamma_m\Xi$ 后对 $\mathbb Q_w$ 积分，**分母恰好抵消**。按 (7)–(8) 的未归一积分，得到
$$
       \int\frac{\Gamma_m|\partial_i\Xi|}{\Gamma_m\Xi}
                 \,d\mathbb Q_w
       =\mathcal N^{-1}
          \mathbb E_* W e^{-E}|\partial_i\Xi|
       \le C\mathbb P_*(|Z_{q(i)}|\ge l^3)
       \le C e^{-c l^4}.
$$
光滑非负的 $\Xi$ 在零点导数为零，故无须为 $\Gamma_m\Xi$ 取逐外部的下界。坐标数 $O(L^3)$ 由指数吸收，得 (9)。$a^{1/4}$ 只进入相对密度，从未作为总变差的加性误差乘上高次单项式。

## 更粗块压低调和项

由 (9) 和 $C_D\preceq C|_{D\times D}$，除去 $\mathbb Q$ 概率 $C e^{-c l^4}$，同时有
$$
    \max_{q\in D}|\xi_q|\le C l^2,\qquad
    \left|\frac1{|\Lambda|}\sum_{q\in\Lambda}\xi_q\right|
                                        \le C l^2 B^{-1/2}.
$$
第一式对高斯尾取并，第二式用 $|C(x)|\le C'/(1+|x|)$ 给出块均值每实分量的方差为 $O(B^{-1})$。此时 $\|m\|_\infty\le C l^3$，因 $\mathbb Q$ 下 $D$ 上 $|Z_q|\le2l^3$。由[调和梯度界 (4)](../gauge/green.md#限制盒和条件均值)，$\tfrac14 D$ 内 $|\nabla m|\le C l^3/L$。

在 (7) 中尚未用到从 $h$ 向更粗层生成的噪声，继续按原核取样。按[合并块的相位和噪声](../gauge/cavity.md#由一个更粗块压低外部均值)，$\Lambda$ 给出的真实粗值在一个共同相位下为
$$
    Z_{h-r}=\sqrt B\frac1{|\Lambda|}\sum_{q\in\Lambda}e^{i\theta_q}Z_q+\zeta,
       \qquad |e^{i\theta_q}-1|\le C B g l^2 .
$$
噪声 $\zeta$ 给定高度 $h$ 时为方差一致有界的圆高斯。$B g l^2=o(1)$，沿这 $r$ 步可用同一局部小角比较。由 $\mathbb Q$ 对真实律有界的密度和 $h-r$ 处的原守卫，除去同阶小概率，$|Z_{h-r}|+|\zeta|\le C l^2$。减去 $\xi$ 的块均值，沿用调和梯度界，得到
$$
 \mathbb Q\left(
      \sup_{q\in[-B,B]^3}|m(q)|>
       C\big(l^2 B^{-1/2}+Bg l^5+l^3 B/L\big)\right)
                          \le C e^{-c l^4}.                       \tag{10}
$$
括号内的上界趋零。这一步从真实较粗历史读取低频，没有要求盒外数据逐配置使内部均值小。

## 高矩与正半轴

记 $H_Q(z)=|Q|^{-1}\sum_{q\in Q}|z_q|^2$。先在 (9) 的完整高斯上估计 $H_Q(\xi)$。每实分量限制在 $Q$ 的协方差特征值 $\lambda_i$ 满足
$$
           \sum_i\lambda_i\le C u^3,\qquad
           \max_i\lambda_i\le C u^2 .
$$
前者由对角界，后者由 $C_D\preceq C|_{D\times D}$ 和 $C$ 限于 $Q$ 的绝对行和界。两个实分量合计，取充分小的固定 $c_1>0$，
$$
     \mathbb E_{\rm G}e^{c_1 u H_Q(\xi)}
        =\prod_i(1-2c_1\lambda_i/u^2)^{-1}\le e^{C u}.
$$
故 $\mathbb P_{\rm G}(H_Q(\xi)>C'+x)\le e^{-c_1 u x}$，$x\ge0$，并有 $\|H_Q(\xi)\|_p\le C(1+p/u)$。

由 (10) 可先去掉 $\sup_Q|m|>1$，再用 (9) 比较截在 $4l^6$ 的 $H_Q(Z)$ 的 $p$ 次幂。此截断在 $\mathbb Q$ 下恒等。在完整高斯中 $\sup_Q|m|\le1$ 时有 $H_Q(Z)\le2+2H_Q(\xi)$。故
$$
   \|H_Q(Z)\|_{L^p(\mathbb Q)}
              \le C(1+p/u)+C l^6 e^{-c l^4/p}.
$$
从 $\mathbb Q$ 回到 $\mathbb P_*$，在 $W\Xi=1$ 上只付有界的乘法因子。其余部分的 $p$ 次范数用 (6) 的 $4p$ 阶和 Hölder，至多 $C l^4 e^{-c l^4/p}$。再用 (4) 和 (6) 将 $Z$ 换成 $\widetilde Z_h$，代价更小。于是
$$
   \boxed{\quad
   \|H_Q(\widetilde Z_h)\|_{L^p(\mathbb P_*)}\le C(1+p/u),
             \qquad 1\le p\le c_2 l^3 .
   \quad}                                                         \tag{11}
$$
取 $c_2\le c_0/4$，因为 $l^4/p\ge l/c_2$，所有对数幂余量都可吸收。

整数 $p$ 时，$H_Q^p$ 展开有正系数，由 (5) 将 (11) 原样传给 $\mathbb P_t$。其它 $p$ 取上整并缩小 $c_2$。最后还须控制曲率例外上的**真实**未截断高矩。固定一站，记 $D_j'$ 为它的高度 $j$ 后代中有真实与理想标量不同。由 (4) 有 $\mathbb P_t(D_j')\le C e^{-c/g_j^2}$，且 $D_N'$ 为空。记 $M'_j$ 为后代理想模长的最大值。逐级遇到一致即停，得
$$
       |Z_h(q)|\le |\widetilde Z_h(q)|
       +\sum_{j=h+1}^{N} 5^{(j-h)/2}M'_j\mathbf1_{D_{j-1}'}
       +\sum_{j=h}^{N-1} 5^{(j-h)/2} U_j\mathbf1_{D_j'} .
$$
由已传递的 (11) 在 $u=1$ 时的结论，$\|M'_j\|_{2p}\le C 5^{3(j-h)/(2p)}\sqrt p$，$p\le c_2 l^3$。如 (6) 用 Hölder，两个和的 $p$ 次范数总计至多
$$
   C\sum_{j=h}^{N}
        (1+\sqrt p+\sqrt{\ell_j})
        \exp\big(C(j-h)-c/(p g_j^2)\big)
             \le C\exp(-c'/(p g_h^2)).
$$
只在 $D_h'$ 上取差时，首项的贡献也有同样上界。于是 $\|Z_h(q)-\widetilde Z_h(q)\|_p$ 满足该界，对所有 $t\ge-T$ 一致。用 Cauchy–Schwarz 比较模平方再求平均，缩小一次 $c_2$ 即得 (1)。

## 保留自由标量首项

记 $s=5^{N-h}$，$C_s$ 为[自由软钉标量的单实分量协方差](../gauge/green.md#粗协方差和插值)，约定 $C_1=G$。在 (1) 同一范围内，存在固定 $\eta>0$ 使
$$
   \boxed{\quad
     \|H_Q(Z_h)\|_{L^p(\mathbb P_t)}
         \le 2 C_s(0)+ C\,p/u+C a_h^\eta .
   \quad}                                                        \tag{12}
$$
确实 $C_D|_{Q\times Q}\preceq C_s|_{Q\times Q}$ 给出 $\mathbb E_{\rm G}H_Q(\xi)\le 2C_s(0)$，并由特征值逐项比较得
$$
        \sum_i\lambda_i^2
               \le\sum_{x,y\in Q}|C_s(x-y)|^2\le C u^4 .
$$
故前述高斯乘积扣去均值后，对数至多 $C u^{-4}\sum_i\lambda_i^2\le C$，用 $-\log(1-x)-x\le 2x^2$ 于 $0\le x\le1/2$。由尾积分，$\|(H_Q(\xi)-2C_s(0))_+\|_p\le Cp/u$。在 (10) 的好事件上有 $H_Q(Z)^{1/2}\le H_Q(\xi)^{1/2}+O(a^{1/1000})$，可对右侧取 $2p$ 次范数。由 (7) 在 $W\Xi=1$ 上的反向密度至多 $1+O(a^{1/4})$。其余各项与 (11) 一致，$l^C e^{-c l^4/p}=O(a^\eta)$ 对足够小的固定 $\eta$ 成立，故保留首项系数。传递到较大质量只用整数次的原 $H_Q$，没有对中心化读数使用单调性。对实数 $p$ 取上整至多把 $p/u$ 项的常数加倍。

## 同一物理盒内的全部高度

取 $p=\lfloor c\ell_j^3\rfloor$。由 (1)，当 $u\ge\ell_j^3$ 时 $H_Q$ 的 $p$ 次范数有统一上界，用其两倍作阈值。单点则用 $u=1$，模长的 $2p$ 次范数为 $O(\ell_j^{3/2})$，低于原守卫阈值 $C_0\ell_j^2$ 的一半。每个事件的失败概率至多 $C e^{-c\ell_j^3}$。粗面分割读数和盒内小规范依[闭盒分割](../diagonal/guard.md#闭盒中的读数)及[局部实势](../diagonal/reconstruct.md#局部小规范)取阈值 $\ell_j^2$，只需真曲率次高斯界和 (4)，单层代价至多 $C_V e^{-c\ell_j^4}$。反射网格可先反射整份质量表，仍满足同一下界。在固定扩大盒内，每级仅有 $O_V(a_j^{-3}(1+\ell_j^b))$ 份站点、小盒和面条件，向上求和即 (2)。同理允许固定多项式于 $a_h^{-1}$ 的物理边长增长，只需在各层先取足够大的环面。

若只要失败概率小于 $g_h$ 任意幂，可取任意 $u_j/\ell_j\to\infty$，$u_j\le C\ell_j^b$，并将盒上界降为 $2C_{5^{N-j}}(0)+o(1)$。取 $p_j=\lfloor\min\{c\ell_j^3,\sqrt{u_j\ell_j}\}\rfloor$，则 $p_j/\ell_j\to\infty$ 且 $p_j/u_j\to0$。在 (12) 的右侧再乘 $1+\sqrt{\ell_j/p_j}$ 作阈值，单盒代价至多 $\exp(-c'\sqrt{p_j\ell_j})$，仍可对全部高度和位置求并。这里给出的是单侧上界。

若质量齐次，对原来的 $A_B$ 仍可直接用[反射复制 (5)](../diagonal/guard.md#反射复制)，得到 $\mathbb P_t(\bigcap_B A_B)\ge\exp(-C M^3 e^{-c\ell_h^3})$。此处只复制原闭盒内的读数，跨盒小立方不参加复制。若改用冻结中心，按[每层配平中心收敛](../diagonal/period.md#结论)，在每个固定 $N$ 取 $M$ 足够大，中心差以 $\epsilon^2$ 为单位至多一。先将基线降至 $-T-1$ 即可沿同一类容许环面使用全部上界。这里没有对无界质量变化下的活动积分作小场展开。

所有概率界都可直接取所述顺序的上极限。若抽取粗读数的联合弱极限，可连同真实键、模长和面分割读数本身一起抽取。任意有限高度、有限位置的弱极限保留 (1) 及 (2)，因为非负矩用下半连续性，成功条件是闭集，存在小规范的条件也由有限个站相位的紧性给出闭集。再按高度递增取交即可。这样处理不必在极限律上把主支不连续的变换重新作用于细数据，也不要求这些辅助变量的聚点唯一。
