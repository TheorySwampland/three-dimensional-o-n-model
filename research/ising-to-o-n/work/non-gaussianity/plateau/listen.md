# 看过路径后用稀少的符号识别独立重抽的上表

**研究推导，待复核。** 在[强制接入](signal.md)的检验中，上表把路径边全部打开。本页改为在未扣量的振幅上**独立重抽**整张 Ising 符号图。不给观察者任何振幅。允许按所给路径选抽签位置后，只须 $o(1/g_R)$ 枚符号，就可使上表相对下表的熵趋于无穷。证明还给出沿路径真实时间选点时，未削弱的条件磁核有幂次增益。无需给定振幅的磁两点与给定 FK 后的两点有同阶二次矩。

## 两张符号图

取三维最近邻铁磁单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点 $\beta_*$、W 及[纯牛顿平台](selector.md)的可积纪录。先送偶周期热力学极限，再送格距。写 $G(x)=|x|^{-1}$，$n=R^3$，$m_R=n b_R$，$\alpha=1/\sqrt2$。实际坐标 $X,Y,Z$ 都含 $\sqrt2$，磁窗 $X_R(h)$ 使用
$$
                      [h]_i=h(i/R)/(n\sqrt{g_R}).
$$
选非负光滑紧支磁窗 $f$，$G(f,f)=1$。按[符号熵试验](../cascade/signentropy.md#三维普通桥给出的下界)取真实 $f,f$ 普通桥 $\gamma$，质量归一。写
$$
        L_R=\frac1{\alpha m_R}\sum_i T_i\delta_{i/R}
$$
为真实时间的定标占用，极限记为布朗占用 $L$。

在扣量余图上抽自旋，记 $x_i^-$ 为 $X_i$ 的绝对值，$x_i^+=((x_i^-)^2+2T_i)^{1/2}$。给定这些资料，上、下表的符号分别按边强
$$
                 J_{ij}^\pm=\beta_* x_i^\pm x_j^\pm/2
                              \qquad(i\sim j)
$$
的零场 Ising 图取样，除此不加任何钉扎。对任意绝对值表 $x$ 写
$$
       K_x(f,h)=\mathbb E_x\left[
                  \left(\sum_i [f]_i x_i\sigma_i\right)
                  \left(\sum_j [h]_j x_j\sigma_j\right)\right],
$$
这里平均的是相应 Ising 符号；非负窗时 $K_x$ 逐点不减。取 $v\ge0$ 为非零光滑紧支窗，与 $\operatorname{supp} f$ 有正距。选非负光滑紧支的 $\eta$，在半径三十的球上不小于一，记
$$
 \begin{aligned}
       h_{r,z}(y)&=r^{-5/2}\eta((y-z)/r),\\
       w_{r,R}&=\frac{\int h_{r,z}\,v(z)\,dL_R(z)}{1+L_R(v)} .
 \end{aligned}
$$
取任意 $0<\sigma<0.16$，则
$$
       \boxed{\quad
       \lim_{r\downarrow0}\limsup_R
            \mathbb E\int v(z)
                 \mathbf1_{\{K_{x^+}(f,h_{r,z})<r^{1/2-\sigma}\}}
                                      dL_R(z)=0 .
                   \quad}                                          \tag{1}
$$

给出路径后，按 $w_{r,R}(i/R)$ 成比例独立有放回抽取
$$
                    k=\lceil r^\theta/g_R\rceil,\qquad
                        0<\theta<2\sigma
$$
个位置。全零窗时可不取。只报告路径及抽中符号的算术平均，不给位置和振幅。记两份律为 $Q^+_{r,R},Q^-_{r,R}$。则有
$$
      \boxed{\begin{aligned}
         \liminf_R\|Q^+_{r,R}-Q^-_{r,R}\|_{\rm TV}&\ge c,\\
         \liminf_R D(Q^+_{r,R}\Vert Q^-_{r,R})
                                      &\ge c r^{\theta-2\sigma}
      \end{aligned}\qquad(0<r<r_0).}                                \tag{2}
$$
特别可选对角列使 $k g_R\to0$ 而熵趋于无穷。这里不主张全变差趋于一，也未交换两律在相对熵中的次序。

## 混色取点和厚点

先在原图工作。给出 $X,Y$ 的绝对值 $x,y$，按[独立开边](../reconnect/sign.md#两轴的独立符号)抽两色 FK 表，用 $u_C(h),v_D(h)$ 记各块在磁窗 $h$ 上的正磁质量。将 $\operatorname{supp}v$ 用半径 $r$ 小球覆盖，中心 $p$ 共 $O(r^{-3})$ 枚。取固定非负径向光滑 $\chi$ 在单位球上至少一，支在半径二内。写 $\chi_p(z)=\chi((z-p)/r)$，
$$
 \begin{aligned}
      \Lambda_{CD}(p)&=\frac1{\alpha m_R r^2}
           \sum_{i\in C\cap D}\chi_p(i/R)\, x_i y_i,\\
        d\mathcal P_p&=
             r^2\sum_{C,D}u_C(f)v_D(f)
                              \Lambda_{CD}(p)\,d\mathbb P .
 \end{aligned}
$$
$\mathbb P$ 是含开边的原图概率，$\mathcal P_p$ 的各项保留被选块 $C,D$。测度总质量的极限为
$\int \chi_p(z)(Gf)(z)^2 dz\asymp r^3$，由块号平均和[两色真交](../reconnect/sign.md#两轴的独立符号)可知。另外取固定非负径向光滑 $h$，支在半径二十内，在半径十八内至少一。写 $H_p(y)=r^{-5/2}h((y-p)/r)$，
$$
                A_p=K_x(f,H_p),\qquad B_p=K_y(f,H_p).
$$

下面的标量测试不用 $X,Y$ 的符号。取 $T=\log(1/r)$，以充分小的固定 $a>0$ 定义极限测试
$$
        W_p(z)=\frac{\mathbf1_{\{10r<|z-p|<a\}}}{4\pi |z-p|^2},
        \qquad U_p=P_X(W_p)=\tfrac12\int W_p{:}X^2{:}.
$$
$a$ 取到各球与 $\operatorname{supp} f$ 不交。格点上先用 $X,Z$ 的实际平方差再加 $Z$ 的磁场平滑平方，见[余图平方 (1)](../reconnect/spare.md#余图中的二次投影)的空桥情形。即用
$$
   \frac1{2\alpha m_R}\sum_i W_p(i/R)(X_i^2-Z_i^2)
                             +P_{Z,R,\epsilon}(W_p).
$$
每个固定 $r$ 先将 $W_p$ 平滑逼近，取格距极限再去平滑。极限中 $G^2$ 局部可积，故上述有界有紧支的势可用。用同一记号 $U_p$ 表格点测试，以下含这个测试的估计在上述逼近次序下解释，也可逐个 $r$ 选定对角列。对任意有界连续 $\varphi$，
$$
 \begin{aligned}
     \lim_R\mathcal P_p(\varphi(U_p))
         &=\mathbb E_{\rm G}\!
               \left[X(f) X(\chi_p Gf)\varphi(U_p)\right],\\
     \lim_R\mathbb E[B_p\varphi(U_p)]
         &= G(f,H_p)\,\mathbb E_{\rm G}\varphi(U_p).
 \end{aligned}                                                       \tag{3}
$$
确实第一式按两色块号先还原 $X_R(f)Y_R(f)$ 和混色张量，$Y$ 的高斯收缩给 $Gf$。次式只还原 $Y_R(f)Y_R(H_p)$，其极限与 $U_p$ 独立。每一式都用固定尺度磁和张量高矩处理逼近。这里没有要求给定振幅后的 $X$ 核与全部 $Y$ 磁场在原图上独立。

取 $c_0$ 满足 $\sigma<c_0<0.16$。对充分小的固定 $\epsilon_0>0$，有
$$
 \begin{aligned}
     \limsup_R \mathcal P_p\{U_p<(1-\epsilon_0)T\}
             &\lesssim_{\epsilon_0} r^3/T,\\
     \limsup_R\mathbb E[B_p\mathbf1_{\{U_p\ge(1-\epsilon_0)T\}}]
             &\lesssim \sqrt r\, r^{c_0}.
 \end{aligned}                                                       \tag{4}
$$
先在 (3) 的第一式上把非负测试所乘的 $\chi_p Gf$ 放大到 $C\chi_p$，这可在格点上按符号正性作，也可由 (3) 对非负窗的极限作。于是在 $X(f)X(\chi_p)$ 取权归一的律下，对 $U_p$ 使用[单磁标记的 Hardy 势](../arrival/hardy.md#只给出振幅时的磁测度维数)。两份磁端分别在球柱外侧和内侧，内窗径向，外窗可绕 $p$ 作球面平均，故均值为 $T+O(1)$，方差为 $O(1+T)$。球柱的实际长度为 $T+\log(a/10)$，只差固定量。原高斯律则有
$$
             \mathbb E_{\rm G} e^{u U_p}\le C_u e^{T F(u)}
                      \quad (0<u<1/4)
$$
由同页 (4)。取 $u=0.22$，$F(0.22)<0.06$，故可使 $u(1-\epsilon_0)-F(u)>c_0$。应用 Chebyshev 和指数界，按闭事件传递，即得 (4)。各估计在这些中心上一致。

## 两枚体积窗代替一次真交

在 $\mathcal P_p$ 上可先保留
$$
                u_C(H_p)\wedge v_D(H_p)\ge\delta .
$$
按[交点的两色质量下尾 (1)](../reconnect/joint.md#在一小盒内选交点)，删去部分的质量在 $p$ 上求和，再依次送格距、$r$ 和 $\delta$ 趋零后趋零。该页可用尺度 $2rR$，我们的包络与其母窗要求只差常数，因为固定 $r$ 后 $m_{2rR}/m_R\to4r^2$。再取 $0<\epsilon_1<c_0-\sigma$，保留 $\Lambda_{CD}(p)\le r^{-\epsilon_1}$。这一删去的总质量也趋零。确实
$$
         L_p=\left(\sum_{C,D}\Lambda_{CD}(p)^2\right)^{1/2}
$$
在格距极限后每个固定阶矩有与 $r,p$ 无关的上界。其平方是局部混色张量除以 $r^2$ 后的块号二阶矩，故由条件 Jensen、[纯张量极限](../frequency/residual.md#等式)和牛顿缩放得证。$\mathcal P_p$ 的密度至多
$$
        r^2 L_p\left(\sum_C u_C(f)^2\right)^{1/2}
               \left(\sum_D v_D(f)^2\right)^{1/2},
$$
后两项有磁高矩。因而用任意高次矩可付 $O(r^{-3})$ 枚中心。

在保留项上，用 $u_C(H_p)v_D(H_p)/\delta^2$ 放大，再去掉块限制。对只读绝对值及第三色的任意事件 $E$，这部分 $\mathcal P_p(E)$ 至多
$$
      \delta^{-2}r^{2-\epsilon_1}
                           \mathbb E[A_p B_p\mathbf1_E],
$$
因为两色开边在给定绝对值后独立。取
$$
         E=\{A_p<r^{1/2-\sigma},\ U_p\ge(1-\epsilon_0)T\}.
$$
用 (4) 次式后，上界在各中心之和的格距上极限至多
$C\delta^{-2} r^{c_0-\sigma-\epsilon_1}$。由 (4) 首式以及上述两次截断，
$$
        \lim_{r\downarrow0}\limsup_R
               \sum_p\mathcal P_p\{A_p<r^{1/2-\sigma}\}=0 .         \tag{5}
$$

现在对原 $f,f$ 桥在 $z$ 处取一次真实时间，用[换一段颜色 (2)](../replica/trace.md#在一次停留中途换色)。若 $|z-p|\le r$，则 $h_{r,z}$ 下控 $H_p$ 的固定正倍。可先取 $h\le1$，于是下控因子就是一。事件 $K_{x^+}(f,H_p)<r^{1/2-\sigma}$ 对该轴绝对值不增，不用开边。从桥归给 $X$ 时的一色表换到混色表，$X$ 绝对值只减，故事件的质量由相应混色取点质量上控。按 $\chi_p$ 覆盖并用 (5)，即得 (1)。

## 有放回的签

以下用 $w=w_{r,R}$，$\bar w=n^{-1}\sum_i w(i/R)$。选择常数 $a_0>0,M<\infty$，令
$$
          \mathcal D=\{L_R(v)>a_0,\ G(w,w)<Mr\}.
$$
此事件只看路径，且对一切充分小 $r$ 有正的一致概率下界。确实 $L(v)>0$ 有正概率，[正窗估计 (2)](signal.md#一列变窄的正窗)的证明给出用 $L$ 代 $L_R$ 时 $\mathbb E G(w,w)\lesssim r$。固定 $r$ 时路径窗在所有固定阶导数下一致有界，支撑固定，故可直接用路径极限。必要时可对每个 $r$ 在同一固定范围稍调门槛使其为连续点。又 $\bar w\le C\sqrt r$，只用光滑窗格点求和和 $L_R(v)/(1+L_R(v))\le1$。

对任一份符号表令
$$
          Z(w)=\frac{1}{n\sqrt{g_R}}\sum_i w(i/R)\sigma_i,
       \qquad
         \widetilde Z=\frac{\bar w}{\sqrt{g_R}}
                           \frac1k\sum_{j=1}^k \sigma_{I_j}
$$
其中 $I_j$ 是按 $w$ 比例独立抽取的位置。给定路径与整张符号表，后者均值为前者。由独立有界抽样，
$$
     \Pr\{|\widetilde Z-Z(w)|>s\mid\gamma,\sigma\}
                     \le 2\exp(-c s^2/r^{1-\theta}).              \tag{6}
$$
全零窗按两个读数为零理解。

在上表中，(1) 给出在 $\mathcal D$ 上除去概率趋零的一项以后，
$$
          K_{x^+}(f,w)\ge c_{a_0} r^{1/2-\sigma}.
$$
由 $K_{x^+}(f,f)$ 的一次均值一致有界，还可在一个正概率事件上限制它不大于固定常数。确实归还整条桥以后 $x^+$ 表对原律的密度是 $K_x(f,f)$ 除以其均值，故用磁四矩即可。于是按给定路径与振幅后的二阶矩，
$$
      \mathbb E_{x^+} Z(w)^2\ge\tfrac12 K_{x^+}(w,w)
             \ge \frac{K_{x^+}(f,w)^2}{2K_{x^+}(f,f)}
             \ge c r^{1-2\sigma}.
$$
第一步由 $x_i^+\le\sqrt2$ 和符号二点非负。零场 Ising 非负窗的四阶矩至多二阶矩平方的三倍，故用二阶矩方法及 (6)，取充分小的固定 $c_1>0$ 有
$$
      \liminf_R Q^+_{r,R}\{\mathcal D,\,
                 |\widetilde Z|>c_1 r^{1/2-\sigma}\}\ge c_2>0 .    \tag{7}
$$
各常数对充分小的 $r$ 一致。

在下表中，固定 $r$ 时，$Z(w)$ 连同路径的极限由独立于路径的一份磁高斯乘固定常数后作用在 $w$ 上给出。对每个确定光滑窗，这是[符号和实际坐标之比](../cascade/mask.md#只读符号)及[真实桥的余图磁律](../saturation/zero.md#牛顿平台)；前者也可直接把桥归还第三色，用磁四矩作换律。随机窗的替换可在固定大盒中用 Fourier 截断再乘固定光滑包络。系数对路径一致快降，确定频率窗的二阶范数由非负符号矩和包络一致控制，故截断误差在二阶均方一致消失。有限项则由磁窗和路径的联合收敛得到。这一步先固定了 $r$，不需格点的高斯尾界。

因而在 $\mathcal D$ 上，下表极限中 $Z(w)$ 的条件方差至多 $C M r$。用高斯尾和 (6) 得
$$
      \limsup_R Q^-_{r,R}\{\mathcal D,\
               |\widetilde Z|>c_1 r^{1/2-\sigma}\}
                           \le C e^{-c r^{\theta-2\sigma}} .         \tag{8}
$$
对 (7) 与 (8) 的同一二值测试用总变差定义和相对熵的数据处理即得 (2)。全部抽签只在给出路径后进行。若位置须与路径独立，这里没有得到相同的剂量上界。
