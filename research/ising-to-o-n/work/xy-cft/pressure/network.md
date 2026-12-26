# 固定振幅的可逆电网和环境导数

在[两色角流](../winding/drift.md)的有限铁磁 XY 图上计算。沿用其中的 $u,v,h,f,\varphi,w,\ell,r,a_i,b_i,M_i,N_i,x_i,y_i,V_i,p_i,z_i$，特别 $h=u+v$、$u=hf$、$v=h(1-f)$，两组端场的支撑不交。假定图连通且两端非空。记 $\mu_\varphi$ 为象限角 $t$ 的边缘，$T=u^{\mathsf T}K_hv$ 为曲率。以下为研究推导，待复核。

## 电势

对开象限里的每一份 $t$，置电导
$$
         C_{ij}=J_{ij}x_i x_j,\qquad C_{i*}=\ell_i x_i .
$$
第二类边接到由 $f_i$ 指定的端点，电势固定为 $f_i$。无向边均只计一次。记 $g$ 为此电网的调和电势，$\mathcal C$ 为等效电导，
$$
 \mathcal C=\min_G
      \left[\sum_{\{i,j\}}C_{ij}(G_i-G_j)^2+
                       \sum_i C_{i*}(G_i-f_i)^2\right]
     =\sum_i C_{i*}(1-f_i)g_i .
$$
开象限内 $x_i,y_i>0$，$0\le g\le1$。最后一式是流入零端的电流。

**恒等式。**
$$
 \boxed{\quad
       wT=\tan\varphi\,\mathbb E_{\mu_\varphi}\mathcal C
          +\mathbb E_{\mu_\varphi}
              \sum_i V_i(1-z_i)\partial_{t_i} g_i .
       \quad}                                                       \tag{1}
$$
在此只对各点电势求**自身**振幅的导数。$g$ 取决于整个环境，而在空间上是可逆网络的电势。若两端可由图自同构互换，$(1-z_i)$ 可换成 $(1/2-z_i)$。

事实上按[互伴随输运](../../continuity/scalar-variance/adjoint.md)写
$$
     (Bq)_i=-V_i\partial_{t_i}q_i+
             \sum_j A_{ij}(q_i-q_j)+q_i^0 q_i,\qquad
      A_{ij}=J_{ij} y_i x_j,\qquad q_i^0=\ell_i y_i ,
$$
记 $q_i^1=r_i x_i$。$B'$ 是 $B$ 的伴随，$Bp=q^0 f$，$B'(1-z)=q^1(1-f)$。以 $y_i/x_i$ 乘调和方程得
$$
         (Bg)_i=q_i^0 f_i-V_i\partial_{t_i}g_i .
$$
因而 $B(p-g)$ 与 $1-z$ 的内积给 (1)，用到
$\mathbb E\sum_i q_i^1(1-f_i)p_i=wT$ 和 $q_i^1=\tan\varphi\,C_{i*}$。若两端可换，交换下 $g$ 换为 $1-g$，故 $\mathbb E\sum_i V_i\partial_{t_i}g_i=0$。

为说明边界上的可积性，$x_j=a_j M_j$ 写成带一枚插入的符号配分项与原配分之比再乘 $a_j$。两个配分各自有振幅的非负幂展开。边或场的次数每增二，奇偶条件不变。因此在任一允许的奇偶表内，每条边及每个场的条件平均次数都由固定常数控制，先对具有指定奇偶的指数级数独立求和即可。给定有限图，对所有 $i,j$ 有 $|\partial_{t_i}\log x_j|\le C/a_i$。由矩阵树公式，$g_j$ 是加两端的有根森林权之比，分子只计 $j$ 连到一端的情形。于是 $|\partial_{t_i}g_j|\le C_{\rm graph}/a_i$。而 $V_i\le C_{\rm graph}a_i b_i$ 来自条件符号的单点场上界。分部积分时乘 $V_i$ 的端项消失，上述导数均可在内积中使用。条件有零场的顶点也可先加正小场再送零，同一有限图常数足够。

