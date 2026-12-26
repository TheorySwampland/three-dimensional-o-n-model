# 不同空间窗同时加到极点尺度的磁预测

**研究推导，待复核。** 对任意固定有限 $N\ge4$，在 [W 和可积二荷纪录](../continuation/weight/README.md#临界设定与量词) 下，沿两根正交色轴同时加两个强实磁源，允许两窗不同。在另留的空轴上，用纵横交乘可以预测磁读数。这能在已抽完一种场路后，保留第二种场作余图的一访检验。方法接[匹配窗上的小势](../blocktilt/pole.md)及[分轴磁源的扇区](subwindow.md#两根磁轴的扇区)。关键是一根小的横向磁源在实数和纯虚数之间切换，混合四阶项变号，而根仍落在同一个扇区内。

## 设定与结论

取三维最近邻单位球面、零场、[偶周期磁化率端点及其固定温度选态](../continuation/README.md#阈值态与单位)。沿上述共同子列取[有限偶周期对角近似](../continuation/trace/posterior.md#单层实验)。用 $X,Y,Z,W'$ 表实际坐标乘 $\sqrt2$，$W'$ 仅为第四轴。$U$ 是固定宏观开立方体 $D$ 上的正主磁窗，$\mathbb E_0 X_U^2=1$，在磁窗单位 $1/(R^3\sqrt{g_R})$ 下收敛到 $F$，且在格盒中有一致正上下界，见[主窗](../continuation/link/response.md)。下标 $0$ 表原零场期望，置
$$
       d=1-\mathbb E_0 X_U^4/3,\qquad \varepsilon=d^{1/4}\to0 .
$$
允许 $h$ 为任何一列实权，$|h|\le C U$，在同一磁窗单位下分片常值化，趋于 $D$ 上有界函数 $H$，收敛用 $L^2$。固定 $0\le w\in C_c^\infty(D)$，写
$$
          v_i=w(i/R)/(R^3 b_R),\qquad
          p=\alpha w\,GH,\quad (GH)(x)=\int_D G(x-y)H(y)\,dy.
$$
$G$ 是所取的磁核，$\alpha$ 是[磁链系数](../tensor/apply.md#结论)，$p$ 用于格点时按磁窗单位采样。局部平方可积性使 $p$ 连续，故 $|p|\le C' U$。

令 $\sigma>0$ 固定，$b$ 为足够小的固定实数，具体只需 $|b|C<\sigma/8$。在初图按
$$
                \exp\{(\sigma X_U+bY_h)/\varepsilon\}
$$
倾斜归一，以下是这份律下的结论。参数也可随图趋于上述严格范围内的极限。
$$
 \boxed{\qquad
     \varepsilon\sum_i v_iY_i Z_i-b Z_p\longrightarrow0,\qquad
     \varepsilon\sum_i v_iZ_i W'_i\longrightarrow0 .
 \qquad}                                                           \tag{1}
$$
收敛于每个固定有限阶平均范数，且任一固定正数乘误差绝对值再取指数，期望趋一。$Z_p$ 趋于中心高斯，方差 $G(p,p)$，有全部固定矩收敛。第一式只需三根轴。没有把临界零场换成新模型，实场只用于桥展开。

## 小张量与有限个磁方向

先固定两根正交轴 $X,B$，后者可在 $X$ 的正交补内任选。设
$$
  T=e_X e_X^{\mathsf T}-e_B e_B^{\mathsf T},\qquad
  Q_T=\tfrac12\sum_i v_i(X_i^2-B_i^2).
$$
取 $X,B$ 及其余正交轴为坐标系，$\mathbf X$ 是整组坐标，$\mathbf X_A=\sum_c X^c_{A_c}$，每个 $A_c$ 为实或复格点窗。每轴使用同一有限个实窗张成的空间，基窗由 $U$ 的固定倍数支配，含 $U$，均有上述 $L^2$ 极限。选窗数固定，允许极限中出现线性关系。把 $e_X U$ 的一个小实系数邻域叫作实邻域，在其中 $A_X\ge U/2$，其余轴绝对值的欧氏范数逐点至多 $A_X/4$。也可在任何满足这两条严格不等式的位置工作，首项可先统一除一个正数。

以 $\mathbb E_{q}$ 表乘 $e^{q Q_T}$ 后归一，$V_q(A,C)=\mathbb E_q[\mathbf X_A\mathbf X_C]$ 用双线性延拓。$|q|$ 小时有
$$
        V_q=V_0+q V'_0+q^2 V''_0/2+O(|q|^3).                     \tag{2}
$$
在固定有界系数集上一致。这来自[格点二荷小指数矩](../radiallaw/charge.md#结论)、单轴次高斯界和 Cauchy。$A$ 的各个极限窗记作 $\mathcal A_c$。令 $R_A$ 是极限向量窗
$$
                   \alpha w\,T G\mathcal A
$$
按格点磁单位的采样，必要时把这些窗加入有限列表。对每个固定 $A,C$，有
$$
       V'_0(A,C)-V_0(R_A,C)\to0,\qquad
       V''_0(A,A)/2-V_0(R_A,R_A)\to0 .                             \tag{3}
$$
确实[零场的张量分解](../continuation/report/recover.md#所用的联合极限)中二次项为 $\frac\alpha2\int w\,\mathbf X^{\mathsf T} T\mathbf X$，剩余张量与磁场独立，故在磁协方差的前两阶导数中消去。高斯部分两次插入依次给出 $G\alpha w T G$、$2G\alpha w T G\alpha w T G$。也可用[零场系数](../continuation/weight/apply.md#系数及实际观测)分别计算两条对角轴，其它轴为零，混合方向再极化。只对零场固定阶使用这些极限。窗在 $L^2$ 下的逼近按磁核的算子范数和固定阶矩界处理。

## 切换实源和纯虚源

以 $z$ 为复变量，$q=\varepsilon u$，定义
$$
 \begin{aligned}
  F_\varepsilon(z,u,A)
    &=\mathbb E_{\varepsilon u}
          e^{\sqrt{2z}\mathbf X_A/\varepsilon}
          \exp\{-z V_{\varepsilon u}(A,A)/\varepsilon^2\},\\
  D_{m,\varepsilon}(u,A)
    &=(-1)^{m-1}m [z^m]\log F_\varepsilon(z,u,A),\qquad m\ge2 .
 \end{aligned}
$$
在实 $u\ge0$ 使用锥定理，$Q_T$ 是常数减横向非负二次型。令 $A_X\ge c U$，其余每一轴可取纯实或纯虚方向，逐点绝对值的欧氏范数至多 $A_X/4$。则磁源 $r\mathbf X_A$ 在 $|\Re r|>|r|/4$ 无零，由[逐点锥条件](../../continuity/cone-source.md#实铁磁图)及全体翻号即可，零权用小正源逼近。这里带单点势时用的是本单元的二次型版本，未直接套用只含边与磁源的 [D’Ambrosio 定理 1.1](https://hexagonmath.org/pdf/2612.05780v1#page=1)。各轴独立翻号使系数实，且只含各轴的偶次。故
$$
  F_\varepsilon=\prod_j(1+c_jz)e^{-c_jz},\qquad
  |\arg c_j|\le\theta_*=2\arcsin(1/4)<\pi/4,\qquad
  \cos(2\theta_*)\sum_j|c_j|^2\le D_{2,\varepsilon}=\sum_j c_j^2 .    \tag{4}
$$
这是[两轴扇区](subwindow.md#两根磁轴的扇区)的同一分解。特别
$D_{2,\varepsilon}=-\operatorname{cum}_{\varepsilon u,4}(\mathbf X_A)/(3\varepsilon^4)$，是 $A$ 的四次齐次多项式。

首先对所有共同空间窗 $A=e f$，$e$ 为实色向量，$f$ 属于上述实系数空间，证明 $D_{2,\varepsilon}$ 在固定有界集上一致有界。只需取 $e$ 近 $e_X$、$f$ 在 $U$ 的小实邻域，保证 (4) 及 $c U\le f\le C U$。这是因为多项式在固定非空开集上的上确界控制每个系数。以 $e$ 单位向量为例，其长度可吸收进 $f$。由[单窗亏损的单调](../continuation/decay/one.md#窗的加法和两尺度比较)，$f$ 按自身方差归一后亏损为 $O(\varepsilon^4)$。在原图按 $e^{\sqrt{2z}\mathbf X_A/\varepsilon}$ 倾斜，固定 $z>0$，期望记为 $\mathbb E_{z,A}$。由[普通桥的一访损失](../continuation/space/pole.md#一访的损失)，
$$
    \left|\varepsilon\mathbb E_{z,A}Q_T
                        -z V'_0(A,A)/\varepsilon\right|
                          \le C z^{3/2}.                           \tag{5}
$$
确实沿 $e$ 作纵轴，$Q_T$ 的实场均值等于沿该轴的差平方均值乘 $e^{\mathsf T}Te$，零点导数同样。该引文给单位窗场强 $t=\sqrt{2z V_0(A,A)}/\varepsilon$ 时的均值误差 $O(t^3\varepsilon^2)$，常数不随固定的 $z$ 改变。二荷二阶矩由小指数界保证。

$\log F_\varepsilon(z,0,A)\ge-Cz^2$ 由单轴乘积得到。对 $e^{\varepsilon uQ_T}$ 用 Jensen，
$$
 \log F_\varepsilon(z,u,A)
 \ge\log F_\varepsilon(z,0,A)+\varepsilon u\,\mathbb E_{z,A}Q_T
       -\log\mathbb E_0 e^{\varepsilon uQ_T}
       -z[V_{\varepsilon u}(A,A)-V_0(A,A)]/\varepsilon^2 .
$$
由 (2)、(5)，在 $z=1$ 和有界非负 $u$ 上有一致下界。按[扇区损失 (4)](../blocktilt/pole.md#控制缩放后的根)，每个根对负对数的贡献至少是 $c\min(|c_j|,|c_j|^2)$，故得到共同窗的所称界。

其次，取任意两根轴，能在它们上取**不同**的实窗。先用 $A=e_X f+\lambda e_j h$，$j\ne X$，$f$ 近 $U$，$h$ 在固定系数盒中。取固定足够小的 $\lambda_0>0$，使 $\lambda=\lambda_0,\mathrm i\lambda_0$ 都满足 (4)。由于翻号对称，
$$
 D_{2,\varepsilon}(u,A)=
 D_{2,\varepsilon}(u,e_X f)+\lambda^2 P_{Xj}(f,h)
                        +\lambda^4 D_{2,\varepsilon}(u,e_j h).
$$
两次取值均非负，首末两项已受控，故中项绝对值受控。再以
$A=e_X U+\lambda_0 e_i h+\lambda e_j g$，$i,j\ne X$ 互异，同样用实数和纯虚数取值。除 $P_{ij}(h,g)$ 外的项刚已全部受控，故这项也有界。对窗系数作多项式延拓。这样包括所有混合项，因为仅有各轴的偶次。特别在实邻域上 (4) 给出全部根的模平方和一致上界。

## 正规性和消去小势

取任一进一步子列。可再抽列使 $F_\varepsilon$ 在 $(z,u,A)$ 的每个复紧集上一致收敛到整函数 $F_*$，且 $D_{m,\varepsilon}$ 收敛到在 $u$ 上次数至多 $2m$、在 $A$ 上为 $2m$ 次齐次的多项式 $D_m$，收敛含各阶固定导数。

给出细节。在实邻域及 $0\le u\le1$，(4) 和模平方和上界给 $|F_\varepsilon|\le e^{C|z|^2}$，故 $[z^m]$ 至多 $(C/\sqrt m)^m$。另一方面，在 $|q|\le c$、$A$ 的系数在任意固定复紧集内，未作 $\varepsilon$ 缩放的
$$
  \mathbb E_q e^{\sqrt{2y}\mathbf X_A}\exp\{-y V_q(A,A)\}
$$
由小指数矩和磁次高斯界至多 $C e^{C|y|}$。于 $|y|=m$ 提取系数后，以 $q=\varepsilon u$ 展开到 $u^{2m}$，再乘 $\varepsilon^{-2m}$，所得 $[z^m]$ 在每个固定复紧集上的截断误差至多 $\varepsilon(C'/m)^m$。此时是有限多个变量中逐个次数至多 $2m$ 的多项式。从实邻域内的一个小盒及 $0\le u\le1$，逐变量用[等距插值](subwindow.md#两根磁轴的扇区)传到给定复紧集，至多多付 $C''{}^m$。系数由此可逐阶抽取再一致求和。取对数系数只用有限和积，$u$ 的次数界亦保持。实邻域的正 $z$、$u\ge0$ 上 $F_*>0$，因为 (4) 给每个因子的对数模下界 $-C|c_j z|^2$，根的模平方和有界。

固定实邻域内的 $A$，$z>0$。考虑实凸函数
$$
    u\longmapsto \log\mathbb E_0
          \exp\{\sqrt{2z}\,\mathbf X_{A-\varepsilon uR_A}/\varepsilon
                                      +\varepsilon u Q_T\}.
$$
可先给原来的窗列表添加 $R_A$，再抽子列，若要对一批 $A$ 同时使用，只需添加原列表每个窗的一份像。按 (2)、(3)，其中磁二次项为
$$
  \frac{z}{\varepsilon^2}V_0(A,A)+
       \frac{zu}{\varepsilon}[V'_0(A,A)-2V_0(A,R_A)]
       +zu^2[V''_0(A,A)/2-2V'_0(A,R_A)+V_0(R_A,R_A)]
       +O(\varepsilon).
$$
固定有界 $u$ 上二次系数趋零，纯势压强也趋零。去掉仿射项再取极限，得 $\log F_*(z,u,A)$ 在 $u\ge0$ 凸。这里 $A-\varepsilon uR_A$ 的系数趋于 $A$，使用的是整个有限列表上的正规性。

送 $z\downarrow0$，$z^{-2}\log F_*\to-D_2/2$。故对实邻域内的 $A$，$D_2(u,A)$ 是关于 $u\ge0$ 的非负凹多项式，至多仿射。高次系数在实开集为零，故对所有复 $A$ 亦为零。记斜率为 $P(A)$。

## 一次系数

先取 $A=e_X f$，$f$ 在 $U$ 的小实邻域。这时 (4) 的 $c_j$ 全非负实，故对 $u\ge0$，$0\le D_m\le D_{m-1}^{m/(m-1)}$。由 $m/(m-1)<2$，对 $m\ge3$ 归纳得各个 $D_m$ 都至多仿射。按[匹配窗的实根幂和](../blocktilt/pole.md#将二次项抵消)，极限中 $D_m$ 对 $m\ge3$ 必为常数。具体地，$\sum_j c_j^2\delta_{c_j}$ 在固定 $u$ 时有公共紧支撑，矩极限给唯一的极限测度 $\mu_u$。对每个固定 $u$ 可把 $\mu_u,\mu_0,\mu_1$ 支撑放入同一个紧区间，按所有矩的仿射性得 $\mu_u=(1-u)\mu_0+u\mu_1$。正位置 $x$ 的极限质量是 $x^2$ 的整数倍，因任何离零有正距的区间上根数有界。于是这质量对 $u$ 仿射且取离散值，必为常数。离开原点只含局部有限个原子，故仅 $D_2$ 的零位置质量可变。

在 $z=0$ 展开再延拓，
$$
           F_*(z,u,A)=F_*(z,0,A)e^{-P(A)u z^2/2}.
$$
由正规性可于 $u=0$ 求导，按 (5) 得 $|P(A)|z^2/2\le C z^{3/2}$，此式对任意固定 $z>0$ 成立，故 $P(A)=0$。对 $A=e f$，$P(A)$ 来自一次 $Q_T$ 插入，按原图绕 $e$ 的旋转平均，它等于 $P(e_X f)$ 乘 $|e|^2 e^{\mathsf T}Te$。因此每根轴的纯项斜率都为零，亦用多项式延拓到全部窗。

最后，在[切换实源和纯虚源](#切换实源和纯虚源)使用的每条射线上，$D_2$ 仍是 $u$ 的仿射函数，且按 (4) 在 $[0,\infty)$ 非负。故 $P(A)\ge0$。两条射线仅有混合项的斜率，取 $\lambda=\lambda_0,\mathrm i\lambda_0$ 时它们互为相反数，故为零。先处理有主轴的一对，再处理其余各对，得所有 $P(A)=0$。这样在实邻域及 $u\ge0$，
$$
       |D_m(u,A)|\le (D_2(0,A)/\cos(2\theta_*))^{m/2}.
$$
有界多项式为常数，故 $D_m$ 全与 $u$ 无关。再用系数的多项式延拓及 $z$ 的整函数唯一性得到
$$
                    F_*(z,u,A)=F_*(z,0,A).                        \tag{6}
$$

## 恢复同时加场的预测

固定 $A=e_X\sigma U+e_Y b h$，取 $z=1/2$。这在所需的任一 $X$ 为主轴的正交基内都满足 (4) 的角度余量。由 (6)、(2)、(3) 在 $A-\varepsilon uR_A$ 上的展开，对每个固定实 $u$，
$$
    \mathbb E_{1/2,A}\exp\left\{u\left[
     \varepsilon Q_T-\mathbf X_{R_A}-
     \varepsilon^{-1}\big(V'_0(A,A)/2-V_0(A,R_A)\big)
                 \right]\right\}\longrightarrow1 .                 \tag{7}
$$
因为极限压强校正在分子分母相同，且未变形极限在此处严格正。正负 $u$ 同时使用，得到括号内的量于全部有限阶平均范数趋零，并有任意固定强度的模指数矩收敛到一。这里无需初始混合磁窗矩的收敛速度。

将 $B$ 先取 $(Y-Z)/\sqrt2$，再取 $(Y+Z)/\sqrt2$。两份 $Q_T$ 之差为 $\sum v_iY_iZ_i$，对应两份 $R_A$ 之差为 $b e_Z p$。原图磁源不含 $Z$，故两份定心之差由 $Z$ 反号恰为零。改用 $(Z\mp W')/\sqrt2$，则 $R_A$ 的差为零。两次相减就得到 (1)。对固定 $r$，在 $u=0$ 时把 $A$ 换成 $A+\varepsilon r e_Z p$，两份 $F_*$ 同样抵消，剩余二次项给 $Z_p$ 的高斯矩母函数。收敛在 $r$ 的复紧集上一致，故有全部固定矩。任一子列都可重复抽取，结论遂对整列成立。
