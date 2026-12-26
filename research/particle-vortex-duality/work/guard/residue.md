# 在含白噪声的磁场极限中读出整格正场刚度

**研究推导，待复核。** 临界三维最近邻自由 XY，标准柱曲率一致有界。令 $H_s=1/\sqrt{s^3X_s}$，其中 $X_s$ 为零场点积二点的立方盒和。取一条零场磁窗共同收敛列
$$
            \Phi_s=H_s\sum_x (\cos\theta_x,\sin\theta_x)\,\delta_{x/s}
                             \ \Longrightarrow\ \Phi .
$$
不要求伸缩律、排除高斯接触或流窗已经收敛。由[磁场的簇分解](../../../ising-to-o-n/work/os/disintegration.md)，可写
$$
             \Phi=\Psi+\sqrt\alpha\, W,\qquad
             K=\alpha\delta_0+k(y)\,d^3 y .
$$
这里 $W$ 为独立的标准双分量白噪声，$K$ 是单分量二点的位移测度，$k\ge0$ 为可积于紧集的密度，$\Psi$ 的二点没有接触。以下仅用磁场决定实际正场的各项极限。特别地，给[短距非接触项的强场增压](../../../ising-to-o-n/work/os/pressure.md)同时加上整格横向位移与刚度的结论。

## 固定物理剂量

用格点齐次磁增压 $p$、磁化 $M=p'$、横向核 $K_h(x)$、刚度 $\rho(h)$。沿原列，不再取子列，对每个 $t>0$ 有
$$
 \boxed{\begin{aligned}
          s^3 p(t H_s)&\longrightarrow P(t),\\
          \frac1{X_s}\sum_x K_{tH_s}(x)\delta_{x/s}
                           &\longrightarrow K_t,\\
          \chi(t H_s)/X_s &\longrightarrow \int K_t=P'(t)/t,\\
          s\rho(t H_s)&\longrightarrow
                       R(t)=\frac{t^2}{2}\int y_1^2\,dK_t(y).
 \end{aligned}}                                                     \tag{1}
$$
$\chi(h)=M(h)/h$。压强可在紧正区间任意固定阶求导，$M'(t H_s)/X_s\to P''(t)$。测度在有二阶矩的弱收敛意义下取极限，四行关于 $t$ 均局部一致。各项只由 $\Phi$ 的律决定，且
$$
       \alpha\delta_0\le K_t\le K,\qquad
           K_t(\{0\})=\alpha,\qquad
           K_t(\{|y|_\infty>r\})\le C/(t^2 r^3) .
                                                                    \tag{2}
$$
记
$$
             P_*(t)=P(t)-\alpha t^2/2,\qquad
             K_t^*=K_t-\alpha\delta_0,\qquad B(t)=\int K_t^* .
$$
三者由 $\Psi$ 独自决定。若 $k$ 不恒为零，则 $R(t)>0$ 对所有 $t>0$ 成立。若 $k=0$，则 $R(t)=0$ 且有[任意非齐次正背景中的解耦](plateau.md)。

## 两种长度

设 $k$ 不恒为零。写
$$
         L(r)=\int_{[-r,r]^3} k(y)\,d^3y,\qquad
                        t^2 r(t)^3 L(r(t))=1 .
$$
$L$ 连续不降，$L(r)>0$ 于所有 $r>0$，见[非接触短距质量](../../../ising-to-o-n/work/os/pressure.md)。因此 $r(t)$ 唯一，随 $t$ 从零增至无穷，由无穷降至零。对所有 $t>0$，$r=r(t)$，有
$$
 \boxed{\qquad
          P_*(t)\asymp t^2 B(t)\asymp r^{-3},\qquad
                   R(t)\le C/r .
       \qquad}                                                       \tag{3}
$$
更精确地，对任一列 $t_j>0$，记 $r_j=r(t_j)$。则
$$
 \boxed{\qquad
       r_j R(t_j)\longrightarrow0
        \quad\Longleftrightarrow\quad
       \frac{L(b r_j)}{L(r_j)}\longrightarrow1
                        \quad\text{对每个固定 }b>0 .
       \qquad}                                                       \tag{4}
