# 在同一格距列上移动的规范磁通窗

**研究推导，待复核。** 延续[两个长度](infrared.md)。以下给出在 GG 各层上直接移动测试的估计。第一部分只接续[中间步方差](../diagonal/fluctuation.md)和[高斯条件投影](../diagonal/projection.md)，用两个折到同一动量的模板抵消条件损失。第二部分从层上的统一谱隙及连续低动量系数确定移动长波窗的余项。两个结果分别适用于 $1\ll R\ll 5^N$ 和 $R\gg5^N$，不要求先固定一份极限场再伸缩。

## 单位和量词

固定 GG 的 $\kappa,d=\delta_0$，在允许的同一次选数中保留[中间步历史](../diagonal/history.md)及下文所用的弱耦合系数条件，然后固定充分大的 $\ell$。写
$$
  m=5^N,\qquad a_{\rm G}=d/m,\quad E_0=e^{-\ell},\quad
  g=E_0/\sqrt m,\quad e=E_0/\sqrt d,\quad c_e=e/(2\pi),\qquad
  L=dR/m.
$$
这里 $m$ 是粗格单位里的细格步数，$L$ 是观察窗在 GG 单位下的物理长度。环面极限先于 $N$。取 $H\in C_c^\infty(\mathbb R^3;\mathbb R^3)$，$G_R(H)=\sum X^{\rm G}_b\int_{b/R} H$ 是[单位磁通读数](infrared.md#两个长度的选择)，对应 GG 测试 $L^{-1}H(\cdot/L)$。记
$$
       Z_R(H)=\frac{G_R(H)}{c_e\sqrt L}.
$$
$Z_R$ 对动能归一化曲率 $\mathfrak f=F/g$ 使用 $R^{-3/2}$ 乘沿边平均值的离散测试。下文 $P_T$ 为连续横向投影。

## 中间尺度的 Maxwell 界

存在 $\alpha>0$ 使任意层律上 $1\le R\le m$ 时
$$
    \boxed{\qquad
      \left| E Z_R(H)^2-\|P_T H\|_2^2\right|
           \le C_H\left(R^{-2}+(R/m)^\alpha\right).
           \qquad}                                                   \tag{1}
$$
于是 $R\to\infty$ 且 $R/m\to0$ 时，$Z_R$ 在任意固定组测试上按联合律和全部固定阶矩趋于 $W(P_T H)$，$W$ 为三分量实白噪声。特征函数和矩误差可取 $C(R^{-2}+(R/m)^{\alpha/2})$。这里的 $R$ 可以随 $N$ 任意移动。固定有限个细格步的局部结论另见[联合紫外极限](../diagonal/ultraviolet.md)。

**层上非负的差。** 在无限细格按胞起点作 Fourier 变换，动量环面为 $[-\pi,\pi)^3$，积分用归一 Haar。$P_{\rm f}(k)$ 是恰当二形式投影，使用星号时也作相应换轴、变号、平移。写 $\Sigma_N$ 为 $\mathfrak f$ 的协方差。由平移不变、[高斯支配与闭性](maxwell.md#定理二分出-coulomb-自能)，
$$
               0\preceq D_N(k)=P_{\rm f}(k)-\Sigma_N(k)\preceq I .
$$
协方差是有界平移不变算子，因此乘子按几乎处处取值，零频无原子。$P_{\rm f}$ 作为 $\ell^2$ 投影时，闭二形式空间就是有限支撑恰当形式的闭包，可在各个非零频率验证。

取整数 $i$ 使 $s=5^{N-i}\le R<5s$，设 $\ell_i=\ell+(i/2)\log5$。先令 $i$ 足够大，后将常数放大到其余情形。令 $B_s=s^{-1/2}\mathcal Q_s$ 为从细格到第 $i$ 层的面平均，$B=B_5$ 是向更粗一格的一步。这里按[投影页的线尺度下标](../diagonal/projection.md#有限环面)书写，$\mathcal Q_s$ 表示 $\log_5 s$ 次迭代。记
$$
 C_s=B_s P_{\rm f} B_s^*,\qquad D_{N,s}=B_s D_N B_s^*.
$$
由[中间步方差下界 (1)](../diagonal/fluctuation.md#结论)和[条件投影 (1)](../diagonal/projection.md#有限环面)，先对固定 $N,i$ 送原环面到无限，存在 $b>0$ 使
$$
    0\le (v,D_{N,s} v)
       \le C\|B C_s v\|_2^2+C e^{-b\ell_i}\|v\|_1^2                \tag{2}
$$
对第 $i$ 层上支在半径 $\exp(\ell_i/100)$ 以内的任意模板成立。齐次性由应用于 $\|v\|_1=1$ 的界得到。复模板按实虚部分开。$B C_s v$ 是实空间中被下一次平均读到的部分。

**折回频率。** 按[条件投影 (3)–(4)](../diagonal/projection.md#像空间的统一谱下界)，取 $b_s(u)=s^{-1}\sum_{j=0}^{s-1}e^{iju}$，令 $R_s(k)$ 为面指标上的对角阵，第 $\mu\nu$ 项为
$$
            b_s(k_\mu)^2 b_s(k_\nu)^2 b_s(k_\lambda),
$$
$\lambda$ 为剩余轴。在当前层动量 $\theta$ 上有
$$
 \begin{aligned}
 C_s(\theta)&=\sum_{sk=\theta} R_s(k)P_{\rm f}(k)R_s(k)^*,\qquad
       c_0 P_{\rm cur}(\theta)\preceq C_s(\theta)\preceq P_{\rm cur}(\theta),\\
 D_{N,s}(\theta)&=\sum_{sk=\theta} R_s(k)D_N(k)R_s(k)^* .
 \end{aligned}                                                      \tag{3}
$$
等式中的动量都模 $2\pi$。第二行由同一平均算子展开，$P_{\rm cur}$ 是当前格上恰当形式投影。对于下一步 $B$，不同频率 $\theta$ 折到 $5\theta$，同一折回类上的 Fourier 值由 $R_5(\theta)$ 乘原值后求和，另有公共因子 $5^{-3/2}$。由离散 Stokes，$R_5(\theta)$ 将当前格的恰当平面送到 $5\theta$ 的恰当平面。只要两处频率非零且 $R_5(\theta)$ 可逆，这就是两平面之间的双射。

取 $0<\rho<1/100$，删去任一坐标距 $(2\pi/5)\mathbb Z$ 小于 $2\rho$ 的频率带，其余区域记 $G_\rho$。在带宽 $\rho$ 之外，$R_5(\theta)^{-1}$、$C_s(\theta)$、$C_s(\theta)^\dagger$ 及其至八阶导数均以 $C\rho^{-K}$ 控制，$K$ 与 $s$ 无关。这里 $\dagger$ 为像空间上的逆。确实，首项是固定三角多项式的倒数，远离上述有限个零面。对 $C_s$ 用 (3) 与 $k=(\theta+2\pi n)/s$。每个一维因子及相应阶数的 $\theta$ 导数以 $C_j/(1+|n_l|)$ 控制，$n_l\ne0$ 时用
$$
       b_s((\theta_l+2\pi n_l)/s)
             =\frac{1-e^{i\theta_l}}{s(1-e^{i(\theta_l+2\pi n_l)/s})}
$$
并取 $|n_l|\le (s-1)/2$，零项直接微分平均。投影的相应导数至多 $C_j\rho^{-j}$，由非零频率的格梯度符号及 $\partial_\theta k=I/s$ 即得。故 (3) 的求和由 $\prod_l(1+|n_l|)^{-2}$ 支配。最后取 $C_s+I-P_{\rm cur}$ 的矩阵逆再减去 $I-P_{\rm cur}$，由统一下界可逐次求导。频域环面的局部坐标变换只使折回项重新编号。

**抵消条件损失。** 取一个固定的有限光滑单位分拆 $\phi_j$，每个支撑的直径小于 $\pi/5$。乘上光滑截断，得 $\psi_j$ 在 $G_\rho$ 上等于 $\phi_j$，在带宽 $\rho$ 内为零，至八阶导数至多 $C\rho^{-8}$。令 $h=(2\pi/5,0,0)$。对每个 $j$ 和每个面单位基向量 $a$，在 $\operatorname{supp}\psi_j$ 及其平移 $h$ 上分别规定
$$
 \begin{aligned}
     \widehat v(\theta)&=\psi_j(\theta) a,\\
     \widehat v(\theta+h)&=-\psi_j(\theta) C_s(\theta+h)^\dagger
                   R_5(\theta+h)^{-1}R_5(\theta) C_s(\theta)a .
 \end{aligned}                                                      \tag{4}
$$
其余取零。两个支撑不交，平移保持所删频带；由两平面的双射，$R_5(\theta+h)^{-1}R_5(\theta) C_s(\theta)a$ 正在 $C_s(\theta+h)$ 的像内。因而 $B C_s v=0$。这个选择保留第一个小片上任意方向的值，第二片只用来满足约束。

由八阶导数界可得 $|v_x|\le C\rho^{-K}(1+|x|)^{-8}$，增加固定 $K$ 即可。把 $v$ 截到允许半径，所失 $\ell^1$ 范数至多 $C\rho^{-K} e^{-\ell_i/20}$。用 (2)、$0\preceq D_{N,s}\preceq I$ 和 $\|BC_s\|\le1$，恢复截断后
$$
                  (v,D_{N,s}v)\le C\rho^{-K'}e^{-b'\ell_i}.
$$
在 (4) 只保留第一片的二次型即为下界，因为 $D_{N,s}$ 是非负乘子，两个支撑不交。对三方向和全部小片求和，利用 $\sum_j |\psi_j|^2\ge c_1$ 于 $G_\rho$，得到
$$
            \int_{G_\rho}\operatorname{tr}D_{N,s}(\theta)\,d\theta
                                  \le C\rho^{-K'} e^{-b'\ell_i}.    \tag{5}
$$

**回到第 $N$ 层。** 若 $sk\in G_\rho$，在细格主胞上
$$
               |b_s(k_l)|\ge c_2\rho(1+R|k|)^{-1}.
$$
因此 (3) 第二行与 (5) 给
$$
       R^3 \int_{sk\in G_\rho}
                 \frac{\operatorname{tr}D_N(k)}{(1+R|k|)^{10}}\,dk
                  \le C\rho^{-(K'+10)} e^{-b'\ell_i}.
$$
换元给出的 $R^3/s^3$ 有界。在删去带内直接用 $D_N\preceq I$。以 $q=Rk$ 为变量，删去区域是三个坐标上相距常数量级的周期条带的并，每带宽度 $O(\rho)$，故带内上式左侧至多 $C\rho$。取 $\rho=e^{-b'\ell_i/(K'+11)}$，调整常数即得整个主胞的加权积分至多 $C(R/m)^\alpha$，某个 $\alpha>0$。

$Z_R$ 的细面系数 Fourier 变换模长至多 $C_{H,k} R^{3/2}(1+R|p|)^{-k}$，由逐轴离散分部求和。因而换成纯 Maxwell 投影的方差代价正是上述量级。纯投影与连续投影的误差为 $O_H(R^{-2})$。具体地，同时用面心和穿面的对偶边中点作 Fourier 相位，星号后格梯度符号为 $2i\sin(p_j/2)$，对应投影与连续投影之差为 $O(|p|^2)$。沿边平均另乘 $\operatorname{sinc}(p_j/2)=1+O(|p|^2)$，其它倒格像因 $\widehat H$ 快速衰减而给任意幂小误差。由此得 (1)。

**全部矩。** 对任一有限测试表 $f$ 的 $\mathfrak f$ 读数，按[原格商公式 (4)](maxwell.md#定理二分出-coulomb-自能)，其特征函数可写成
$$
           e^{-(f,P_{\rm f} f)/2}\ E e^{T_f},
    \qquad ET_f=0,\qquad E T_f^2=(f,D_N f),\qquad
         E e^{u T_f}\le e^{u^2\|f\|^2/2}.
$$
这里先在有限环面用包含调和部分的投影及相应协方差差，$T_f$ 是整数梯度商上的实线性读数。再送热力学极限，投影的有限测试值按 Fourier 和收敛，条件变量可按有限维矩抽取。此表示也见[正概率互补式](../diagonal/matter.md#横向场)。对 $Z_R$ 的各槽，$(f,D_N f)\le C(R/m)^\alpha$。在有限组线性组合上，指数差的期望由 Cauchy–Schwarz 及一致指数矩控制。对各阶矩按原点展开，每个含 $T_f$ 的项至少可抽出一个 $T_f$ 用二阶界，其余用高阶矩。因此得 (1) 后的联合结论。

## 长波的首项沿同一层列收敛

固定一个 GG 层律序列，它在原 GG 格距 $a_{\rm G}$ 下有连续聚点 $J$，以下在给出此聚点的同一子列上。写 $\chi(J)$ 为其二阶横向系数，$a_4(J)$ 为单位磁通的四阶旋度系数。若 $L=dR/m\to\infty$，则
$$
 \boxed{\begin{aligned}
     L\operatorname{Var} G_R(H)&\longrightarrow
                              \chi(J)\int|\operatorname{curl}H|^2,\\
     L^5\kappa_4(G_R(H))&\longrightarrow
                              a_4(J)\int|\operatorname{curl}H|^4 .
 \end{aligned}}                                                      \tag{6}
$$
固定测试可任意极化。两式允许 $R$ 按任意速度增长，系数不要求与聚点无关。

**一致 Taylor 余项。** 对每个固定偶数 $k\ge2$，有依赖本层的实数 $b_{k,N}(H)$，在 $L\ge d$ 时
$$
        L^{2k-3}\kappa_k(G_R(H))=b_{k,N}(H)+O_H((m/R)^2).
                                                                    \tag{7}
$$
沿[每一层的分块证明](infrared.md#每一层-gg-的长波上界)，令 $\delta=m/R$。固定末槽分片，以 $z\in m\mathbb Z^3$ 为中心，按 $y=(x-z)/m$ 展开 $H(z/R+\delta y)$。前 $k-1$ 槽常数严格消去。总次数 $k-1$ 和 $k+1$ 都因关于 $z$ 的反演消失。保留总次数 $k$，余项界有额外的 $\delta^2$，分片求和乘多项式仍由[分块累积量界 (4)](infrared.md#每一层-gg-的长波上界)吸收。总次数 $k$ 的系数是有限项的和，每一项为
$$
         c_{\alpha,N}\,\delta^3\!
             \sum_{l\in\mathbb Z^3}\prod_{j=1}^k
                                 \partial^{\alpha_j}H_{i_j}(\delta l).
$$
$c_{\alpha,N}$ 由本层对 $y$ 的单项式窗口作分片配对得到，末槽带偶截断，平移不变性使其与 $l$ 无关。该式的尺度因子由
$$
     L^{2k-3} R^{-k} (E_0 m)^k \delta^k
                          =d^{2k-3} E_0^k \delta^3
$$
给出，故 $|c_{\alpha,N}|$ 一致有界。把 Riemann 和换成积分，误差为 $O_H(\delta^2)$。以这些积分乘相应系数之和作 $b_{k,N}$ 即得 (7)。

**识别。** 暂令 $R=m L_0/d$，固定 $L_0$ 足够大。测试为 GG 单位下的固定 $L_0^{-1}H(\cdot/L_0)$，沿给定层列有全部矩的极限。于是 $b_{k,N}$ 的每个聚值距
$$
       L_0^{2k-3}\kappa_k\big(J(L_0^{-1}H(\cdot/L_0))\big)
$$
至多 $C_H d^2/L_0^2$。送 $L_0\to\infty$，按[连续长波系数](../gauge/infrared.md#伸缩与二点定标)和[四阶首项](../gauge/quartic.md#总次数四时的局部形式)辨认 $k=2,4$ 的全部聚值。再将实际移动的 $R$ 代回 (7) 即得 (6)。这一步没有假定连续极限对移动测试有给定的收敛速率。

## 有限长度与两端的一致比较

令
$$
  \mathcal P_L(H)=\int \widehat H(p)^*
             \frac{|p|^2 I-pp^{\mathsf T}}{|p|^2+L^2}
             \widehat H(p)\,\frac{d^3p}{(2\pi)^3}.
$$
对任意非梯度 $H$，$\mathcal P_L(H)\asymp_H(1+L^2)^{-1}$。取[两个时间差的谱比较 (3)](../gauge/vector.md#命题)及[四阶展开](../gauge/coefficient.md#结论)的同一选数。任意层列，$R\to\infty$，则
$$
  \boxed{\quad
    \limsup_{N\to\infty}
    \left|\frac{\operatorname{Var}G_R(H)}
                   {c_e^2 L\mathcal P_L(H)}-1\right|\le C e^2 .
  \quad}                                                           \tag{8}
$$
常数对固定 $\kappa,d$ 及所有充分大 $\ell$ 一致，但极限先固定 $\ell$。事实上任一子列可再取使 $L$ 趋于零、有限正数或无穷大。第一种由 (1)，比值趋一。第二种由固定 GG 长度下的连续收敛和谱比较，其中 $L$ 的微小改变用高斯 $L^2$ 界。第三种用 (6) 和 $|\chi/c_e^2-1|\le C e^2$。在第三种情形，对每个出现的聚点还有
$$
     a_4(J)=c_e^4\Big(\frac{3e^2}{2\kappa}+O(e^3(1+\ell)^K)\Big)>0.
                                                                    \tag{9}
$$

对[两种卷积列](infrared.md#两个长度的选择)，加上 $\log(2+R)=o(m)$，沿温度范围内任意 XY 列，(8) 中的方差可替换为
$$
                    \operatorname{Var}_W X_R(H)-
                                    \operatorname{Var}_{\rm XY} n_R(H).
$$
(6) 中第四阶也可替换为卷积裸磁通与整数流的四阶累积量之差。由[有限格距的矩分解 (2)](infrared.md#两个长度的选择)，在真空取矩再取分拆，差与对应的原 GG 量之间只有 $O(e^{-b m})$。各格点求和及低阶矩的粗界均只付 $R,m$ 的固定幂，(1) 的两端及 (6) 的归一化也只需这样的幂。因此 (8) 给出了实际裸磁通**相对 XY 多出的方差**在从短距到长波的定量界。对 $L$ 趋于正数的区间，方差可检出原 GG 真空，不应一概删去。

当 $L\to L_*\in(0,\infty)$ 且 $\beta<\beta_\chi$ 固定，[无序侧的长波消失](infrared.md#固定原-gg-物理尺度时升温)使裸磁通反射空间就是在 $L_*$ 长度单位读取的 GG 曲率空间。具体地，时间和空间平移参数都乘 $L_*$，故哈密顿量和空间动量都乘 $L_*$。若 $d$ 还满足[二流态构造](../gauge/radial.md#结论)的范围，在该空间于是有中心化二流态 $\xi_\ell$，
$$
      \|(H_{\rm time}-L_*\sqrt{8\kappa})\xi_\ell\|
              \le C L_* (\log\ell)/\ell,\qquad
      \|\mathbf P\xi_\ell\|^2\le C L_*^2 (\log\ell)/\ell .
$$
其中 $\ell\to\infty$ 是连续聚点选定后的另一重极限。此处没有认定孤立质量原子。若临界 XY 因子仍存在，类似的态直接属于残余磁通生成的因子，不能据此断定它在只读裸总磁通的子空间内。

## 跨尺度的联合涨落

仍在 (6) 的聚点子列上，三类窗口可以一起读取。

* $1\ll R\ll m$ 读取 $Z_R(H)$。
* $L\to L_*\in(0,\infty)$ 读取 $G_R(H)$。
* $R/m\to\infty$ 读取 $\sqrt{L/\chi(J)}\,G_R(H)$。

第一类给 $W(P_T H)$，第二类给 $J(L_*^{-1}H(\cdot/L_*))$，第三类给 $W'(\operatorname{curl}H)$，三类互相独立，联合律及各阶矩收敛。每类可放任意固定数目测试。第一类或第三类内部若有多组尺度，两两比值趋于零或无穷大的各组给独立白噪声；同阶且比值趋于有限正数的测试用该比例换算到同一个尺度。

第一类的证明用 (1) 之后的正概率互补式。乘上任何固定数目的第二类特征函数时，第二类的测试表 $\ell^2$ 范数有界，指数矩仍足以舍去第一类的 $T_f$。纯高斯指数中的交叉内积按比例趋零。为见后一点，以细格 Fourier 变量 $k$ 计，归一化的两表分别有 $O(R_j^{3/2}(1+R_j|k|)^{-5})$ 的逐点界，投影范数至多一，故积分至多 $C(\min R_j/\max R_j)^{3/2}$。同一论证处理第一类内部的不同尺度。

第三类的任意混合累积量，若还有一枚第一或第二类槽，固定这枚的支撑，其余按尺度 $m$ 分片。前两类窗口均可用固定数量的 $m$ 块且各阶矩有界。第三类每个 $m$ 块的矩范数至多 $C\sqrt{m/R}$，由高斯支配即得。沿[层分块 (4)](infrared.md#每一层-gg-的长波上界) 的直径衰减证明直接用这些矩范数，锚定后对所有其它中心求和，故混合累积量趋零。

只含第三类槽时，令 $\delta_j=m/R_j$，$\delta_1=\max_j\delta_j$。锚定第一槽并将其它槽的常数项消去。对偶数 $k\ge2$，若其它各槽都取一次项而锚定槽取局部常数，仍由反演消失。故可再取一个 $\delta_1$ 的增益。与 (7) 相同的分块估计给
$$
   |\operatorname{cum}(\sqrt{L_j/\chi(J)}\,G_{R_j}(H_j):1\le j\le k)|
       \le C\delta_1^{-3}\Big(\prod_j\sqrt{\delta_j}\Big)
                                \Big(\prod_{j>1}\delta_j\Big)\delta_1 .
$$
$k=2$ 时至多 $C(\delta_2/\delta_1)^{3/2}$，$k\ge4$ 时至多 $C\delta_1^{3k/2-3}$。同尺度的二阶极限由 (6) 极化给出。比例趋于有限正数的第三类窗共用尺度时，改动后的测试在固定紧支光滑类中收敛，由 (3) 的[层上矩界](infrared.md#每一层-gg-的长波上界)即可传递。第一类用单位高斯界。奇阶由反号对称消失，按矩确定性得到联合律。

上述三类的共同结论在 $\log(2+\max R_j)=o(m)$ 时直接传给卷积中由实际磁通恢复的余项。若还读整数槽，按[联合局部律](joint.md#结论)或[改权盒](box.md#选择同一列)先把有限多个窗口与同列 XY 拆开。这里没有把原 GG 的扇区放进 XY 磁场本身。
