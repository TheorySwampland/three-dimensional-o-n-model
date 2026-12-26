# 极点尺度上支撑外的磁预测

**研究推导，待复核。** 在 [W 与可积二荷纪录](../continuation/weight/README.md#临界设定与量词)下，固定有限 $N\ge3$。将[匹配窗的预测](pole.md)推广到可以与磁源完全分离的张量窗。多用的条件是一个混合四阶量比主窗亏损的平方根更小。在二荷上增长指数严格大于 $3/2$ 时，可选一条共同的可积纪录，令此条件对**任意固定窗**都成立。

## 有限图上的命题

沿用[有限图的记号](pole.md#有限图上的命题)，$M_b=\sqrt2\sum_i f_i s_i^b$，$\mathbb E M_1^2=1$，$Q=\sum_i v_i(s_i^1+\mathrm i s_i^2)^2$，$f,v\ge0$。另取非负磁窗 $h$，写
$$
 \begin{gathered}
 H_b=\sqrt2\sum_i h_i s_i^b,\qquad
 V=\mathbb E H_1^2=O(1),\qquad \rho=\mathbb E M_1 H_1,\\
 B=\mathbb E[M_1^2\Re Q],\qquad
 B'=\mathbb E[M_1 H_1\Re Q],\qquad
 J=\operatorname{Cov}(M_1^2,(\Re Q)^2),\\
 D(f)=1-\mathbb E M_1^4/3,\quad D(h)=V^2-\mathbb E H_1^4/3,\qquad
 S(f,f;h,h)=\rho^2-\tfrac12\mathbb E[z_f^2\bar z_h^2],\quad
 z_f=(M_1+\mathrm i M_2)/\sqrt2 .
 \end{gathered}
$$
取 $\varepsilon\downarrow0$。假设
$$
 \begin{aligned}
 D(f)&=O(\varepsilon^4),\qquad D(h)=o(1),\qquad S(f,f;h,h)=o(\varepsilon^2),\\
 \sup\mathbb E e^{a|Q|}&<\infty\ \ (\text{某个 }a>0),\qquad
                 B'-V\to0,\qquad J-2V\to0 ,\\
 \kappa(M_1,H_i,H_j,H_k,Q)&\to0\qquad(i,j,k\in\{1,2\}).
 \end{aligned}                                                       \tag{1}
$$
最后一行是零场的混合累积量。若 $Q$ 的联合极限为高斯磁场的二次式加独立项，该行自动成立。

固定 $s>0$，令 $t=s/\varepsilon$，下标 $t$ 表按 $e^{tM_1}$ 归一倾斜。则
$$
 \boxed{\qquad
       \frac Q t-\frac{tB}2-(H_1-t\rho)-\mathrm i H_2
                 \longrightarrow0\quad\text{于每个 }L^p(\mathbb P_t),
                            \quad p<\infty .
      \qquad}                                                       \tag{2}
$$
左端模乘任意固定正数的指数期望也趋于一。并且 $H-t\rho e$ 在带场律下与零场 $H$ 的全部固定阶矩渐近相同，这里 $e=(1,0)^{\mathsf T}$，$H=(H_1,H_2)^{\mathsf T}$。各中心用图上的实际数值。

## 联合小势的压强

置 $A_\theta$、$Q_\theta=\Re(e^{-2\mathrm i\theta}Q)$ 如[小势和根的扇区](pole.md#小势和根的扇区)，$g=A_\theta e$。固定 $\delta>0$ 使 $2\delta<\pi/8$，只用 $|\theta|\le\delta$。以 $\mathbb E_{\varepsilon u,\theta}$ 表按 $e^{\varepsilon u Q_\theta}$ 归一倾斜。对平面向量 $y$ 定义
$$
 \begin{aligned}
 T_y&=M_1+\varepsilon y\cdot H,\qquad
 V_\varepsilon(u,y)=\mathbb E_{\varepsilon u,\theta}T_y^2,\\
 F_\varepsilon(z,u,y)&=
       \mathbb E_{\varepsilon u,\theta} e^{\sqrt{2z}\,T_y/\varepsilon}
                     \exp\{-z V_\varepsilon(u,y)/\varepsilon^2\}.
 \end{aligned}
$$
以下省略 $\theta$。由零场的平面旋转和一致指数矩，在每个复紧集上
$$
 V_\varepsilon=1+\varepsilon(u B\cos2\theta+2\rho y_1)
     +\varepsilon^2\left(\tfrac12u^2 J+2u B' y\cdot g+V y\cdot y\right)
     +O(\varepsilon^3).                                            \tag{3}
$$
在实参数 $u\ge0$、$y$ 与 $e$ 夹角至多 $\delta$ 的扇区内，
$$
 F_\varepsilon=\prod_j(1+c_j z)e^{-c_j z},
      \qquad |\arg c_j|\le4\delta,\qquad
                     \sum_j |c_j|^2=O(1)                            \tag{4}
$$
最后的界一致于有界参数。确实以小势的正轴为锥轴，两根实磁源方向偏角均至多 $2\delta$，故[实锥](../../continuity/cone-source.md#实铁磁图)给所述角界。根的平方和按[下界推导](pole.md#控制缩放后的根)只需在 $z=1$ 控制对数的下界。更一般地，对每个 $z=s^2/2>0$，在 $\mathbb P_t$ 下对 $\varepsilon u Q_\theta+s y\cdot H$ 用 Jensen。取
$$
 \varepsilon\mathbb E_t Q_\theta=\frac{zB}\varepsilon\cos2\theta+O(s^3),
       \qquad \mathbb E_t H=t\rho e+O(s^3).
$$
前者为[一访亲和度](../continuation/space/pole.md#一访的损失)，后者为[任意移动窗 (1)](../continuation/shift/field.md#范围和结论)。两项恰与 (3) 的一次部分抵消。故每个正实 $z$ 都有下界，也适用于扇区外任意固定实 $u,y$。

如[复参数上的正规性](pole.md#复参数上的正规性)，沿进一步子列有
$$
 \begin{aligned}
 F_\varepsilon(z,u,y)&\longrightarrow F(z,u,y),\\
 (-1)^{m-1}m[z^m]\log F_\varepsilon(z,u,y)&\longrightarrow D_m(u,y)
                       \qquad(m\ge2).
 \end{aligned}                                                       \tag{5}
$$
收敛在复紧集上一致，$D_m$ 是总次数至多 $2m$ 的多项式，在 (4) 的范围内为 $\sum c_j^m$ 的极限。可同时对全部角度取限。为说明多变量时的正规性，先对未缩放磁源和三个变量 $(\varepsilon u,\varepsilon y_1,\varepsilon y_2)$ 应用该文的系数界。固定小多圆盘内，去除磁二次项后的未缩放 $m$ 次系数至多 $(C/m)^m$，用 $M_1,H_1,H_2$ 的次高斯界及 $Q$ 的小指数矩即可。缩放后对三个变量按总次数截到 $2m$，复紧集上余项至多 $\varepsilon(C_K/m)^m$。在 (4) 内的实小长方体上根界给系数上界 $(C/\sqrt m)^m$，逐变量插值只损失 $C_K^m$，故 $F_\varepsilon$ 在复紧集上正规。每阶截断的角度依赖只有有限三角次数，可同时抽取。取对数在原点的系数即得多项式断言。

由 Jensen 下界，$L=\log F$ 在 $z>0$ 和任意实 $u,y$ 有定义。固定 $z>0$，沿
$$
                        y=b-u g
$$
变化，$L$ 是 $u$ 的凸函数。事实上原压强在此线上凸，纯小势压强趋零，而 (3) 括号内的二次项等于 $V|b|^2+o(1)$，一阶发散项是仿射函数。令 $z\downarrow0$，得到
$$
            (\partial_u-g\cdot\nabla_y)^2D_2(u,y)\le0
                           \qquad(u\in\mathbb R,\ y\in\mathbb R^2).   \tag{6}
$$

## 消去二次型的变化

有
$$
              D_2(u,y)=A(u)+b(u)\cdot y+y^{\mathsf T}C(u)y ,
                  \qquad C(0)=0.                                   \tag{7}
$$
为看这一点，将四阶累积量按 $y$ 展开。四枚 $H$ 的系数由 $D(h)\to0$ 消失。三枚 $H$ 的系数，其零场部分至多为
$C\varepsilon^{-1}\sqrt{D(h)S(f,f;h,h)}=o(1)$，小势一次项由 (1) 消失。两枚 $H$ 在零场的系数绝对值至多为
$$
                C\varepsilon^{-2}
                  \big[S(f,f;h,h)
                     +D(f)^{1/4}D(h)^{1/4}\sqrt{S(f,f;h,h)}\big] .
$$
两处都用[两对的正性](../continuation/shift/field.md#用两对的正性估计交叉块)及平面旋转。故 (7) 成立。取 $|y|\to\infty$，由 (6) 知 $C''\preceq0$。另一方面，(4) 给 $D_2\ge0$，所以每个方向 $w$ 落在所用实扇区内时，$w^{\mathsf T}C(u)w$ 是 $[0,\infty)$ 上的非负凹多项式。这只能是仿射的，由扇区有内点即得
$$
                             C(u)=u C_1.                            \tag{8}
$$

先取 $\theta=0$，$y=(r,0)$，$r\ge0$。以下证明 $e^{\mathsf T}C_1e=0$。固定 $u\ge0$，用[二元实稳定行列式](../continuation/shift/field.md#二元实稳定行列式)于 $\mathbb E_{\varepsilon u,0} e^{-\mathrm i(aM_1+bH_1)}$。小势的正轴即第一轴，故有需要的实稳定逼近。按该文用 $\det(K+aA_0+bB_0)$ 逼近，置
$$
 P=\varepsilon^{-1} A_0^{1/2}K^{-1}A_0^{1/2},\quad
 U=\varepsilon^{-1/2} A_0^{1/2}K^{-1}B_0^{1/2},\quad
 T=B_0^{1/2}K^{-1}B_0^{1/2}.
$$
每张图都先送逼近阶数，或对有限多个导数及有限多个实场取任意精度再对角化。对数行列式给出
$$
     D_m(u,re)=2^{m-1}\lim\operatorname{tr}
                      \begin{pmatrix}P&\sqrt r U\\
                            \sqrt r U^{\mathsf T}&rT\end{pmatrix}^{2m}.
                                                                    \tag{9}
$$
由 $m=2,r=1$，三个块的 Schatten 四范数一致有界。又 $\|T\|_4\to0$，因为小势趋零且 $D(h)\to0$，$\operatorname{tr}T^2=V+o(1)$。所以 (9) 可把 $T$ 换成零，由次数最高项
$$
         a_m(u):=[r^m]D_m(u,re)
                     =\lim\operatorname{tr}(2U^{\mathsf T}U)^m .
$$
特别 $a_2$ 非负仿射且 $a_2(0)=0$。由 $0\le a_m\le a_{m-1}^{m/(m-1)}$ 及多项式性，归纳得 $a_m$ 全部仿射。用 $2U^{\mathsf T}U$ 的特征值 $\lambda_j$ 组成测度 $\sum\lambda_j^2\delta_{\lambda_j}$。和[正根的整数重数](pole.md#将二次项抵消)一样，极限由紧支矩确定，仿射依赖 $u$，每个正位置的质量都是其位置平方的整数倍。因此正位置的质量恒为零，特别 $a_3=0$，即 $\|U\|_{\rm op}\to0$。

还要排除二次质量留在零点。给上述小势后的图再加场 $s M_1/\varepsilon$，$s>0$ 为任意固定数。$H_1$ 的真实方差非负，行列式给出
$$
 0\le\Re\operatorname{tr}(T-\mathrm i s W_s)^2+o(1),\qquad
                  W_s=U^{\mathsf T}(I+\mathrm i s P)^{-1}U .
$$
确实只需在 $a=\mathrm i s/\varepsilon,b=0$ 处取负二阶对数导数。又
$$
       \|W_s-U^{\mathsf T}U\|_2
           \le s\|U\|_{\rm op}\|P\|_4\|U\|_4\longrightarrow0 .
$$
故取实部后 $0\le V-s^2 a_2(u)/4+o(1)$。任意 $s$ 均可用，遂有 $a_2=0$。由 (9) 还知 $b_1(u)=0$，因为一次系数为 $8\lim\operatorname{tr}P^2UU^{\mathsf T}$。

## 转动张量并恢复读数

仍取 $\theta=0$。由第二轴翻号，$C_1$ 为对角阵。实扇区给 $(C_1)_{22}\ge0$。再取 $y=r(1,\mathrm i\lambda)$，$r\ge0$，$0<\lambda<1$。此时 $T_y$ 在[实锥管](../../continuity/cone-source.md#实铁磁图)的闭方向内，关于磁源的零点都在虚轴，系数仍为实，故 $D_2(u,y)\ge0$。送 $r\to\infty$ 得 $(C_1)_{22}\le0$。于是 $\theta=0$ 时 $C_1=0$。

一般小角度下，$C_1$ 来自单次 $Q_\theta$ 插入。对角元只是角度零时乘 $\cos2\theta$，故仍为零。非对角元也必须为零，否则实扇区内取 $y_2$ 正负两号就与 (4) 矛盾。因此 $C=0$。由 (6) 得 $b''=0$。其常数项和一次项中第一坐标已在 $\theta=0$ 消去，转角后分别不变和乘 $\cos2\theta$。于是 $b_1=0$，再用实扇区内 $y_2$ 可取正负两号得 $b_2=0$。

所以 $D_2=A(u)$ 为非负凹多项式。取 $\theta=0,y=0$，按[仿射幂和与一访亲和度](pole.md#将二次项抵消)，所有正根参数的质量恒定，二次质量在零点的斜率也为零。该步只用一访估计，不要求 $B\to1$。一次系数在小角度仅乘 $\cos2\theta$，故各角度的 $A$ 均恒定。再用 (4) 得
$$
              |D_m|\le (D_2/\cos(8\delta))^{m/2}.
$$
多项式在有内点的整个实锥上有界，只能是常数。由 (5) 得 $F(z,u,y)=F(z,0,0)$，包括所有实 $u,y$。回到 (3)，沿 $y=-ug$ 得
$$
 \mathbb E_t\exp\left\{
       u\left[\varepsilon Q_\theta-\frac{zB}\varepsilon\cos2\theta
                            -s g\cdot(H-t\rho e)\right]\right\}\to1.
$$
取正负 $u$，再用两个角度即得 (2)。沿 $u=0$ 任取 $y$，则
$\mathbb E_t e^{s y\cdot(H-t\rho e)}=\exp(z V|y|^2)+o(1)$，因此也有带场磁矩的结论。所有结论对任意所抽子列相同，故无需保留证明中使用的进一步子列。

## 临界应用

取[偶周期磁化率端点](../continuation/README.md#阈值态与单位)的平移不变态，先送周期热力学极限，固定 $R$ 的有限图实验可取任意足够准确的偶周期近似。不把该阈值等同于自发磁化的起点。假设 W 和可积二荷纪录，取[磁窗和张量窗](../continuation/weight/apply.md#系数及实际观测)的共同子列。主磁窗的连续版本为 $F$，$G(F,F)=1$，$p=GF$。对任一非负连续紧支 $v$，取
$$
             v_i=\frac{v(i/R)}{R^3 b_R},\qquad
                  h_i=\frac{\alpha (vp)(i/R)}{R^3\sqrt{g_R}}.
$$
由[联合极限](../continuation/report/recover.md#所用的联合极限)，
$$
    V,\ B',\ J/2\ \longrightarrow\ \alpha^2 G(vp,vp),
      \qquad \kappa(M_1,H_i,H_j,H_k,Q)\longrightarrow0 .
$$
最后一式可直接把磁场作高斯平移，$Q$ 的均值至多有二次项。由[二荷实指数矩](../radiallaw/charge.md#结论)及磁矩界，(1) 只剩场强条件和混合四阶条件。

记 $\ell$ 为 $M_1$ 的磁特征函数最小模零点的模倒数。由[首个零点界 (5)](../continuation/shift/field.md#横向与覆盖窗的首个零点界)，若 $t\to\infty$、$t D(f)^{1/4}=O(1)$，且 $t\ell\to0$，则 $t^2 S(f,f;h,h)\to0$。故 (2) 适用。另一个充分条件是 $t^2 D(f+h)\to0$，用[非负窗的放大](../continuation/decay/one.md#窗的加法和两尺度比较)即得。这里以及下文均可用 $\varepsilon=1/t$。

### 选择共同的快纪录

设 $\limsup_R\log_R(R^3 b_R)>3/2$。取 $1<\rho_*<3/2$，使该上极限大于 $3-\rho_*$。记 $d_j$ 为边长量级 $2^j$ 的原点立方盒指示函数的标准化单色亏损。在一条共同子列 $R=2^j$ 上可同时要求
$$
 \boxed{\qquad
    b_l\lesssim (R/l)^{\rho_*} b_R\quad(1\le l\le R),\qquad
                       d_{j+k}\asymp_k d_j\quad(k\in\mathbb Z\text{ 固定}).
       \qquad}                                                      \tag{10}
$$
事实上 $b_l$ 按轴向距离不增，故在二进点也有同一上极限。$\log(2^{j\rho_*} b_{2^j})$ 的正跳有上界，沿无穷多个 $n$ 有长度 $n$ 的前缀末值至少为 $c n$。因此至 $n$ 至少有 $c' n$ 个历史最大值纪录，正给 (10) 第一式。另一方面 $0<d_j\le1$，由未归一亏损的单调性及[盒方差倍增](../../continuity/endpoint.md#方差单位和场)有 $d_{j+1}\ge c_0 d_j$。严格正性也可由单点未归一亏损和单调性得到。因此
$$
            \sum_{i=1}^n|\log d_{i+1}-\log d_i|\le C n .
$$
对 $1\le j\le n$，将每项先乘 $2^{-|i-j|}$ 再求和，所得各和的总和仍为 $O(n)$。故有正比例的纪录 $j$，这一加权和有共同上界。选 $j,n-j$ 同趋无穷的此类纪录，得 (10) 第二式。

若 $f$ 取固定非零非负光滑体窗按方差归一，平移一个足够小的盒放在窗的正下界区域内，再用足够大的盒盖住 $f,h$ 两窗，(10) 给出
$$
          D(f)\asymp d_j,\qquad D(f+h)\lesssim_{f,h} d_j .
$$
此处使用了平移不变性、固定倍数的方差比较及非负窗的单调性。于是只需 $t D(f)^{1/4}=O(1)$ 和 $t\to\infty$。在这一列上每个固定 $v$ 都可用 (2)，无需限定与 $f$ 的相对位置。任意有限个读数可同时使用，按线性组合允许带号 $v$。例如一个颜色块含第一轴，另一块垂直于它，则[振幅表上的线性组合](../continuation/weight/apply.md#系数及实际观测)在该场下能同时预测任意固定紧支连续窗的纵向磁涨落，取 $v$ 为该窗除以 $\alpha p$ 即可。

这里选的是满足附加比较的可积纪录。对任意预先指定的纪录，若 $t\ell$ 不趋零且混合四阶项不能忽略，以上证明尚未涵盖。所有临界结论都以 W 为前提，未证得 W 本身的矛盾。
