# 梯度噪声选取磁化轴的有限体积窗口

固定三维最近邻铁磁单位球面模型，$2\le N<\infty$ 为整数，偶周期立方格边长 $L$，$V=L^3$。每条边只取正格轴方向，写 $G_{x,a}=s_{x+e_a}-s_x$。给每条边取独立标准 $N$ 维高斯向量 $\eta_{x,a}$，环境律为 $\gamma_L$。给定环境时令 $\nu_{L,\eta}$ 为指数
$$
      \beta_L\sum_{x,a}s_x\cdot s_{x+e_a}
       +\sigma_L\sum_{x,a}\eta_{x,a}\cdot G_{x,a}
       + h_L\cdot\sum_x s_x
$$
下的 Gibbs 概率，单点先验为球面均匀概率。取
$$
 L\to\infty,\qquad \beta_L\to\beta>0,\qquad
 \sigma_L\ge0,\qquad
 \sigma_L^2\sqrt V\longrightarrow t\in[0,\infty),\qquad
 Vh_L\longrightarrow H\in\mathbb R^N .                              \tag{1}
$$
本页证明这个窗口的**完整随机局部极限**。另见[更强噪声下的纯态选择](../periodic-threshold/selection.md)，该文假设 $L\sigma_L^2\to\infty$。这里的两种尺度不同。以下为研究推导，尚待复核。

## 随机取向

记 $m=m_*(\beta)$，$\pi_e$ 为磁化 $m e$ 的平移遍历 Gibbs 态，$|e|=1$。当 $m=0$ 时所有 $\pi_e$ 相同，见[磁化长度定理](sphere.md)。以 $d\omega(e)$ 表示球面均匀概率。令 $W$ 为实对称高斯矩阵，上三角各项独立中心化，对角方差二，非对角方差一。

**定理。** 存在只依赖 $N,\beta$ 的 $d_\beta\ge0$，$m>0$ 时严格为正，使随机概率 $\nu_{L,\eta}$ 在局部弱拓扑下依分布收敛至
$$
 \boxed{\qquad
 \frac{\displaystyle\int \pi_e
             \exp\{m H\cdot e+(t\sqrt{d_\beta}/2)e^{\mathsf T}W e\}\,d\omega(e)}
      {\displaystyle\int
             \exp\{m H\cdot e+(t\sqrt{d_\beta}/2)e^{\mathsf T}W e\}\,d\omega(e)} .
 \qquad}                                                             \tag{2}
$$
当 $m>0,\ H=0,\ t>0$ 时，混合权在 $e,-e$ 上完全相同，磁化向量几乎必为零，但轴的分布随环境随机变化。特别地
$\mathbb E_{\gamma_L}|\nu_{L,\eta}(s_0)|^2\to0$。这时取向律相对于均匀测度有严格正的连续密度，尚未选定单根轴。先作 (1) 再在 (2) 中送 $t\to\infty$，得到最大特征值所对的一对反向纯态的等权混合。最后一步只用高斯矩阵的最大特征值几乎必为单根以及紧球面上的集中，未在此断言任意对角列也有该结论。

## 零噪声的输入

