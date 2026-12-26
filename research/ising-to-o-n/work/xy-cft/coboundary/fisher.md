# 一枚真接缝位移的 Fisher 信息余量

**原格恒等式与条件判据，研究推导待复核。** 接[阶梯球面](seamflow.md)，记 $e=(x,y)$，$x$ 在内，$y$ 在外。以下恒等式用于任意有限切口、任意 $u_e v_e=\beta_e>0$，且允许确定的内外实场。取
$$
       A_e=u_e s_x,\qquad B_e=v_e s_y,\qquad
       W=A+B+G,\qquad G\sim\mathcal N(0,I).
$$
$\rho$ 为完整 $W$ 的真实密度，对一枚确定性位移 $a$ 写
$$
       I_\rho(a)=\mathbb E|\partial_a\log\rho(W)|^2,\qquad
             D_a=\langle a,B-A\rangle .
$$

## 精确的非负差

有
$$
 \boxed{\quad
       \mathbb E D_a^2+I_\rho(a)-|a|^2
                            =\|\mathbb E[D_a\mid W]\|_2^2 .
          \quad}                                                    \tag{1}
$$
左侧只用自旋二点及给真实接缝加确定位移的 Fisher 信息。由高斯密度微分，
$$
      \partial_a\log\rho(W)=-\mathbb E[\langle a,G\rangle\mid W] .
$$
因此 $|a|^2-I_\rho(a)=\mathbb E\operatorname{Var}(\langle a,A+B\rangle\mid W)$。给定 $W$ 后内外精确独立，右侧可换为 $\mathbb E\operatorname{Var}(D_a\mid W)$，证得 (1)。若有外场，仍是未中心化的二次矩。过平面切口有内外镜像、对称实场和 $u=v$ 时方差恰吃满，即 (1) 的左端为零。

有一条允许丢弃任意坐标的版本。令 $P$ 为正交投影，$a\in\operatorname{ran}P$，$\rho_P$ 是 $PW$ 在其子空间的密度。则
$$
 \begin{aligned}
   \|\mathbb E[D_a\mid PW]\|_2^2
       &=\mathbb E D_a^2+I_{\rho_P}(a)-|a|^2\\
       &\quad +4\,\mathbb E\operatorname{Cov}
                    (\langle a,A\rangle,\langle a,B\rangle\mid PW).
 \end{aligned}                                                       \tag{2}
$$
确实两种条件方差的差就是末行。不要求 $P$ 逐边，也不要求其元素非负。随着子空间扩大，左侧单调，但不可在删减数据后继续把条件协方差置零。式 (2) 还适用于一般先验，只要 $G$ 是独立标准高斯。

## 与四点共形的接口

