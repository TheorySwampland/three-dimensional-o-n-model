# 象限角扩散的长时间梯度及局部旋转

固定三维最近邻铁磁 XY 模型的一个有序温度。零场取磁化 $m e$ 的平移遍历 Gibbs 态 $\nu$，其中 $m>0$ 且 $e=(1,1)/\sqrt2$。写
$$
 s_i=(\cos\theta_i,\sin\theta_i)=(a_i\sigma_i,b_i\tau_i),
 \quad a_i=\cos t_i,\quad b_i=\sin t_i,\quad 0\le t_i\le\pi/2 .
$$
象限角的全格律记 $\mu$，给定全体角的条件期望记 $\lambda_t$。令
$$
 r_i=b_i^2-a_i^2,\qquad g_i=\partial_i r_i=2\sin(2t_i),
 \qquad v_i=\lambda_t(\sigma_i\tau_i)=M_iN_i .
$$
$\partial_i$ 对 $t_i$ 求导。$M_i,N_i$ 是[两套条件 Ising 的正相均值](field.md)。有
$$
                  0<v_i\le C g_i\quad\text{几乎处处}.              \tag{1}
$$
上界因为单点条件均值给出 $M_i\le6\beta a_i$、$N_i\le6\beta b_i$。下界可由 $M_i\ge\tanh(\beta a_i a_j)M_j$ 沿边传播，$\nu(a_i\sigma_i)>0$ 和遍历性排除全零，另一色同理。$\nu r_i=0$ 由交换对称性。角律尾平凡，见[纯态](../glue.md)。

以 $D=(\partial_i)_i$ 表示从光滑柱函数取闭包的角梯度。相应的非负自伴算子和半群为
$$
            L=D^*D,\qquad P_s=e^{-s L},\qquad S_s=(1+sL)^{-1}.
$$
给定实光滑紧支测试 $f$，$f_i=f(i/R)$，写
$$
 \begin{aligned}
 F_R(f)&=R^{-5/2}\sum_i f_i r_i,\\
 J_R^\nabla(f)&= R^{-1/2}\sum_{i,\alpha}
     (f_{i+e_\alpha}-f_i)\,\beta\sin(\theta_{i+e_\alpha}-\theta_i),\\
 \widehat J_R(f)&=\lambda_t J_R^\nabla(f).
 \end{aligned}
$$
离散梯度在此保留原样。

**定理。** 有常数 $c_*>0$，对任意 $s=s_R\to\infty$，
$$
  \boxed{\qquad
 \|P_s\widehat J_R(f)-c_* R^2 L P_s F_R(f)\|_2
                        =o(R/\sqrt s).
         \qquad}                                                   \tag{2}
$$
特别地，令 $I_{\epsilon,R}=\epsilon^{-1}\int_\epsilon^{2\epsilon}P_{uR^2}\,du$。任意固定 $\epsilon>0$，有
$$
 I_{\epsilon,R}\widehat J_R(f)=\frac{c_*}{\epsilon}
                (P_{\epsilon R^2}-P_{2\epsilon R^2})F_R(f)+o_{L^2}(1).
                                                                    \tag{3}
$$
下面只用有限边缘的一阶形式。这样可以直接处理真实标量扩散的梯度，无需辨认无穷维一阶形式算子的全部自伴扩张。

## 一、角律的有限边缘

对任意有限点集 $\Lambda$，写 $\mu_\Lambda$ 为真实边缘律。相对 Lebesgue 密度为正常数乘 $e^{W}$。它在闭角盒上严格正，光滑，关于各端面能作光滑偶延拓，且有
$$
 \|\partial_iW\|_\infty+\|\partial_{ii}W\|_\infty\le C,\qquad
 |\partial_iW|\le C\sin(2t_i),\qquad
 B_{ij}:=\partial_{ij}W\ge0\quad(i\ne j).                          \tag{4}