令 $r=\sigma_L^2$，$\alpha_L=\beta_L-r$，$P_L$ 为逆温度 $\alpha_L$ 的零场、零噪声周期律。以下只取 $\alpha_L\ge\beta/2$ 的充分大 $L$。全体实边坐标用 $i,j$ 编号，含自旋坐标。把 $G$ 看成实列向量。由[周期梯度的高斯支配](../periodic-threshold/weak.md#二含均匀场的周期高斯支配)及[平移不变态的高斯支配](ergodic.md#一任何平移不变态的高斯支配)，
$$
       P_L e^{b\cdot G}\le e^{|b|^2/(2\alpha_L)},\qquad
       0\preceq K_e=(\pi_e(G_iG_j))_{ij}\preceq\beta^{-1} I .
                                                                    \tag{3}
$$
$K_e$ 作用在全格实边的计数二范数空间上。所有梯度均值为零。定义
$$
        a(e,f)=\sum_{i:\ {\rm 起点}=0}\sum_j K_e(i,j)K_f(i,j),
             \qquad a_\beta=a(e,e).
$$
级数绝对收敛。按保持 $e$ 的内部正交对称，保留格边指标而让自旋指标成块，有
$$
 K_e=B\otimes I_N+D\otimes ee^{\mathsf T},\qquad
 a(e,f)=a_0+d_\beta(e\cdot f)^2,\qquad
 d_\beta=\sum_{\ell:\ {\rm 起点}=0}\sum_k D(\ell,k)^2 .              \tag{4}
$$
这里 $\ell,k$ 是格边，$B$ 为横向梯度协方差，$D$ 为纵向减横向。二者不随 $e$ 改变。$m=0$ 时取 $D=0$。若 $m>0$ 而 $D=0$，纵向与单个横向的自旋截断二点之差沿任一格轴的二阶差分恒零，故由有界性沿每条直线恒定，于是是常数。由纯态混合该常数为零，与[恰有横向模式](transverse.md)矛盾。这就给出严格性。

记 $M_L=V^{-1}\sum s_x$。在 $m>0$ 时置 $E_L=M_L/|M_L|$，零分母任取，$m=0$ 时可改用独立均匀方向。则在 $P_L$ 下，方向和自旋的局部联合极限是
$$
                   d\omega(e)\,\pi_e(ds),\qquad M_L-mE_L\to0
                          \quad\text{在二阶均值下}.                  \tag{5}
$$
事实上 $P_L$ 的局部极限由平移及内部对称和分类唯一确定。在此极限中，增大的局部盒平均趋于所在纯分量的磁化向量。[周期红外界 (3)](periodic.md#从等长到连续)使边长 $2l+1$ 的局部平均与 $M_L$ 的均方差至多为 $C/l$。先固定 $l$ 送 $L\to\infty$ 再送 $l\to\infty$ 即得 (5)。有界连续局部测试即可表述 (5)。

在两份独立的 $P_L$ 样本上，记方向为 $E_L,E'_L$。给任意固定正整数 $q$，取步长 $q$ 的子格，在周期格的代表立方体内对一个固定连续局部读数 $F(s,s')$ 作平移平均。此平均与
$(\pi_{E_L}\otimes\pi_{E'_L})(F)$ 的均方差趋零。先把被平均的读数换为同一步长、固定大半径的局部平均，总代价由边界比例控制。再用 Jensen、平移不变性和 (5)，归约到两个纯分量的乘积律上的均方收敛。由[纯态混合](ergodic.md#二反射与混合)，乘积在该子格上仍遍历。这个论证也适用于单份样本。

## 两份独立样本的梯度内积

设 $s,s'$ 独立服从 $P_L$，$G'=G(s')$。在 (5) 的联合极限下，有
$$
     \boxed{\qquad
       V^{-1/2}G^{\mathsf T}G'
         \ \Longrightarrow\ \sqrt{a(e,f)}\,Z ,
        \qquad Z\sim\mathcal N(0,1).
       \qquad}                                                       \tag{6}
$$
$Z$ 与两方向和两份局部构形独立。联合收敛也允许对左侧取任意固定实指数矩。事实上由 (3) 先条件于 $G$，再用 $|G|^2\le12V$，指数矩在每个紧参数集上一致有界。

**分块。** 固定正整数 $n$。在周期格内排入步长 $q=n+1$、边长 $n$ 的不交小立方体 $B$，相邻块间留一层，排不下的余条也留在块外。记全部块外点为 $S$，$I_B$ 为接触 $B$ 的边坐标，含穿出边。按[分块熵估计](../periodic-threshold/channel.md#二先扣除有限块的条件熵)中的同一分解置
$$
     G^0=G-P_L(G\mid s_S),\qquad
     C_B(s_S)=\operatorname{Cov}_{P_L}(G_{I_B}\mid s_S).
$$
给定 $s_S$，这些块互相独立，$G^0$ 在不接触任一块的边上为零。由纯性，
$$
               \lim_{n\to\infty}\limsup_{L\to\infty}
               V^{-1}P_L|G-G^0|^2=0 .                               \tag{7}
$$
直接证明时，固定 $n$，先用局部收敛把块外条件均值的平方换到 $\pi_e$ 下。有限块更新的参数也连续趋于 $\beta$。距块边界至少 $l$ 的边，其条件均值二阶范数至多为只给定该边周围半径 $l-1$ 以外数据时的二阶范数。这是条件投影单调性，右端由逆鞅和尾平凡趋零。其余边只占 $O(l/n)$。由 (3)，$G,G^0$ 的协方差算子范数均一致有界。两份独立，所以在 (6) 中把 $G,G'$ 都换为 $G^0,G'^0$，均方误差至多为 (7) 被取极限的量乘固定常数。

**条件特征函数。** 给定两份 $S$ 上自旋后，$V^{-1/2}(G^0)^{\mathsf T}G'^0$ 是独立中心块读数之和。每项至多为 $C_n/\sqrt V$，条件方差之和为
$$
         A_{L,n}=V^{-1}\sum_B \operatorname{Tr}
                                     C_B(s_S) C_B(s'_S).
$$
对固定特征函数参数 $u$，Taylor 展开各块到二阶再相乘，误差 $O_{n,u}(V^{-1/2})$，主项为 $\exp(-u^2 A_{L,n}/2)$。若还要与一份固定窗测试联合，先从和中删去接触该窗的有限多个块，代价 $O_n(V^{-1/2})$，其余项在给定外层后与测试独立。这也适用于任意两个固定窗测试的乘积。方向可先用 (5) 中的固定局部平均代替，随后才增大窗口。

以 $C_B^\beta$ 表示在 $\beta$ 的同一有限块条件协方差。固定 $n$，取一块作为代表，记
$$
        D_{n,e}=\pi_e(C_B^\beta),\qquad
        a_n(e,f)=q^{-3}\operatorname{Tr}D_{n,e}D_{n,f}.
$$
用 (5) 后的子格平均，$A_{L,n}-a_n(E_L,E'_L)$ 在均方下趋零。这里是在两份独立样本上对**同一平移**求平均，故极限是两个条件协方差各自先取平均再相乘。

**送块长至无穷。** 写 $K_{B,e}$ 为 $K_e$ 限在 $I_B$ 的主子矩阵。全方差与 (7) 的证明给出
$$
 0\preceq D_{n,e}\preceq K_{B,e}\preceq\beta^{-1}I,\qquad
                  q^{-3}\operatorname{Tr}(K_{B,e}-D_{n,e})\to0 .
$$
所以 $a_n(e,f)$ 中两个矩阵换成 $K_{B,e},K_{B,f}$ 的误差趋零。后者的积迹除以 $q^3$ 趋于 $a(e,f)$，由每行平方可和及固定距离的边界比例趋零即得。由 (4) 与旋转，这些极限对方向一致。合并以上极限证明 (6)。

## 用高斯梯度替代真实梯度

在噪声空间上给定实有界连续局部读数 $F$，令
$$
  Z_L(F)=P_L\!\left[F\exp\left\{V h_L\cdot M_L+
                 \sqrt r\,\eta^{\mathsf T}G-r|G|^2/2\right\}\right].
$$
由于 $|G|^2/2=3V-\sum_{x,a} s_x\cdot s_{x+e_a}$，恰有
$\nu_{L,\eta}F=Z_L(F)/Z_L(1)$。以 $K_{L,e}$ 表示把无限格 $K_e$ 限在起点属于边长 $L$ 的代表立方体上的主子矩阵。它和周期边按**起点与方向**对应，毋须将核周期化。令
$$
 \begin{split}
       Y_{L,e}
        &=\det(I+rK_{L,e})^{-1/2}
           \exp\left\{\tfrac r2\eta^{\mathsf T}
                         K_{L,e}(I+rK_{L,e})^{-1}\eta\right\},\\
       w_F(e)&=e^{m H\cdot e}\pi_e F .
 \end{split}
$$
$Y_{L,e}$ 正是将 $\sqrt r\,G$ 换成独立于噪声、协方差为 $rK_{L,e}$ 的中心高斯后，其噪声记录相对于 $\gamma_L$ 的密度。下面证明
$$
       \boxed{\qquad
       \left\| Z_L(F)-\int w_F(e)Y_{L,e}\,d\omega(e)
                          \right\|_{L^2(\gamma_L)}\to0 .
       \qquad}                                                      \tag{8}
$$

第一项的平方积分在高斯积分后是两份独立周期样本的期望，其中噪声仅留下 $\exp(r G^{\mathsf T}G')$。由 (5)–(6)，其极限为
$$
              \iint w_F(e) w_F(f)
                   \exp\{t^2 a(e,f)/2\}\,d\omega(e)d\omega(f).       \tag{9}
$$
第二项平方时，混合矩为
$$
 \mathbb E_{\gamma_L}Y_{L,e}Y_{L,f}
                =\det(I-r^2 K_{L,e}K_{L,f})^{-1/2}.
$$
可先以两份独立中心高斯表示，再先后积分。$r$ 充分小时 (3) 保证可积。取对数，一阶项为 $r^2\operatorname{Tr}(K_{L,e}K_{L,f})/2$，余项为 $O(r^4V)$，故平方积分也趋于 (9)。

真实和高斯之间的交叉项只需算
$$
   \mathbb E_{\gamma_L} Z_L(F) Y_{L,f}
      =P_L\!\left[F e^{V h_L\cdot M_L}
                   \exp\{\tfrac{r^2}2 G^{\mathsf T}K_{L,f}G\}\right] .
$$
由 (3) 指数一致有界，且
$$
             V^{-1} G^{\mathsf T}K_{L,f}G-a(E_L,f)\ \longrightarrow0
                                      \quad\text{在一阶均值下}.
$$
确实，先只留 $K_{L,f}$ 中两起点距离至多 $l$ 的项，按 (5) 后的平均即得截断极限，过周期边界的误差为 $O_l(1/L)$。对删去的矩阵 $B$，有
$P_L |G^{\mathsf T}B G|\le \alpha_L^{-1}\operatorname{Tr}|B|\le C\sqrt V\,\|B\|_{\rm HS}$。除以 $V$ 后用 (4) 的各行平方尾。这说明交叉项乘 $w_F(f)$ 积分后仍趋于 (9)，从而得到 (8)。


## 环境中的二次型

取对数，在方向球上一致有
$$
 \log Y_{L,e}=
      \frac r2\left(\eta^{\mathsf T}K_{L,e}\eta-\operatorname{Tr}K_{L,e}\right)
         -\frac{r^2}4\operatorname{Tr}K_{L,e}^2+o_{\gamma_L}(1) .      \tag{10}
$$
三阶余项至多 $C r^3(V+|\eta|^2)$。二阶中还剩一个中心二次型，矩阵为 $-r^2 K_{L,e}^2/2$，方差 $O(r^4V)$。其方向变量是固定次数的多项式，所以取有限个能决定系数的方向即可保证一致依概率趋零。

将第一项的 $r$ 换成 $V^{-1/2}$，得到一族中心随机二次型 $Z_{L,e}$，在方向球的连续函数空间中依分布收敛到中心高斯过程 $Z_e$，协方差为 $a(e,f)/2$。事实上任一固定线性组合对应的矩阵在除以 $\sqrt V$ 前有界，积迹除以 $V$ 有上述极限。对角化以后独立标准高斯的中心平方和中最大权为 $O(V^{-1/2})$，展开特征函数即可。该族作为 $e$ 的函数处在固定有限维空间内，因此只需有限维分布。特别地，
$$
                \log Y_{L,e}\ \Longrightarrow\
                       tZ_e-t^2a_\beta/4 .
$$
由 (4)，$Z_e-Z_{e_0}$ 与
$\sqrt{d_\beta}(e^{\mathsf T}W e-e_0^{\mathsf T}W e_0)/2$
同分布，对任一固定单位 $e_0$ 都成立。这一步只需增量协方差，不要求 (4) 的 $a_0$ 非负。

对 (8) 同时取有限多个读数和常数一。极限中的分母几乎必严格为正，取比即可消掉与方向无关的项，得到 (2)。构形空间紧可度量，可数连续柱测试决定概率律，故这也给出随机概率本身的分布收敛。