在[球面的梯度设定](seamflow.md#过球键与两侧势)取给定四阶伸缩列，$u_e,v_e$ 取该文在 $t=0$ 的两项权重。测试 $f$ 支在一片固定非空角帽中。取
$$
                a_e(f)=R^{-1} f(n_e)/\sqrt\beta .
$$
这样 $D_{a(f)}=b_R\widetilde D_f$，$|a(f)|^2\to\beta^{-1}\int |f|^2|\omega|_1\,dS$。**充分条件**为对每个 $f$ 有
$$
 \boxed{\qquad
     \liminf_R b_R^{-2}\big(
                  \mathbb E D_{a(f)}^2+I_\rho(a(f))-|a(f)|^2\big)=0 .
        \qquad}                                                     \tag{3}
$$
可只用一色 $f\ge0$，只验一只任意小的固定角帽。也可对给定的其余三扇互离角窗 $f_2,f_3,f_4$，用 (2) 的右端替换 (3) 中括号。此时只须 $P$ 保留 $a(f)$ 和给出各 $Q_{f_i}$ 的系数向量，故只需至多四个实坐标。该版本每套四窗可选不同的子列。

事实上对其余三窗与首窗互离，沿达到下极限的子列，
$$
          \mathbb E[\widetilde D_f Q_{f_2}Q_{f_3}Q_{f_4}]
                     \longrightarrow0
$$
由 Cauchy 和通常的磁窗矩界。分离差商极限与子列选择无关，所以在全部所取尺度上成立。故以普通四点核 $S_4$ 记，
$$
               (\omega_1\cdot\partial_1+d)S_4=0
$$
在互异球面位置成立，先用小角帽取得第一位置的开片，随后旋转及逐色线性展开。任一根均可作第一位置，由[外接球](../mirror/radial.md#四点时的另一种单侧)得四点共形。若另有[非零自旋二系数](../mirror/scalar.md)，遂有完整共形与单应力 Ward。

特别地，若此列四点不共形，必有固定四扇互离小窗，使任意保留相应四个坐标的 $P$，在所有充分大 $R$ 都有
$$
      \mathbb E D_{a(f)}^2+I_{\rho_P}(a(f))-|a(f)|^2
         +4\,\mathbb E\operatorname{Cov}
               (\langle a(f),A\rangle,\langle a(f),B\rangle\mid PW)
                                     \ge c b_R^2 .                   \tag{4}
$$
没有从四点共形推出 (3)，因为完整预测可见其它阶及微观资料。

## 再放一份内外二选一的源

假设现在给定伸缩协变场。选一只完全在球内、避开零点的小球 $U$。取支在其中的光滑实双窗 $h$，以及在外的像 $h^\#(x)=|x|^{2d-6}h(x/|x|^2)$。以 $H$ 表格距下内源的体磁化，$H^\#$ 表外源，均按 $R^{-3}/b_R$ 取单位，位置可减去 $z$。把普通自由测度乘
$$
                \frac{ e^H+e^{H^\#}}{\mathbb E[e^H+e^{H^\#}]} .
$$
噪声不变，以下量均在新测度中计算。这个先验下给定完整 $W$ 后一般没有内外独立。令 $\pi(W)$ 为内源的后验概率，$m_-(W),m_+(W)$ 分别是**无源模型**内外端 $\langle a,A\rangle,\langle a,B\rangle$ 的预测。加上各自本侧源时预测的增量记作 $\delta_-(W),\delta_+(W)$。由于只改变本侧后验，条件协方差为
$$
              -\pi(W)(1-\pi(W))\delta_-(W)\delta_+(W).
$$
这就给出 (2) 的完整缝版本，无需把二选一当作同时加两份源。

令 $J_R(h)$ 为
$$
       b_R^{-2}
        \big(\mathbb E D_a^2+I_\rho(a)-|a|^2
                   -4\mathbb E[\pi(1-\pi)\delta_-\delta_+]\big).
$$
对每个固定 $f,h$，$a=a(f)$，只要在一列趋于零的非零实数 $t$ 上有
$$
                       \liminf_R J_R(t h)=0,                         \tag{5}
$$
则有全阶共形。各个 $t$ 可用不同的格距子列。由 (2)，也可把这里的非负量换成只保留沿 $a$ 的一维观测后的版本，仍须保留 (2) 中相应的条件协方差。

对任一固定 $h$，考察无源下的
$$
        L_R(t)=\mathbb E\big[\widetilde D_f(e^{tH}+e^{t H^\#})\big].
$$
这些整函数在每个复紧集上一致有界。确实沿用[一枚固定磁腿的光滑平移](../root.md#极限中的根和一个积分公式)，先对实空间位置 $u$ 取
$$
          F_R(u,t)=\mathbb E\big[(s_0/b_R)
                      \exp(t\,\Phi_R(h(\cdot+u)))\big],
$$
这里 $\Phi_R$ 在原点格使用体单位 $R^{-3}/b_R$。在 $u$ 的任一固定紧集上，所有固定阶 $u$ 导数都有一致界，因为在指数展开的每项配对中单点必须先连向一枚体窗。[二点界](seamflow.md#不同阶的极限)给单点与平移窗、速度窗等的协方差一致有界，其余配对指数可和。将 $F_R$ 在物理格点位置上与另一体窗求和，就是已知的体磁矩及指数矩。故 $F_R$ 及其任意固定阶实空间导数在 $u,t$ 的紧集上一致收敛到相应的连续代表。外源亦然。利用共同平移把过球边端点换到 $F_R$ 的 $u$ 上，用[边的法向和式](seamflow.md#不同阶的极限)，便得 $L_R$ 在复紧集上一致收敛到相应整函数。

由 (2)，$|L_R(t)|^2$ 由 $J_R(th)$ 乘无源分母的平方控制，后者一致有界，故所得极限整函数在这些点为零。逐阶读系数、极化后，对一枚球面根和内球其它所有互离点得
$$
      (\omega\cdot\partial_\omega+d)
          \left[S_n(\omega,X)+
                 \prod_{i\ge2}|x_i|^{-2d}S_n(\omega,IX)\right]=0 .
$$
此处根在求导后才取到单位球面。把小球位置用解析性推广到任意内点构形，再用[沿最外根的一次符号](../mirror/radial.md#沿最外根用一次符号)得全阶共形。式 (5) 仍待格点控制。