$$
前三个性质由对原角的有限组条件密度积分、再对四个象限求和。原指数的一、二次单点导数都有统一上界，混合后的二阶对数导数只多一个有界得分方差。偶延拓使一阶导数在两个端面取零。最后一个符号也可直接对边缘验证。由[有限场逼近和象限角格条件](../transverse.md#圆周的单点论证)，任意有限组角各乘严格正的连续单点权后仍正关联。用单点权把除 $i,j$ 外的其余 $\Lambda$ 坐标集中在指定值，$i,j$ 各自集中在两点上。取二元递增函数的协方差，得到每个矩形的四点密度格条件。取对数和小矩形即得 (4)。这里 $B$ 总表示**边缘**密度的 Hessian。

角梯度可闭，因为对每个坐标可在内区作分部积分，真实单点条件密度光滑且有正上下界。记 $L_\Lambda$ 为 $\mu_\Lambda$ 的 Neumann 梯度算子，$P^\Lambda_s,S^\Lambda_s$ 为相应半群和预解式。它们用于全格输入时先投影到 $\Lambda$ 边缘，输出再视为全格函数。对每个 $s>0$，有
$$
 P_s^\Lambda A\to P_s A,\quad
 D P_s^\Lambda A\to D P_s A,\qquad
 S_s^\Lambda A\to S_s A,\quad
 D S_s^\Lambda A\to D S_s A
                         \quad\text{在相应二阶范数中}.               \tag{5}
$$
有限边缘外的导数补零。确实 $S_s^\Lambda A$ 是 $S_s A$ 在 $\|U\|_2^2+s\|D U\|_2^2$ 内积下到有限坐标 Sobolev 空间的正交投影，这些子空间之并按定义稠密。半群的二阶范数收敛可将 $e^{-s x}$ 一致逼近为 $(1+x)^{-1}$ 的无常数项多项式，梯度范数平方由 $x e^{-2sx}$ 的同样逼近得到。梯度弱收敛用闭性，再用范数收敛。所有收敛只需取一列递增穷竭。特别地 $P_s$ 也是保常数、保正、各 $L^p$ 收缩的 Markov 半群。

有限边缘半群保序，即把逐坐标递增函数送到逐坐标递增函数。这由 (4) 和[Neumann 预解式的保序证明](gap.md#递增的首个非平凡特征函数)对充分短步预解式成立，再用其幂逼近半群。特别地 $\partial_i P_s r_x\ge0$，预解式也如此。任意有限个正连续单点似然的后验下，各 $P_s r_x$ 之间仍有非负协方差。确实对给定似然先在充分大的 $\Lambda$ 上用正关联，再用 (5) 和似然有界性传递。

## 二、全部起点的梯度

将角平移记作 $(\mathsf T_i t)_x=t_{x+i}$。定义
$$
 \begin{aligned}
  A_s(x)&=\mu[g_0\partial_0 P_s r_x]
         =\langle D r_0,D P_s r_x\rangle ,\\
  p_s&=\sum_x\partial_0 P_s r_x,\qquad
  \alpha_s=\sum_x A_s(x).
 \end{aligned}
$$
梯度内积包括对空间指标求和及环境积分。所有和的项非负。$A_s$ 是正定核，由平移不变性和
$\langle D U,D P_s U\rangle=\|D P_{s/2}U\|_2^2$ 可见。令 $Q_n=[-n,n]^3\cap\mathbb Z^3$，$U_n=\sum_{x\in Q_n} r_x$，则
$$
 \alpha_s=\lim_n |Q_n|^{-1}\|D P_{s/2} U_n\|_2^2
 \le\mu g_0^2 .
                                                                    \tag{6}
$$
等号只需在双和中用逐位移的盒重数比趋一及非负性。谱定理还给出 $\alpha_s$ 随 $s$ 不增。由 Tonelli 与平移不变性，
$$
                \mu(p_s p_t)=\alpha_{s+t}.
$$
故 $p_s$ 在二阶范数中有极限 $d\ge0$。写
$$
        d_s=\sum_x\partial_0 S_s r_x
            =\int_0^\infty e^{-u}p_{su}\,du .
$$
积分等式先对有限和用梯度可闭及梯度压缩，再单调收敛。于是 $d_s\to d$ 也在二阶范数中，$\mu(g_0d)=\|d\|_2^2$。

为排除 $d=0$，对任意有限支撑实权 $b$ 用局部旋转。令
$$
       J^\nabla(b)=\sum_{i,\alpha}(b_{i+e_\alpha}-b_i)
                                  \beta\sin(\theta_{i+e_\alpha}-\theta_i).
$$
则对梯度型域中的 $U$，
$$
       \mu\sum_i b_i v_i\partial_i U=\nu[U J^\nabla(b)],
       \qquad\|J^\nabla(b)\|_2^2\le\beta\sum_{i,\alpha}
                                      (b_{i+e_\alpha}-b_i)^2 .      \tag{7}
$$
第一式由 $\partial_{\theta_i}t_i=\sigma_i\tau_i$ 及分部积分，再对柱函数取闭包。第二式用同一变分作用在流自身上。取 $b=\mathbf1_{Q_n}$，由
$\|(P_s-1)U_n\|_2\le\sqrt{s}\,\|D U_n\|_2$，固定 $s$ 后将 $U_n$ 换成 $P_s U_n$ 对 (7) 右侧除以 $|Q_n|$ 后的影响趋零。左侧按非负双和取极限，得
$$
        \mu(v_0 p_s)=\mu(v_0g_0)=:m_r>0,\qquad
        \mu(v_0 d)=m_r,\qquad c_*=\frac{m_r}{\mu(g_0d)} .           \tag{8}
$$

## 三、有限边缘中的两个梯度估计

仅在本节及下一节的有限体积步骤中使用 $H_\Lambda$。在带点指标的实函数上令
$$
             (H_\Lambda U)_i=L_\Lambda U_i-\sum_{j\in\Lambda}B_{ij}U_j .
$$
第 $i$ 分量在 $t_i$ 的两端取 Dirichlet，在其它坐标取 Neumann。$H_\Lambda$ 非负，自伴，且
$$
  e^{-sH_\Lambda} D A=D P_s^\Lambda A,\qquad
 (1+sH_\Lambda)^{-1}D A=D S_s^\Lambda A .                           \tag{9}
$$
非负性用[一阶形式的分部积分](../angle-kernel.md#非负性与截断)，也就是散度平方加上旋度平方。对 Neumann 光滑本征函数直接微分得 (9)，光滑性由偶延拓后的椭圆正则性，最后在梯度范数下展开。半群及预解式均保正，由 (4) 对非对角项用有界扰动的迭代即可。

取任意非空 $Q\subset\Lambda$，$s\ge1$。记
$$
    a=D S_s^\Lambda\sum_{x\in Q}r_x
      =(1+sH_\Lambda)^{-1}(\mathbf1_Q g),\qquad
    U=(1+sH_\Lambda)^{-1}w,\quad |w_i|\le C_0\mathbf1_Q(i)g_i .
$$
本节 $a$ 是一阶形式，勿与单点余弦混同。由保正性 $|U_i|\le C_0 a_i$。且对 $i\in Q$，
$$
                      a_i\ge(1+C s)^{-1}g_i .                       \tag{10}
$$
确实 $(L_\Lambda-B_{ii})g_i\le C g_i$ 由 (4)，故 $(1+Cs)^{-1}\mathbf1_Q g$ 在 $1+sH_\Lambda$ 下像逐分量至多为 $\mathbf1_Q g$。

有以下两个界。对任意光滑紧支于 $(0,\pi/2)$ 的 $\zeta$，
$$
 \begin{aligned}
 \sum_{i\in Q}\mu_\Lambda\big[a_i^2|D(U_i/a_i)|^2\big]
                            &\le \|w\|_2^2/s,\\
 \mu_\Lambda\big[\zeta(t_i)^2|D\log a_i|^2\big]
                            &\le C_\zeta\qquad(i\in Q).
 \end{aligned}                                                      \tag{11}
$$
右侧常数与 $Q,\Lambda,s$ 无关。第一式以 $a$ 的方程
$(H_\Lambda+s^{-1})a=s^{-1}\mathbf1_Qg\ge0$ 检验 $U_i^2/(a_i+\eta)$。从 $\langle U,(H_\Lambda+s^{-1})U\rangle$ 减去检验值，导数部分恰余
$(a_i+\eta)^2|D(U_i/(a_i+\eta))|^2$。零阶对角项有误差
$(s^{-1}-B_{ii})\eta U_i^2/(a_i+\eta)$，固定有限盒送 $\eta\downarrow0$ 后消失。异点 $i,j$ 的项在极限给非负量
$$
       B_{ij} a_i a_j (U_i/a_i-U_j/a_j)^2
$$
（有零分母时取零），由 $|U|\le C_0 a$ 可支配收敛。用 (10)、Fatou 及
$\langle U,(H_\Lambda+s^{-1})U\rangle=s^{-1}\langle U,w\rangle$ 得第一式。上述检验函数可直接用型域的乘法链式法则，因为固定盒中 $a$ 光滑有界、$U$ 也有界。

第二式用 $(L_\Lambda+C)a_i\ge0$，此处 $C$ 由 (4) 和 $s\ge1$ 选取。检验 $\zeta(t_i)^2/a_i$，分部积分后得
$$
  \mu_\Lambda[\zeta^2|D\log a_i|^2]\le
       2\mu_\Lambda[\zeta\zeta'\partial_i\log a_i]+C\mu_\Lambda\zeta^2 ,
$$
即证。

## 四、从比值到唯一方向

先将 (11) 的第二式依次取 $\Lambda$ 穷竭及 $Q$ 穷竭。固定 $s$ 时，对于第零点有
$a_0\to\partial_0 S_s\sum_{x\in Q}r_x\to d_s$ 在二阶范数中。第一步为 (5)，第二步为非负级数的单调收敛和第二节的二阶范数界。由 (10) 在 $t_0$ 的内区有依赖 $s$ 的正下界。故局部对数的弱梯度可传递，得到
$$
                   \mu[\zeta(t_0)^2|D\log d_s|^2]\le C_\zeta .      \tag{12}
$$
这里和下文的局部弱梯度只需分别对有限坐标内部作分部积分。条件角密度光滑严格正，使其与通常的局部弱梯度一致。

取 $0<\delta<1/2$，令 $\psi_\delta(u)$ 在 $[0,\delta^2]$ 上为零，在 $[\delta,\infty)$ 上为一，其间按 $\log u$ 线性。固定 $\delta$，由 (12)，
$$
       \mu[\zeta(t_0)^2|D\psi_\delta(d_s)|^2]\le C_\zeta/|\log\delta|^2 .
$$
先送 $s\to\infty$ 再送 $\delta\downarrow0$，得 $\mathbf1_{\{d>0\}}$ 的每个内部偏导为零。逐个有限组条件化，连通角盒上它为常数，因此是尾变量。由 (8) 及尾平凡，
$$
                              d>0\quad\mu\text{ 几乎处处}.            \tag{13}
$$

现在取 $s=s_R\to\infty$，$w^R_i=R^{-3/2}f_i(v_i-c_*g_i)$。用 $w^{R,\Lambda}_i=\mu(w^R_i\mid t_\Lambda)$，只取包含 $f$ 格点支撑的 $\Lambda$，$U^{R,\Lambda}=(1+sH_\Lambda)^{-1}w^{R,\Lambda}$。将向量外部补零。断言
$$
        \lim_{R\to\infty}\limsup_{\Lambda\uparrow\mathbb Z^3}
               \langle w^{R,\Lambda},U^{R,\Lambda}\rangle=0.         \tag{14}
$$
固定 $R$ 沿实现上极限的弱收敛子列，极限记 $U^R$。$w^{R,\Lambda}\to w^R$ 强收敛。令 $E_R$ 是半径 $C_f R$ 的格点立方体，含 $f$ 格点支撑。对每个含 $E_R$ 的有限 $Q$，用 (11)，再先送 $\Lambda$ 后送 $Q$，得到
$$
 \begin{split}
   |U^R_i|&\le C_f R^{-3/2} d_s\circ\mathsf T_i,\qquad i\in E_R,\\
    \sum_{i\in E_R}\mu\big[(d_s\circ\mathsf T_i)^2
             |D(U^R_i/(d_s\circ\mathsf T_i))|^2\big]&\le C_f/s .
 \end{split}                                                       \tag{15}
$$
取比值合法，因为两个极限中分母都强收敛，且在 $t_i$ 内区有 (10) 的正下界。更明确地，先在该内区取比值及各固定坐标弱梯度的弱极限。带回分母时以有界测试与强收敛分母的乘积配对，由二阶有界性与下半连续性得到加权界，再穷竭内区及坐标。此处始终只对 $E_R$ 中的分量求和，不随 $Q$ 支付额外体积。

定义
$$
         Z_R=R^{-3/2}\sum_{i\in E_R}
                       f_i\,\frac{U^R_i\circ\mathsf T_{-i}}{d_s} .
$$
由 (15) 及 Cauchy，
$$
       \|Z_R\|_\infty\le C_f,\qquad \mu[d_s^2|D Z_R|^2]\le C_f/s .
$$
任取弱聚点 $Z$。对 $\psi_\delta(d_s)Z_R$ 求导，有
$$
 \mu[\zeta(t_0)^2|D(\psi_\delta(d_s)Z_R)|^2]
       \le C_{f,\zeta}\big(\delta^{-4}/s+|\log\delta|^{-2}\big).
$$
$\psi_\delta(d_s)$ 在二阶范数中强收敛到 $\psi_\delta(d)$。先送 $R$ 再送 $\delta$，用 (13)，如上得 $Z$ 为常数。于是
$$
        \langle w^R,U^R\rangle
            =\mu[(v_0-c_* g_0)d_s Z_R]\longrightarrow0
$$
由 (8) 即得 (14)。这个论证只用局部对数导数，无需 $d^{-1}$ 的矩。

## 五、回到标量半群

由 (9) 和谱定理，对任意 $B\in L^2(\mu)$，
$$
 \big|\langle w^{R,\Lambda},D P_s^\Lambda B\rangle\big|^2
    \le\langle w^{R,\Lambda},U^{R,\Lambda}\rangle\,
           \big\|(1+sH_\Lambda)^{1/2}D P_s^\Lambda B\big\|_2^2
    \le \frac C s\langle w^{R,\Lambda},U^{R,\Lambda}\rangle\|B\|_2^2 .
$$
最后用 $\sup_{x\ge0}x(1+sx)e^{-2sx}\le C/s$。由 (5)、(14)，
$$
               \sup_{\|B\|_2\le1}
                  |\langle w^R,D P_s B\rangle|=o(s^{-1/2}).
$$
乘 $R$，第一项正是 (7) 给的 $\mu[(P_s\widehat J_R(f)) B]$，第二项是 $c_* R^2\mu[(L P_s F_R(f))B]$。这证明 (2)。对 $\epsilon R^2\le s\le2\epsilon R^2$ 误差一致，因为任意选取其中的 $s_R$ 都满足 (2)。积分得 (3)。
