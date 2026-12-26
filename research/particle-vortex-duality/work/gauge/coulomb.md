# 固定格距上的磁通响应阈值

**研究推导，待复核。** 本页给[原闭 Villain 模型](source.md#参数和测试)的一个高质量判据。固定格距 $\epsilon$ 与格点电荷 $g=e\sqrt\epsilon$。记 $\mathfrak f=(db+2\pi m)/g$，$dm=0$，面上内积取计数测度。先给不依赖 GG 展开的有限体积不等式。随后在无限格上把横向协方差的一致正下界用作 Coulomb 响应的定义。这是磁通二阶量的判据，不断言它与其它相定义等价。

## 未耦合标量的比较

保持标量的径向势与跳跃不变，先在给定键角 $b$ 时恢复每个站点的独立相位积分。用 $Z_{\rm s}(b)$ 表示这一标量配分，跳跃的交叉项为 $\rho_x\rho_y\cos(\theta_y-\theta_x+b_{xy})$。在环面上有
$$
          z(b)=Z_{\rm s}(b)/Z_{\rm s}(0)
                       =\mathbb E_{\rm s}e^{i(I,b)}>0 ,
$$
其中 $I$ 是**未耦合**软标量的整数 Fourier 流，按全部绕数求和。由[正系数展开](../diagonal/variation.md#正整数流表示)，它是一份对称的正概率。写 $\Gamma_{\rm s}(a)=\mathbb E_{\rm s}(I,a)^2$。对**耦合后**的整数流，写 $\Gamma_g(a)$ 及 $z_g(a)$，其绕数为零。

有
$$
\boxed{\quad
 z_g(a)\ge \exp[-\|dv\|^2/(2g^2)]\,z(a-v),\qquad
 \Gamma_g(a)\le\inf_v\{\|dv\|^2/g^2+\Gamma_{\rm s}(a-v)\}.
\quad}                                                            \tag{1}
$$
这里 $a,v$ 均为任意实键表。尤其取 $v=0$ 得 $\Gamma_g\le\Gamma_{\rm s}$。

**先证未耦合的和差不等式**
$$
                 z(b+u)z(b-u)\ge z(b)^2 z(u)^2 .
\tag{2}
$$
取两副本的模长 $a_x\pm\eta_x$ 与站点角 $\theta\pm\theta'$，后者按满射换元用独立 Haar。则 $z(b+u)z(b-u)$ 在变量 $b,u$ 上为正核。确实按[和差展开](duplicate.md#和差核)，此处两角正是 $d\theta+b,d\theta'+u$，径向交换后存活的正弦对总数为偶，所有项为正权乘同一个实函数在 $b,u$ 上的乘积。对核在 $b,u$ 两槽作 Fourier 变换，得到和差流 $I+I',I-I'$ 的联合权矩阵半正定。具体地，核分别关于 $b$、$u$ 为偶，故取两组 Fourier 变换时可对一侧取相反号，不改变联合权。于是对 $F,G$ 可用
$$
      \mathbb E_{\rm s}^{\otimes2}
                \overline{F(I+I')}\,G(I-I')
$$
作半内积。取 $F(w)=e^{-i(b+u,w)/2}$、$G(w)=e^{i(b-u,w)/2}$，Cauchy–Schwarz 给 (2)。

**再作实角平移。** 令 $d\gamma$ 为包含闭整数约束与 Maxwell 权的角测度。恢复站点相位后，耦合配分比为
$$
                  z_g(a)=\frac{\int Z_{\rm s}(b+a)\,d\gamma}
                                     {\int Z_{\rm s}(b)\,d\gamma} .
$$
分子用 $b+v$ 作新变量，整数余边界随主值变化，闭性及周期求和不变，新的高斯权相对原来多出
$\exp[(\mathfrak f,dv/g)-\|dv/g\|^2/2]$。把 $(b,m)$ 及 $(-b,-m)$ 两项作算术几何平均，线性指数抵消，剩余标量因子至少为 $Z_{\rm s}(b)z(a-v)$，由 (2)。这就给第一式。对 $(a,v)$ 同乘小实数并取二阶系数，即得 (1)。

在无限格令 $P_{\rm ex}$ 为到 $\overline{\operatorname{im}d}$ 的正交投影，作用于实平方可和的面表。此空间恰为闭面表，由离散 Fourier 变换在非零频率验证。若对任一固定有限支撑 $a$，沿环面热力学极限有
$$
                    \limsup\Gamma_{\rm s}(a)\le\Xi\|da\|_2^2 ,
\tag{3}
$$
则任一耦合后热力学聚点满足
$$
  \boxed{\quad
    (1+g^2\Xi)^{-1}\|P_{\rm ex}h\|_2^2
      \le \mathbb E(\mathfrak f,h)^2\le\|P_{\rm ex}h\|_2^2 .
  \quad}                                                           \tag{4}
$$
实际取 $v=\frac{g^2\Xi}{1+g^2\Xi}a$，代入[物质流源恒等式](../diagonal/matter.md#有限格与极限)
$$
                   \mathbb E(\mathfrak f,da/g)^2
                             =\|da/g\|_2^2-\Gamma_g(a).
$$
闭性、Maxwell 支配和稠密性给 (4)。未把有限环面上有绕数的未耦合流压到旋度范数内。

## 闭游走的充分条件

设站点变量 $y=\rho^2$ 的权在吸收跳跃对角项后为
$$
            e^{-A y-\lambda_f y^2}dy,\qquad A\in\mathbb R,\quad
                              \lambda_f>0 .
$$
写 $m_j=\int_0^\infty y^j e^{-A y-\lambda_f y^2}\,dy$，$q=3m_1/m_0$。则
$$
                    q<1\quad\Longrightarrow\quad
                        \Xi\le C (1-q)^{-1/2}                      \tag{5}
$$
即 (3) 可用右边作为常数。

**回路权。** 将每条无向键跳跃的两种方向各按幂级数展开，积分站点角。每站入出次数相同，记作 $k_x$。站点积分除以 $m_0$ 后产生 $m_{k_x}/m_0$。把入边和出边配对，得到下式的未归一闭游走气体，
$$
 \sum_{j\ge0}\frac1{j!}\sum_{\gamma_1,\ldots,\gamma_j}
       \prod_{i=1}^j\frac{2^{-|\gamma_i|}}{|\gamma_i|}
             \prod_x M_{k_x},\qquad M_k=\frac{m_k}{k!\,m_0}.
$$
每个 $\gamma$ 是有根有向闭合格步列，包括立即折返，$k_x$ 为总访问次数。可把重复的有向边编号。每站配对给 $k_x!$ 种，每条圈的切点给其长度种，圈的排序给 $j!$ 种，恢复无编号时除以每种有向边的重复阶乘，恰得上述系数。取源时另乘每条圈的相位 $e^{i\oint_\gamma a}$。单条反向不改变权，故二阶矩只读各圈的 $(\oint_\gamma a)^2$ 的期望和。

分部积分和矩的对数凸性给
$$
       \frac{M_{k+1}}{M_k}
         =\frac1{A+2\lambda_f m_{k+2}/m_{k+1}}
         \le\frac{m_1}{m_0}.
$$
将被读的一条圈从气体删去，剩余配分除以原配分恰好归一。以 $S$ 表示均匀近邻游走，得
$$
  \Gamma_{\rm s}(a)
      \le\sum_{l\ge1}\frac{q^l}{l}
       \sum_x\mathbb E_x\left[\mathbf1_{S_l=x}
                              \left|\int_{S[0,l]}a\right|^2\right].
\tag{6}
$$
先在任意环面用 Cauchy–Schwarz 及平移把内和界为 $C l^2\|a\|_2^2$，故 $q<1$ 时可逐项送体积，得到无限格上的和。

**桥的面积估计。** 对无限格上每个 $l$，(6) 的内和至多 $C\sqrt l\,\|da\|_2^2$。沿起点作 Fourier 变换，正向边在中点记相位。固定动量 $p\in[-\pi,\pi]^3$ 和窗向量 $u$。梯度对闭步列贡献零，可假设
$\sum_j\sin(p_j/2)u_j=0$。步长 $\xi=\pm e_j$ 从 $x$ 到 $x+\xi$ 的读数可换成
$$
                   (u\cdot\xi)(e^{ip\cdot(x+\xi/2)}-1) ,
$$
因为闭路上常值项求和为零。把闭路从中间切开，一半从原点正行，另一半从原点逆行。对每半，回到原点的限制只付余下半段的转移概率上界 $C l^{-3/2}$。此上界由 $(\sum_j\cos p_j/3)^k$ 的 Fourier 反演取模，在绝对值达一的两个点附近用高斯上界得到。未约束的半程增量是鞅差，条件期望为零正是上面的横向条件。第 $k$ 步的二阶矩由 $\mathbb E_0|S_{k-1}|^2=k-1$ 界为 $C k|u|^2|p|^2$，半程和的二阶矩至多 $C l^2|u|^2|p|^2$。乘回概率并积分动量，由 $|p|^2\le C\sum_j\sin^2(p_j/2)$ 得所需估计。最后 $\sum_l q^l/\sqrt l\le C(1-q)^{-1/2}$，证明 (5)。

## 正响应的阈值

在每层冻结[中心反项](../diagonal/period.md#结论) $d_{*,N}$，另加 $t\epsilon^2$。定义
$$
 w_N(t)=\inf_{\substack{a\ {\rm 有限支撑}\\da\ne0}}\,
        \liminf_{n\to\infty}
          \frac{\mathbb E_{N,n,t}(\mathfrak f,da)^2}{\|da\|_2^2},
 \qquad
    t_{{\rm C},N}=\inf\{t:w_N(t)>0\}.
\tag{7}
$$
取全部正偶环面。由[逐站单调性](order.md#有限环面)，$w_N$ 不减且在 $[0,1]$ 中。若 $w_N(t)>0$，每个热力学聚点都有相同的正下界，不能有单流正谱隙。事实上若某个聚点有隙，轴向格步反射与平移将给所有面协方差指数衰减，动量乘子连续。由闭性沿三条轴趋零可知它在零点为零，与横向正下界矛盾。这里只用二阶，亦适用于任一使面协方差绝对可和的条件。

在 GG 中
$$
   \lambda_f=\kappa g^2,\qquad
   A=3+\tfrac12 m_{\rm b}^2,\qquad
   m_{\rm b}^2=d_{*,N}+(t-4\kappa)\epsilon^2 .
$$
若 $m_{\rm b}^2\ge0$，则
$$
        q\le q|_{A=3}=1-\tfrac49\lambda_f+O(\lambda_f^2).
$$
这里用 $m_2/m_1=2/3+O(\lambda_f)$ 及上述比值公式。更一般地对固定 $0<\eta<8/3$，只要
$m_{\rm b}^2\ge-(8/3-\eta)\lambda_f$，就有 $1-q\ge c_\eta\lambda_f$，取 $\lambda_f$ 足够小。故
$$
                w_N(t)\ge(1+C_{\kappa,\eta}g)^{-1} .
\tag{8}
$$

另一方面，用[与参考模型逐层相同的质量](../diagonal/crossover.md#相邻的中心)
$$
 t_{N,{\rm H}}=4\kappa(1-\lambda_K^2)+\Delta_{N,K},
 \qquad \lambda_K=5^{-K}\asymp_{e_\circ} e^2 .
$$
此时格距 $\lambda_K\epsilon$、电荷 $e/\sqrt{\lambda_K}$ 的参考中心在同一细环面给出相同概率。取共同容许的大偶边长，参考中心可用[层收敛与冻结](../diagonal/freeze.md#结论)。该层的[反射谱隙](family.md#消掉依赖层数的聚类前因子)给面协方差的指数衰减，故 $w_N(t_{N,{\rm H}})=0$，更小的 $t$ 也为零。于是
$$
 \boxed{\quad t_{N,{\rm H}}\le t_{{\rm C},N}
          \le 4\kappa-\frac{d_{*,N}+(8/3-\eta)\kappa g^2}{\epsilon^2}.
 \quad}                                                            \tag{9}
$$
上界对所有充分细的层成立，固定任意层则取 $t$ 充分大仍可使 $q<1$。左端由[校准极限](../diagonal/calibration.md#结论)趋于 $t^\diamond_e-4\kappa\lambda_K^2$。右端由[反项界](family.md#共同结论)只给 $4\kappa+O_{\kappa,d}(e^2/\epsilon)$。[有限程规范涨落与符号链](chain.md#结论)已将它加强到 $o(e^2/\epsilon)$，尚未控制在有限物理质量。这一定义也没有排除 $w_N=0$ 区间内另有无隙相。

## 固定电荷下的一种 Maxwell 极限

假设各层满足 (8) 的裸质量条件，原 $e,\kappa>0$ 固定。对任一热力学聚点，磁通方差在两侧由 (4)、(8) 控制。先取细格旋度表使其按面心近似任一紧支光滑旋度测试，再按横向稠密性和 Maxwell 上界延拓，得到
$$
                 \lim_{N\to\infty}\mathbb E Y(h)^2=\|P_T h\|_2^2 .
$$
对实矩母函数用[双副本下界](duplicate.md#扇区与源) $\exp(\mathbb E Y(h)^2/2)$ 和 Maxwell 上界夹逼，给全部有限组 $L^2$ 测试的纯 Maxwell 联合律、全部矩和紧集一致整函数极限。更一般地，只需 (3) 中 $g^2\Xi\to0$。此处改变了随格距的裸质量，未给出固定有限重整化质量的 Coulomb 极限。