## 沿角度控制全部电导变化

对普通边和端边统一写 $C_e$、$\nabla_e g$。各 $C_e$ 在每个 $t_i$ 上不增，因为 $x_j$ 随所有 $t_i$ 不增。固定 $t$ 而增加 $\varphi$ 时也不增，因第一色外场和全部符号均值不增。令
$$
             H_{ie}=-\partial_{t_i} C_e\ge0 .
$$
则对 $0<\alpha<\alpha'<\pi/2$，
$$
 \boxed{\quad
  \int_\alpha^{\alpha'}\!
      \mathbb E_{\mu_\varphi}
                 \sum_{i,e} V_i H_{ie}|\nabla_e g|^2\,d\varphi
     \le \mathbb E_{\mu_\alpha}\mathcal C
              -\mathbb E_{\mu_{\alpha'}}\mathcal C .
 \quad}                                                            \tag{2}
$$
由[振幅的共同转角输运](amplitude.md#一振幅输运的二次代价)，
$$
  \frac d{d\varphi}\mathbb E_{\mu_\varphi}\mathcal C
       =\mathbb E_{\mu_\varphi}
                \left[\partial_\varphi\mathcal C
                         +\sum_i V_i\partial_{t_i}\mathcal C\right].
$$
给定网络微分最小能量，电势的一阶变化项因调和性为零，所以导数只落到各电导上。第一项非正，换号后积分即得 (2)。固定有限图时，$C_e$ 和它的导数一致有界，$\nabla_e g$ 至多为一。故可用内部截断及上面的端点控制。

## 余项的精确阻抗形式

令 $\mathcal L$ 为这个随机电网的 Dirichlet 矩阵，两端置零，$G=\mathcal L^{-1}$，$G_i$ 表第 $i$ 列。每个点上有
$$
       \partial_{t_i}g_i
           =\sum_e H_{ie}\nabla_e g\,\nabla_e G_i,\qquad
       \partial_{t_i}G(i,i)
           =\sum_e H_{ie}|\nabla_e G_i|^2 .                          \tag{3}
$$
直接对调和方程的弱形式微分，并用 $G_i$ 测试即可。对于给定 $i$，考虑第一式中所有边上**只微分 $x_i$ 因子**的部分。这一部分为 $-(\partial_{t_i}\log x_i)C_e$ 乘边接触 $i$ 的指标。它的贡献一般并不为零，因为 $\nabla_eG_i$ 在星上不必恒定。可用以下准确的消去替代。对任意标量 $d_i$，允许将每条接触 $i$ 的边上该部分的 $\nabla_e G_i$ 换成 $\nabla_e G_i-d_i\nabla_e\mathbf1_{\{i\}}$，由调和性即得。取 $d_i=G(i,i)$ 就不再读 $G_i$ 在 $i$ 自身的值。

例如在两端可换时令
$$
     A_e^*=\sum_i V_i(1/2-z_i) H_{ie}\nabla_e G_i .
$$
式 (1) 的第二项就是 $\mathbb E\sum_e\nabla_e g\, A_e^*$。由 (2) 及两次 Cauchy，
$$
 \left|
   \int_\alpha^{\alpha'}(wT-\tan\varphi\,\mathbb E\mathcal C)
                                                 \,d\varphi\right|^2
  \le
    (\mathbb E_{\mu_\alpha}\mathcal C-\mathbb E_{\mu_{\alpha'}}\mathcal C)
       \int_\alpha^{\alpha'}\mathbb E_{\mu_\varphi}
                 \sum_e \frac{|A_e^*|^2}{\sum_i V_i H_{ie}}
                                                     \,d\varphi .    \tag{4}
$$
零分母边按零计。这里允许右侧为无穷。用上述星上消去改变 $A_e^*$ 也成立。未证最后的电流二阶代价能严格低于曲率所需的量级。特别地，直接用 (3) 第二式代替有号和会引入小振幅处的大电阻矩，不能据 (2) 自行推断这些矩有界。
