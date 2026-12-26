# 单极背景下的热场与单点系数

**研究推导，待复核。** 采用[互离细管及补偿反荷](string.md)和[共同热窗、物质流](joint.md)。令 $\boldsymbol d=(d_1,\ldots,d_k)$ 为任意固定整数荷，点 $x_i$ 互异，允许非中性。记 $\Phi_{\boldsymbol d,x}=\sum_i\Phi_{d_i,x_i}$ 为给定点表的磁单极闭桥相位，按[磁场约定](../lattice/holonomy.md#结论)取值模 $2\pi$。每个单位荷的球面通量为 $2\pi$。

## 结论

取实光滑紧支标量窗 $f$ 及实光滑紧支联络 $b$。在原连续物质流和热场联合律上置
$$
    T_r(f)=\frac1{e r^2}T(f(\cdot/r)),\qquad
              K_r(b)=K(r^{-1}b(\cdot/r)).
$$
令 $A_\eta$ 是从 $x_i$ 到 $x_i+L v$ 的[平滑线段势之和](string.md#结论和顺序)。有
$$
 \boxed{\begin{aligned}
    &\lim_{L\to\infty}\lim_{\eta\downarrow0}\lim_{r\downarrow0}
       \frac{\mathbb E_{\rm mat}
             e^{iT_r(f)+iK_r(A_\eta+b)}}
            {\mathbb E_{\rm mat} e^{iK_r(A_\eta)}}\\
    &\qquad=\exp\int
       \left[e^{iO_f}\cos(\Phi_{\boldsymbol d,x}+\Phi_b)
                     -\cos\Phi_{\boldsymbol d,x}-i O_f\right]\,d\Lambda .
 \end{aligned}}                                                     \tag{1}
$$
此式可以在任意固定阶对任意有限组实源求导。记 $b=0$ 时右边的热场律为 $\mathbb P^{\boldsymbol d,x}$。它是**正概率律**，等于磁单极联络下自由复标量的 Wick 平方加上一份确定的均值 $m_{\boldsymbol d,x}(z)$。单荷 $d\ne0$ 放在原点时，有
$$
 \boxed{\begin{aligned}
    m_d(z)&=-\frac{\mathfrak a_d}{2\pi |z|},\\
    \mathfrak a_d
        &=s-\sum_{j=0}^\infty
                \left(\frac{t_j}{\sqrt{t_j^2-s^2}}-1\right)>0,
       \qquad s=|d|/2,\quad t_j=j+s+\tfrac12 .
 \end{aligned}}                                                     \tag{2}
$$
多荷时，$D_i=\min_{j\ne i}|x_i-x_j|$，$0<|z-x_i|\le D_i/4$，则
$$
         m_{\boldsymbol d,x}(z)
                   =-\frac{\mathfrak a_{d_i}}{2\pi|z-x_i|}
                                      +O_{\boldsymbol d}(D_i^{-1}).
\tag{3}
$$
所有这些系数都针对 (1) 的**相对插入**，包含已在定义中指定的极限次序。未断言在固定物理间隔上存在同样的原格局域磁荷算符。

## 回路积分中的三次极限

$r\downarrow0$ 时用[共同短距特征泛函](joint.md#结论)及 $\dot H^{1/2}$ 逼近。对固定 $L,\eta$，只需按[物质流二次型](polarization.md#含接触项的窗比较)在平方均值逼近 $A_\eta$，其余有限次读数的乘积有共同高次矩界。以 $\Theta$ 表暂时的 $\Phi_{A_\eta}$。分子和分母取对数相减。$f=0$ 时其余两个极限已由[平滑弦的交叉估计](string.md#互离曲线的可积控制)给出。新增部分的被积函数为
$$
          (e^{iO_f}-1-iO_f)\cos(\Theta+\Phi_b)
                        + iO_f(\cos(\Theta+\Phi_b)-1).
\tag{4}
$$
第一项由占时平方支配。第二项按 $|O_f|(|1-e^{i\Theta}|+|1-e^{i\Phi_b}|)$ 控制。与光滑势的交叉可积由二阶矩。逐管撤去 $\eta$ 时，短时根点 $z$ 处的 $\|O_f\|_2\le C_f t(1+|z|)^{-2}$，因为在支撑外可用到达支撑的位移矩界。在 (4) 中和[线段距离估计](string.md#互离曲线的可积控制)合用，短时积分一致有限且趋零的时间尾可一致舍去。长时用[占时的长桥界](soup.md#格上同时读取两类测试)，根点积分后的二阶范数至多 $C_f\sqrt t$，与线段相位的同阶界相乘也足够。固定时长的极限用桥避开给定直线、根点截断和 Cauchy–Schwarz。

移走远端反荷时，每个单荷相位差在根点与桥空间的二阶范数是 $C_d' t^{3/4}$。与占时的 $C_f\min(t,\sqrt t)$ 相乘后按 $t^{-5/2}dt$ 可积。固定时长由根点的平移弱收敛即可。对于 (4) 第一项也可直接用可积支配，固定时长的远端相位趋向一。混合求导至少两阶时，按[占时与线积分的各次可积性](soup.md#连续积分)即可。只有一次导数时，保留补偿项相消，使用以上两种二阶交叉估计。由此得到 (1)，以及对其联络和热源求导的结论。

## 热场在背景中的概率解释

在去掉荷位置的空间上，取给定单极的局部原始势和整数电荷的单位圆过渡函数。对时长 $t$ 的桥从 $z$ 到 $z'$ 作相位平行移动，取期望乘自由热核，记为 $p_t^{\boldsymbol d,x}(z,z')$，方向约定使闭路相位为 $e^{i\Phi_{\boldsymbol d,x}}$。可沿每条路径使用[局部势与弦的分段法](../lattice/holonomy.md#结论)；桥几乎必然避开有限点集，重合分片内的梯度链式法则和过图相位使结果确定。两端分别在各局部图读取。该核受普通热核支配，反向和桥分段给自伴及半群性，故其每个时刻的型非负。设
$$
              C_{\boldsymbol d,x}(z,z')
                         =\int_0^\infty p_t^{\boldsymbol d,x}(z,z')\,dt .
$$
它是复标量高斯协方差，$|\cdot|$ 至多 $1/(2\pi|z-z'|)$。对紧支测试按自由核支配定义，正半定性由半群性。以相位对称复高斯截面 $\phi$ 读取：$\mathbb E\phi(z)\overline{\phi(z')}=C_{\boldsymbol d,x}(z,z')$，$\mathbb E\phi(z)\phi(z')=0$。核只需按分布意义，零背景时每个实分量恰为 $G_0$。模平方的中心化可在每张图用卷积和减期望，再拼合测试；限制盒上的协方差为 Hilbert–Schmidt 核，平滑逼近在该范数中收敛，故对应二次读数在均方收敛。换图时两端的相位在同点抵消，可由相同的核逼近验证。删去荷点小球时方差代价由局部可积的 $|z-z'|^{-2}$ 控制。

在 (1) 取 $b=0$。对单个热源求一次导数，依[占时动根](soup.md#连续积分)得到均值密度
$$
                m_{\boldsymbol d,x}(z)=
             \int_0^\infty
                  [p_t^{\boldsymbol d,x}(z,z)-p_t^0(z,z)]\,dt .
\tag{5}
$$
可先用 $1-\cos\Phi\ge0$ 和非负测试，交换后用 (4) 的有限性。对 $k\ge2$，联合累积量等于
$$
       \sum_{\text{有向循环 }(j_1\ldots j_k)}
          \int \prod_{a=1}^k
             f_{j_a}(z_a)\, C_{\boldsymbol d,x}(z_a,z_{a+1})
                             \ d^3 z_1\cdots d^3 z_k,\quad z_{k+1}=z_1 .
$$
因为在标记时刻分段，积分每个时长间隔分别得到一份有相位的核，逆序循环自动配上共轭。它与 $:\!|\phi|^2\!:$ 的累积量一致。所有绝对值由零背景的循环迹控制，故有共同的零点解析盘。沿任一实振幅轴，(1) 在一条复带解析：去掉线性项后用 $\int |O_f|^2 e^{c|O_f|}\,d\Lambda<\infty$，这是[占时循环界](soup.md#连续积分)的推论。高斯 Wick 平方的特征函数也在相应小带解析。沿实轴延拓即得所述概率律。此处只识别 $b=0$ 的热场边缘，未对 (1) 的全联络方向作正定性断言。

## 单荷的精确系数

取 $s=|d|/2$，$t_j=j+s+1/2$，$\nu_j=\sqrt{t_j^2-s^2}$，$\beta_j=j+1/2$。按[球面单极谱与径向热核 (2)](../lattice/index.md#用桥积分取迹)，半径 $r$ 处每一级角核对角由旋转不变等于重数 $2t_j$ 除以 $4\pi$。故 (5) 在 $z\ne0$ 处将 $v=r^2/t$ 作积分变量，给
$$
   2\pi r\, m_d(z)
      =\int_0^\infty e^{-v}
          \sum_{j\ge0}\big[t_j I_{\nu_j}(v)
                          -\beta_j I_{\beta_j}(v)\big]\frac{dv}{v}.
\tag{6}
$$
右侧对角热迹差非正。为避免分开两个发散和，先将 $e^{-v}$ 改为 $e^{-v\cosh u}$，$u>0$。由[带指数的 Bessel 积分](../lattice/index.md#用桥积分取迹)再对其指数参数积分，有
$$
       \int_0^\infty e^{-v\cosh u} I_\nu(v)\frac{dv}{v}
                          = e^{-\nu u}/\nu,\qquad \nu>0 .
$$
正的两部分各自可求和。此时 (6) 为
$$
  \sum_{j\ge0}\left(\frac{t_j}{\nu_j}-1\right)e^{-\nu_j u}
       +\sum_{j\ge0}(e^{-\nu_j u}-e^{-t_j u})
       +(e^{-su}-1)\frac{e^{-u/2}}{1-e^{-u}} .
$$
首和因系数 $O_d((1+j)^{-2})$ 可直接取极限。中和至多
$C_d u\sum_{j\ge0}(1+j)^{-1}e^{-c_d(1+j)u}=o(1)$，最后一项趋于 $-s$。对整体非正被积函数用单调收敛得到 (2)。系数严格为正也可由[单荷常数 $C_d>0$](../lattice/holonomy.md#结论)和 $1-\cos\Phi_d\ge0$ 看出。后者使时长一的空间积分严格正，且单荷的每个时长按伸缩有同一严格性，故 (5) 不可能恒零。

最后若靠近某一枚荷，在距离其余荷至少 $3D_i/4$ 时，时长 $t\le D_i^2$ 的桥上，去掉其它所有荷所改的相位期望至多 $C_{\boldsymbol d}t/D_i^2$。在半径 $D_i/4$ 的球内用[局部径向势](../lattice/holonomy.md#两个连续函数的估计)及两半程的停止估计即可，出球用位移矩。其余时长用二。乘自由热核对角 $(2\pi t)^{-3/2}$ 积分得到 $O_{\boldsymbol d}(D_i^{-1})$，即 (3)。