$$
特别，若 $L(r)\asymp r^\lambda$ 于小 $r$、$\lambda>0$，则
$$
                  R(t)\asymp t^{2/(3+\lambda)}\qquad(t\to\infty)
$$
即使 $\alpha>0$ 也成立。无论原来的接触系数大小，
$$
       \lim_{t\to\infty}\int K_t=\alpha,\qquad
       \lim_{t\to\infty}P(t)/t^2=\alpha/2,\qquad
                          R(t)=o(t^{2/3}) .
$$
这里先沿格距列取 (1)，未作任意对角的剂量极限。

## 整格极限由局部加场确定

对边长 $D>1$ 的立方体 $Q$，记 $\mathbf1_Q$ 为其指标。固定 $D,t$，$t\Phi_s^1(\mathbf1_Q)$ 的指数矩及任意固定次导数均趋于相应连续量。指标可用光滑函数逼近，边缘薄层的二阶矩由固定倍盒和及层体积控制，高矩由 Wick，见[磁场的统一矩](../../../ising-to-o-n/work/os/field.md)。由[正场方块压强 (1)](../../../ising-to-o-n/work/xy-cft/screen/equation.md#结论)，
$$
            P(t)=\lim_{D\to\infty}D^{-3}
                    \log E e^{t\Phi^1(\mathbf1_Q)}
$$
存在，且格点齐次值与左式在固定 $D$ 下的格点方块版本相差至多 $C_T/D$，对 $0<t\le T$ 一致。这里原格分块取 $R\sim Ds$、$l=s$，$H_s\sqrt{V_s}$ 有界，不要求全格距磁极限。故有 (1) 首式。Lee–Yang 给正半平面无零点，取在正实轴为实的分支。在固定紧正区间周围对数实部由最大实场的对数增压上盖，$s^3$ 倍后仍有界，见[磁压强的本尺度上界](helical.md#一处尺度给两个全域上界)。于是圆盘实部估计和正常族给所述导数收敛。对 $\Psi$ 的同一公式恰为 $P_*$，故它是偶凸函数，且
$$
              P_*(t)\ge |Q|^{-1}\log E e^{t\Psi^1(\mathbf1_Q)}
                                                                    \tag{5}
$$
对任一立方体成立。这里用格点方块增压不超过体积乘齐次增压，再扣除精确的白噪声项。

对任一固定紧支测试 $f,g$，先在只给方块 $Q_D=[-D,D]^3$ 加第一轴场的模型中读横向协方差。格距极限为
$$
                  \frac{E[\Phi^2(f)\Phi^2(g)
                                e^{t\Phi^1(\mathbf1_{Q_D})}]}
                       {E e^{t\Phi^1(\mathbf1_{Q_D})}} .
$$
此处 $\Phi^2$ 表第二分量。用 $u=t H_s\mathbf1_{sQ_D}$，$v=t H_s\mathbf1_{(sQ_D)^c}$，横向核随场下降，且由 Ward 和磁化单调性有
$$
     0\le t H_s\sum_{j\in sQ_D}[K_u(i,j)-K_{u+v}(i,j)]
                \le t H_s\sum_{j\notin sQ_D} K_{tH_s}(j-i) .
$$
对支在 $Q_{D/2}$ 内的固定测试，乘 $H_s^2$ 并求和后，误差至多为 $C_{f,g}/(t^2 D^3)$，由[横向位移尾 (5)](../../../ising-to-o-n/work/xy-cft/screen/equation.md#内点与横向尾)。故送 $D\to\infty$ 得整格协方差的极限，由全部 $f,g$ 唯一确定其位移测度。确实在固定紧区的位移测度质量有界，按原格平移和 Riemann 和差，每个聚点都给上述极限，取一枚窗为靠近原点的单位质量逼近即可辨认测度。局部加场时的纵色指数不含第二色白噪声，故去掉 $\alpha\int fg$ 后完全由 $\Psi$ 决定。

逐格 $2K_{tH_s}\le G$，故 $K_t\le K$。同时 $2K_{tH_s}\ge G-M(t H_s)^2$，见[带场横色夹逼](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)。$M(t H_s)\le C_t a_s$，误差除以 $X_s$ 后在半径 $\epsilon$ 内至多 $C_t\epsilon^3+o(1)$。于是 (2) 的原点原子精确等于 $\alpha$。同一尾界给 (2) 末式及二阶矩的一致可积。按 Ward 和位移二阶矩公式得到 (1) 的后两行。测度收敛局部一致也可直接用单调性。格点 $K_{tH_s}$ 对 $t$ 逐项不增，总和归一后在正段上一致趋于连续函数 $P'(t)/t$，故各测试的变化被总质量变化上盖。有二次增长时再用尾界截断即可。

## 扣去接触以后的响应

令 $r=r(t)$，在 (5) 中取边长 $4r$ 的块。$\Psi^1(\mathbf1_Q)$ 关于零对称，方差至少 $c r^3 L(r)$，因为可把第一点限在中心边长 $2r$ 的块中，保留第二点与它的最大范数距离不超过 $r$。由 $t^2r^3L(r)=1$，得 $P_*(t)\ge c/r^3$。另一方面，按凸性及 (1)、(2)，
$$
        P_*(t)\le tP_*'(t)=t^2 B(t)
           \le t^2 L(r)+C/r^3\le C'/r^3 .
$$
这给 (3) 前半。该下界也保证 $K_t$ 的质量不能全在原点，故由立方对称及 (1) 有 $R(t)>0$。二阶矩在 $Q_r$ 内用 $C r^2 L(r)$ 控制，外部按 (2) 分档得 $C/(t^2 r)$，得 (3) 后半。

若 (4) 右边成立，在 $Q_{\delta r_j}$ 内以 $K_{t_j}^*\le k(y)d^3 y$ 得 $r_j R(t_j)$ 的贡献至多 $C\delta^2$，在 $Q_{A r_j}$ 外至多 $C/A$。两者之间至多
$$
           C A^2\frac{L(A r_j)-L(\delta r_j)}{L(r_j)}\to0 .
$$
反向需排除[非接触质量](../../../ising-to-o-n/work/os/pressure.md)的比例增长却主要只出现在强场已压掉的部分。若沿一条子列有固定 $\delta<1$、$c>0$ 满足
$$
                     L(r_j)-L(\delta r_j)\ge c L(r_j),
$$
直接选更大固定倍数的场强并不能保证 $K_{t_j}^*$ 在此环中保留质量。改用**较小**剂量 $t'=a t_j$，$0<a<1$ 固定。证明下列更强的近场比较，
$$
                    0\le k(y)\,d^3 y-K_{t'}^*
                          \le C [P_*'(t')]^2\,d^3y .               \tag{6}
$$
格点带场的两点积不低于零场值。但直接扣除白噪声时，两枚磁化的乘积会带入接触均值。为此把两枚测量窗周围的原有背景先撤去。具体地，取两枚直径至多 $l$ 的测量窗，包在互离的边长 $2l$ 块 $U,V$ 中，背景为 $t'\mathbf1_{Q_D\setminus(U\cup V)}$。不需添加实际探针，直接在此背景应用
$$
             G(i-j)-2K_{\rm bg}(i,j)\le m_{\rm bg}(i)m_{\rm bg}(j).
$$
对测量窗求和后送格距。两窗内背景现为零，故磁化余下项是 $\Psi$ 的实际均值。它由 $P_*'(t')$ 乘窗积分上盖。确实对紧区非负纵场表 $a$，从 $\Phi$ 的对数生成函数扣去 $\alpha\|a\|_2^2/2$，所得一阶响应仍随背景增加而不减。对分离窗由格点 Ginibre 直接得到，白噪声引起的混合二阶导数为零。对有重叠的非负窗，先取一套共用的半开方块分割，在每块上都取常数。不同块之间的协方差非负，可把块稍向内收缩，用分离窗结论，再按两份场的二阶逼近及指数矩送回，背景保持原样。相同块的对角项是方差，因而也非负。把分割细化即得所需的单调性。将背景扩大到全格均匀剂量 $t'$，取极限即给 $P_*'(t')$ 的上盖。末步用[方块内点误差 (2)](../../../ising-to-o-n/work/xy-cft/screen/equation.md#内点与横向尾)在固定紧支上送 $D\to\infty$，再扣除 $\alpha t'$。

还要恢复在 $U,V$ 内撤去的背景。在原格，按逐路削弱公式，给现有背景另加 $w=t'H_s\mathbf1_{s(U\cup V)}$，任一横向开路质量的下降比例至多
$$
       1-\frac{Z({\rm bg})}{Z({\rm bg}+w)}
           \le C_{t'} l^3+o(1) .
$$
确实余振幅图加场增压非负，原图增压至多 $M(t'H_s)\sum w_i$，且 $M(t'H_s)\le C_{t'}a_s$。此处先固定 $t'$，上界常数允许依赖它。故撤场造成的两窗横色误差至多 $C_{t'}l^3$ 乘原零场核。对任意两张分离的紧支窗按边长 $l$ 切块逐对应用，汇总误差仍只增加同一比例。送 $l\downarrow0$ 及 $D\to\infty$，得到两组不交窗上的 (6)，再由无原点质量延至全部位移。

现在记 $A=r(t')/r_j\ge1$。用下节的**扣除接触后的滑动红外界**
$$
                       L(A r)\le C A^2 L(r)\qquad(A\ge1),          \tag{7}
$$
再用 $t'=a t_j$ 及两份长度的定义，有
$$
          a^{-2}A^{-3}=L(r(t'))/L(r_j)\le C A^2,\qquad
                                         A\ge c_0 a^{-2/5}.
$$
因此由 (3)，
$$
      \frac{P_*'(t')}{\sqrt{L(r_j)/r_j^3}}
          =\frac{t'B(t')}{t_j L(r_j)}
             \le C a^{-1}A^{-3}\le C' a^{1/5}.                     \tag{8}
$$
取 $a$ 充分小，由 (6) 得
$$
                      K_{a t_j}^*(Q_{r_j}\setminus Q_{\delta r_j})
                                                \ge c L(r_j)/2.
$$
故 $r_j R(a t_j)\ge c'\delta^2 a^2$。刚度按场不减，得到 $r_j R(t_j)$ 的同一下界。以上证明 (4) 的逆向对 $0<b<1$ 成立，$b>1$ 的结论再用轴向位置比较即可。

## 对非接触部分单独滑动

事实上在 (7) 中可以用 $2-2\epsilon$ 代替 $2$，其中 $\epsilon>0$ 只需取[小接线严格幂次](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md)的低增益。令 $g(m)=G(m e_1)$ 为格点轴值。对 $d\ge 16m$、$m$ 充分大，由[两次使用小接线](../../../ising-to-o-n/work/xy-cft/smoothing/scale.md#两次使用小接线)及[全正磁化对轴值的比较 (4)](../../../ising-to-o-n/work/lee/plateau.md#正边界与周期二点函数)，有
$$
       G(x)\le C g(2\lfloor m/2\rfloor)(m/d)^{1+2\epsilon}
                                  \quad (|x|_\infty=d) .
$$
在 $\lfloor m/8\rfloor\le |x|_\infty\le\lfloor m/4\rfloor$ 内保留稍远离内沿的一片，用轴向单调性得
$$
        m^3g(2\lfloor m/2\rfloor)
                          \le C\,[X_m-X_{\lfloor m/8\rfloor}] .
$$
在 $m<d<16m$ 中直接用轴值即可。求和给
$$
       X_{\lfloor A m\rfloor}-X_m
            \le C A^{2-2\epsilon}[X_m-X_{\lfloor m/8\rfloor}],
                          \qquad A\ge1 .                            \tag{9}
$$
令 $m=\lfloor r s\rfloor$，以 $X_s$ 作单位，$s\to\infty$ 后两处差的接触项都消失。故
$$
        L(Ar)-L(r)\le C A^{2-2\epsilon}[L(r)-L(r/8)] .
$$
这既给 (7)，也直接把 (4) 中小倍率的等价扩到大倍率。由此 $R(t)\asymp 1/r(t)$ 的充分条件是 $L$ 的固定倍率反向增长。若 $k\ne0$，由 $L(r(t))\to0$ 及 (3) 得出大剂量各极限，最后一条用 $r(t)^{-1}=t^{2/3}L(r(t))^{1/3}$。若 $k=0$，(2) 已给 $K_t=\alpha\delta_0$，所有结论直接读出。
