# 磁聚点轨道上的迹、单磁接触和归一伸缩导数

**研究推导待复核。** 取[刚性运动的对称无迹张量](shear.md)及[标量原函数](../pulse/trace.md)，令
$$
         T=T^{0,E}-I\Theta^E,\qquad
           \theta=\operatorname{tr}T=-3\Theta^E .
$$
本页的应力指标均为欧氏指标。$\mathscr P$ 表全部盒和归一磁聚点，允许再以一个固定分离二点重新定标。$S_t\Phi$ 表将位置换到 $e^t x$ 后重作同一归一。以下公式不要求单个聚点伸缩协变。

## 单磁接触是有界轨道函数的导数

记[无迹部分的单腿系数](germ.md#合并一枚应力与一枚磁点)为 $b_\Phi(r)$，令
$$
     k_\Phi(r)=2r^3\int_r^\infty b_\Phi(s)s^{-4}ds,\qquad
        \dot k_\Phi(r)=r k_\Phi'(r)=3k_\Phi(r)-2b_\Phi(r).
                                                                    \tag{1}
$$
$k_\Phi,\dot k_\Phi$ 有界，且在聚点和正半径上联合连续。$k_{S_t\Phi}(r)=k_\Phi(e^t r)$。取互异点 $x_j$ 及任意颜色，写
$$
        F=\prod_{j=1}^m\Phi^{a_j}(x_j),\qquad
          M=\langle F\rangle,\qquad
          T_F(y)=\langle T(y)F\rangle,\quad
                 \theta_F(y)=\langle\theta(y)F\rangle .
$$
在位置表内紧集上，当 $x_j$ 与其余点有固定正距，$|n|=1$，$r\downarrow0$，有
$$
 \boxed{\quad
  \begin{aligned}
   r^3 T_F(x_j+r n)
       &=\big[b_\Phi(r)nn^{\mathsf T}
                         +(k_\Phi(r)-b_\Phi(r))I\big] M+O(r^\zeta),\\
   r^3\theta_F(x_j+r n)
       &=\dot k_\Phi(r) M+O(r^\zeta)
  \end{aligned}\quad}                                              \tag{2}
$$
其中 $\zeta>0$，常数在 $\mathscr P$ 上一致。对 $r$ 的固定阶对数导数和球面上的固定阶导数亦成立。

确实对 $T^{0,E}$ 用[球面芽及各阶融合 (6)](germ.md#合并一枚应力与一枚磁点)，其余的点各用一只不交小球上的[有界代表 (3)](germ.md#一枚奇读数投到磁腿)。在互离点处，
$$
            \partial_j\langle\Theta^E(y)F\rangle
                                     =\partial_i T^{0,E}_{ij;F}(y).
$$
这里的 $j$ 是分量指标。在球面上沿法向读右侧，主项为 $\frac23 r^{-3} b_\Phi'(r)M$。因为对 $r^{-3}(nn^{\mathsf T}-I/3)$ 作散度时两项相消。误差为 $O(r^{-4+\zeta})$。积分到某个固定的小半径，端值由[三个能量幂](../pulse/trace.md#输入和结论)将点表旋到严格有序的时间轴后控制。分部积分即得
$$
             r^3\langle\Theta^E(x_j+r n)F\rangle
                    =\left(\tfrac23 b_\Phi(r)-k_\Phi(r)\right)M
                                      +O(r^\zeta).
$$
可减小 $\zeta$ 使之小于三。角微分将误差同样积分，对数微分直接用所述导数式。这证明 (2)。等价地，若 $Q_r$ 表 $r^3 n^{\mathsf T} T_F n$ 的球面平均，$D_r$ 用 $T^{0,E}$ 替换，则守恒给 $\partial_{\log r} Q_r=3(Q_r-D_r)$。这条方程也能直接取得 $k_\Phi$。

在另一端，对互异磁点表有
$$
                   |T_F(y)|\lesssim_F |y|^{-4-\zeta}
                                      \qquad(|y|\gg_F1).          \tag{3}
$$
奇数个磁腿时直接为零。偶数个磁腿时，各点的有界小球代表相乘，得内部反号偶的有界固定盒读数。对它减均值后用[普通二荷预测](../aperture/kernel.md#完整外部预测)，在距盒 $|y|$ 固定比例以外的预测为 $O(|y|^{-1-\epsilon})$，用任意固定阶范数。配以[球面芽 (1)](germ.md#真局部代表)中半径 $c|y|$ 的 $T^{0,E}$ 或一次位置导数，给 $T^{0,E}_{F}=O(|y|^{-4-\epsilon})$、$\nabla T^{0,E}_{F}=O(|y|^{-5-\epsilon})$。中心化不改结果，因一点评价为零。将 $\Theta^E_F$ 的径向导数向无穷远积分。该原函数在无穷远为零，沿 $y$ 所在法向留出 $c|y|$ 热隙时，单独 $\Theta^E$ 一端的真空范数至多 $C|y|^{-3}$。其余固定点的反射平方由 Wick 界及点间正距一致控制。故得到 (3)。

## 不同磁腿按同一半径配平

记 $\omega_2=4\pi$。以下的积分先避开每个磁点周围的半径 $r$ 小球，同一个 $r$ 用于全部磁腿。对膨胀及特殊共形速度
$$
               w(x)=x\quad\text{或}\quad
              w(x)=2(\ell\cdot x)x-|x|^2\ell ,
                    \qquad \sigma_w=\operatorname{div}w/3,
$$
成立
$$
 \begin{aligned}
   \sum_j w(x_j)\cdot\partial_{x_j}M
      &=\int_{\min_j|y-x_j|>r}\sigma_w(y)\theta_F(y)\,d^3 y\\
      &\quad +4\pi k_\Phi(r) M \sum_j \sigma_w(x_j)+O_F(r^\zeta).
 \end{aligned}                                                       \tag{4}
$$
这里 $\zeta$ 可减到不超过一。对每一枚点，平移 Ward 给
$$
           -\int_{|y-x_j|=r} n_i (T_F)_{ib}(y)\,dS
                                                   =\partial_{x_j^b}M .
$$
要用[无散 Ward (1)](shear.md#结论)，先给定局部常速度，以一份线性向量势乘光滑截断再取旋度，得支在其它点外的无散延拓。对局部旋转用二次势也可。因 $\partial_i (T_F)_{ib}=0$ 在分离处成立，该延拓可换为具有相同局部值的任意紧支延拓。先取各点周围的光滑小窗再撤去即可。于是对 $T_F$ 乘 $w$ 用散度定理。小球面上的常值速度给所述平移项，余下的一次速度由 (2) 收缩得到 $-4\pi k_\Phi(r)\sigma_w(x_j)M$，二次余项为 $O(r)$。由 (3) 大球边界即使用二次速度也趋零，证明 (4)。

特别地，在真正的伸缩不动场上，$k_\Phi$ 是常数，$\dot k_\Phi=0$。若用[单磁腿的另一套符号](../separated/sensor-ward.md#伸缩与单磁腿)，本构造的两项系数为 $\alpha=k-b,\ \beta=b$，于是 $3\lambda=4\pi k$。这里仅是接触约定的换算。没有把一个变化的 $k_\Phi(r)$ 换成一个预先指定的磁维数。

## 绝对可积的归一响应

固定一份参考点对 $G=\Phi^1(0)\Phi^1(e)$，$|e|=1$，$N=\langle G\rangle>0$。取光滑权 $0\le\chi\le1$，在零附近为一，在 $e$ 附近为零，且 $\chi(x)+\chi(e-x)=1$。可用一维光滑阶跃 $\chi(x)=h(e\cdot x)$ 取得。置
$$
           \mathcal F(\Phi)=M N^{-m/2},\qquad
           L_\Phi(y)=\chi(y)\theta_G(y)/N .
$$
则
$$
  \boxed{\qquad
   \left.\frac d{dt}\right|_{t=0}\mathcal F(S_t\Phi)
      =N^{-m/2}
         \int_{\mathbb R^3}
            \left[\theta_F(y)-M\sum_{j=1}^m L_\Phi(y-x_j)\right]\,d^3y .
         \qquad}                                                   \tag{5}
$$
积分绝对收敛且在场律上连续。确实小球内的 $|y-x_j|^{-3}\dot k_\Phi(|y-x_j|)$ 项逐点消去。对括号所余有 $C|y-x_j|^{-3+\zeta}$ 上盖。远端用 (3)，固定分离配置上的连续性由[插入的连续性](../pulse/trace.md#尺度和场律的依赖)给出。对参考对用 (4)，其积分在两端反射下相等，$\chi$ 恰分得一半，接触也只保留一枚。两式相减再令 $r\downarrow0$ 即得 (5)。对第 $j$ 份减项若还去掉其它磁点的小球，其影响趋零，因为该项在那些点光滑。这个公式只使用实际的尺度轨道，没有对测得的二点幂求导。

## 迹的单个正数

记
$$
    A(\Phi)=\langle\theta(e)\theta(0)\rangle
                         =\|e^{-H_0/2}\theta(0)\Omega\|^2 ,
                                                                    \tag{6}
$$
第二式把 $e$ 取为欧氏时间方向，仍用同一标量相位。由[三次能带与尺度](../pulse/trace.md)，$A$ 是聚点紧集上的有界连续非负函数，且
$$
                 \langle\theta(y)\theta(0)\rangle_\Phi
                     =|y|^{-6}A(S_{\log|y|}\Phi),\qquad y\ne0 .
$$
有
$$
       \boxed{\quad A(\Phi)=0
            \quad\Longleftrightarrow\quad
           \Phi\text{ 是全磁矩共形的伸缩不动场} .\quad}              \tag{7}
$$

若 $A=0$，由热因子的单射性，实时间迹场在真空上的涂抹全部为零。这里可先投到任一有限能带。对类空分离的小球中的磁多项式用[共同域局域性](../pulse/trace.md#平均一族射线)，把迹场移到真空，则其在稠密向量族上为零。形式伴随亦如此，故在共同光滑域上为零。于是全部离点的 $\theta_F$ 都为零。由 (2) 取非零点对，可见 $\dot k_\Phi(r)=O(r^\zeta)$，故 $k_\Phi(0+)$ 存在。将 (4) 用于膨胀、特殊共形及全体点表，得到磁维数 $\Delta_*=-4\pi k_\Phi(0+)$ 的两份无缺损 Ward 式。先对两点积分可知维数在 $1/2$ 与 $3/4$ 之间，再按[共形微分积分](../../ising-ii/mesh.md#第三步从一条-ward-缺损到全部相似变换和反演)得每个磁矩共形。碰撞集没有额外质量，见[磁矩的配对界](../../os/cluster.md)。二点归一的场因而伸缩不动。

反之，若 $\Phi$ 的全磁矩共形，取其球反射 Hilbert 空间。[真代表 (1)](germ.md#真局部代表)在以零为心、半径严格小于一的球内给出同一个径向态，因不同半径与球外一切读数配对相同。球反射正性和反演对普通磁律的保持使 $L^2$ 逼近也可在径向范数中使用。由 (4) 的上游[跨场伸缩 (4)](shear.md#结论)及局部代表的相容性，该态为能量三、自旋二、空间反演偶的内部单态。

在此内部单态扇区，空间反演奇的径向能量严格高于二。对单位球内有紧支撑的有界磁读数先取两类对称投影，把其缩小 $r$ 倍后与同一读数的球反演配对。该值为在径向能量谱上积分 $r^E$，且由[镜奇预测](../oddgain/mirror.md)至多为 $C r^{2+\epsilon}$。故谱在 $[0,2]$ 上为零。此类读数稠密，得到整个所述扇区的结论。按[截能生成元](../stress/radial.md#截能生成元)，共形降算子把上述自旋二态送到能量二、空间反演奇的内部单态，故它是初级。由自旋二在能量三的短化关系，散度为零，亦见[径向初级到守恒](../stress/diagonal.md#不用紧谱的分离极限)。所有互离配对由外测给出，故 $\nabla\Theta^E=0$。三次热隙上界排去常数，得 $A=0$。
