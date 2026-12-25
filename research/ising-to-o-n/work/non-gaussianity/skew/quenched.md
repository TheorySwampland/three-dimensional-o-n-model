# 固定同色振幅以后，细圈和任意有限处的符号都不承担磁响应

**研究推导，待复核。** 采用[短圈重抽](drift.md)的设置，三维最近邻零场球面、固定有限整数 $N\ge3$、偶周期磁化率端点、W 及纯牛顿的可积二荷纪录。这里先给出一根轴的逐点振幅，在该轴单独删圈，再只重抽同色符号。结论与在余下半径上重抽全部颜色的 [固定开区下界 (2)](drift.md#有界磁读数) 有所区别。

## 单轴计算

记 $a_i=(s_i^X)^2$，固定非负非零光滑紧支磁窗 $f$ 和占用窗 $v$。给定 $a$ 后，轴 $X$ 的符号 $\sigma_i$ 组成零场 Ising 图，边强 $J_{ij}\sqrt{a_i a_j}$。令
$$
       M(a,\sigma)=X_R(f)^{2k},\qquad
       K(a)=\mathbb E_a M,\qquad
       w_i=\frac{v(i/R)}{m_R},\qquad
       \ell=\sum_i w_i T_i ,
$$
其中 $k\ge1$ 固定，$X_R(f)$ 是 $\sqrt{2a_i}\sigma_i$ 的普通磁窗。$\mathbb E_a$ 只平均符号，$\mathbb E$ 还平均振幅。用 $\mu_{a}^X$ 表给定 $a$ 后该轴真空圈的强度，含零步圈。按照[分色](../cascade/spectrum.md#任一固定分色都恢复同一标量)，
$$
       \mu_{a}^X(dT)
          =\tfrac12\frac{B_{1/2}(a-T)}{B_{1/2}(a)}\,d\mathcal L(T),
               \qquad \mathbb E\mu_{a}^X=\mu_R/N .
$$
则
$$
 \boxed{\begin{aligned}
   \lim_R\mathbb E\int \ell\, [K(a)-K(a-T)]\,d\mu_a^X
       &=(2k-1)!!\, k\,G(f,f)^{k-1}\alpha\int v(Gf)^2,\\
   \lim_{\delta\downarrow0}\limsup_R
       \mathbb E\int_{\ell\le\delta}
                \ell\, |K(a)-K(a-T)|\,d\mu_a^X &=0 .
 \end{aligned}}                                                     \tag{1}
$$
这里只在 $a-T$ 上重新取 Ising 平衡律，$T$ 没有在第二次取样中强制保留边。两行均允许同一正窗 $f$ 改成 $2k$ 个不同非负光滑紧支窗的乘积，首行右侧作相应极化。特别，任意读 $a,T$ 的有界筛选都可放入第二行。

## 漂移和同色圈的相关

由 Ising Griffiths 及各磁腿显式因子，$K$ 在各坐标上不减。全积分由[时间衰减的生成元](../traceaxis/active.md#时间衰减)在一根实轴上使用，等于带 $k$ 条 $f,f$ 普通桥的总时间矩乘 $(2k-1)!!$。一根轴的生成元不需要 $N\ge2$，因为证明只交换一枚额外圈和一组给定配对桥，给定桥后同色逐点总时间为 $a_i$ 减去全部这些桥的 $T_i$。随后对 $a$ 积分，按[分块卷积](../traceaxis/color.md#一份公共的底层测度)把 $k$ 条桥合到原球面图。故同[全轴的计算 (3)](drift.md#有界磁读数)，该积分恰是
$$
      \langle M D_{XY,R}(v)\rangle,\qquad
      D_{XY,R}(v)=\sum_i w_i[(s_i^X)^2-(s_i^Y)^2].
$$
取极限得到首行。

取
$$
       H_{X,\delta}=\sum_{\gamma\ X\text{ 色}}
              \ell_\gamma\mathbf1_{\{\ell_\gamma>\delta\}}
$$
及另一轴的 $H_{Y,\delta}$。给定全部振幅以后，两轴的真空圈独立，各自只用本轴真实平方。把符号按各自的条件 Ising 律另外独立抽取。格点逐点有全部 $X$ 圈时间等于 $a_i$。所以
$$
  \lim_{\delta\downarrow0}\limsup_R
      \|H_{X,\delta}-H_{Y,\delta}-D_{XY,R}(v)\|_2=0.                  \tag{2}
$$
事实上给定无色表后各圈独立着色，平方误差就是
$\frac2N\int_{\ell\le\delta}\ell^2d\mu_R$，由[两访谱](../cascade/spectrum.md#参考谱与单圈量)即得。

固定 $\delta>0$，按给定 $Y$ 圈再删除，$X$ 轴绝对值与符号可以原样保留，故
$$
 \begin{aligned}
     \mathbb E[K(a)H_{Y,\delta}]
       &=\mathbb E\int_{\ell>\delta}
                            \ell\,K(a-T)\,d\mu_a^X\\
       &=\frac1N\int_{\ell>\delta}
                        \ell\,\langle X_R(f)^{2k}\rangle_{\mathbf1-T}
                                                              \,d\mu_R .
 \end{aligned}                                                      \tag{3}
$$
第一行的右边改用删除 $X$ 圈，随后在剩余 $X$ 平方份额上重抽符号。这两个删除实验在未归一的圈和剩余球面图上的律严格相同，给第二行。因而 (1) 首行限制到 $\ell>\delta$ 后正是
$\mathbb E[K(a)(H_{X,\delta}-H_{Y,\delta})]$。用 (2)、$K(a)$ 的二阶矩界，及 $D_{XY,R}$ 给定全部振幅后已知，得 (1) 次行。实际上有限图上就有
$$
      0\le\mathbb E\int_{\ell\le\delta}
             \ell\,[K(a)-K(a-T)]\,d\mu_a^X
            \le \|M\|_2
                   \left(\tfrac2N\int_{\ell\le\delta}\ell^2d\mu_R\right)^{1/2}.
                                                                    \tag{4}
$$
也可直接把 (3) 在 $\ell\le\delta$ 上使用。这部分不需要指定圈与末图磁场的独立性。将 $\ell\mathbf1_{\{\ell\le\delta\}}$ 换为任意非负单圈读数 $h(T)$，同样有 (4)，右边平方积分相应换成 $\int h(T)^2d\mu_R$。对所有有界非负磁腿系数成立，混合乘积用每个磁腿各自的非负性即可。

特别只把差对给定圈的条件均值放在平方内，有
$$
      \boxed{\qquad
                \int\left|
             \mathbb E[K(a)-K(a-T)\mid T]\right|^2d\mu_R
                          \le 2N\,\operatorname{Var}(K(a)).
             \qquad}                                                \tag{5}
$$
这里条件平均按联合强度 $\mathbb P(da)\mu_a^X(dT)$，边缘为 $\mu_R/N$。这只是上式用有号 $h$ 时的对偶形式，先作有限强度截断即可。不能把条件平均从平方内部移出。

## 有限能量给出的局部符号上界

令 $D$ 是任意固定有限连通格点集，$D_i=i+D$。在振幅表中只把 $D_i$ 各点改成常数 $t$ 得到 $a^{i,t}$。有定量式
$$
 \boxed{\quad
       \sum_i w_i\,\mathbb E[K(a^{i,1})-K(a^{i,0})]
                       \le C_D\|M\|_2\|w\|_{\ell^2}.
        \quad}                                                      \tag{6}
$$
常数可依赖 $k,N,\beta_*$。对于 $D_i$ 内任意符号测试，允许依赖全部振幅，
$$
        \sum_i w_i\,
        \mathbb E\sup_{|H(\sigma_{D_i})|\le1}
                |\operatorname{Cov}_a(M,H)|
                       \le C_D'\|M\|_2\|w\|_{\ell^2}.               \tag{7}
$$
二式只要求有限图，应用到纪录时右侧为 $O_{D,f,v}(R^{3/2}/m_R)$。在取 $R^{3/2}/m_R\to0$ 的纪录上趋零。

先在 (4) 中取 $h(T)=u_j T_j$ 于点 $j$ 的零步圈上，$u_j\ge0$，其余为零。给定 $a$ 后零步圈强度在 $0<t<a_j$ 为
$$
       \frac{dt}{2t}\left(\frac{a_j}{a_j-t}\right)^{1/2}
                         \frac{Z(a-t e_j)}{Z(a)}
                    \ \ge\ c\,\frac{dt}{t}.
$$
$Z$ 是单轴符号配分，边强总和有界给出常数。且 $\int h^2d\mu_R\le\sum_j u_j^2$，因为各点所有圈总时间为一。因此只要证明
$$
     \mathbb E[K(a^{i,1})-K(a^{i,0})]
            \le C_D\sum_{j\in D_i}
                  \mathbb E\int_0^{a_j}[K(a)-K(a-te_j)]dt .          \tag{8}
$$
再用 $u_j=\sum_{i:j\in D_i}w_i$ 即得 (6)。

固定 $D_i$ 外的 $a$，记 $B=D_i$，$z=(a_j)_{j\in B}$，$U(z)=K(a)$，$L=U(\mathbf1)-U(\mathbf0)$。给定外面所有实际自旋，$B$ 内自旋律相对独立球面先验的密度在两个严格正的常数之间，因为涉及 $B$ 的边总强度有界。故只给出外面 $a$ 时，$z$ 条件律相对独立 $\operatorname{Beta}(1/2,(N-1)/2)$ 乘积也有相同的上、下界。

在 $B$ 外取自由符号图，$B$ 内另放独立公平号。将至少一端在 $B$ 的边集 $E$ 展开，每边约去双曲余弦后用
$$
     1+t_e\sigma_x\sigma_y,\qquad
            t_e=\tanh(J_{xy}\sqrt{a_x a_y}).
$$
分母在 $1$ 和 $2^{|E|}$ 之间。分子减去 $U(\mathbf0)$ 乘分母。若磁腿全在外图，余项由外图 Griffiths 给出非负协方差。若至少一根在 $B$，则只剩非负符号矩。每项还乘磁腿的显式振幅和选中边的 $t_e$，且至少有一个涉及 $B$ 的因子。因为 $t_e$ 一致可比于其自变量，故
$$
 \begin{aligned}
      U(z)-U(\mathbf0)&\ge c_D L
                      &&(z_j\ge1/2\ \text{对所有 }j),\\
      U(z)-U(\mathbf0)&\le C_D\sqrt\epsilon\,L
                      &&(z_j\le\epsilon\ \text{对所有 }j).
 \end{aligned}                                                      \tag{9}
$$
取 $\epsilon$ 充分小使两者有正差。对各坐标独立取低值均匀于 $[\epsilon/2,\epsilon]$、高值均匀于 $[1/2,3/4]$，从全高值逐坐标改成低值。每一步的期望差受 (8) 右边该坐标的条件平均乘常数控制，因当前 $z$ 律相对真实条件律有界，新低值的 Lebesgue 密度有界，未用的差非负。望远镜求和并用 (9) 即得 (8)。

对 (7)，记 $U_0=U(\mathbf0)$。固定 $z$ 后在上述展开中比较
$$
             \mathbb E_a[(M-U_0)\,\sigma_A],\qquad A\subset B.
$$
$|A|$ 奇数时为零，偶数时所保留的是 $B$ 中奇度集为 $A$ 的项，磁腿记入度数。仍有非负外图协方差或非负外图符号矩。由于 $B$ 连通，可取内部边集 $E_A$ 使其奇度集为 $A$。用所选边集与 $E_A$ 的对称差，将每项注入 $U(\mathbf1)-U_0$ 的分子。外图项相同。增添或拿去的边只有 $B$ 内最近邻边，在全一表上每条边的 $t_e=\tanh\beta_*>0$，所付成本至多为常数。于是上述矩至多 $C_D L$。再减 $[U(z)-U_0]\mathbb E_a\sigma_A$，并把有界 $H$ 在 $2^{|B|}$ 个符号单项式上展开。由 (6) 得 (7)。

## 与重抽全部颜色比较

写 $K_*(q)=\mathbb E_q K(a)$，这里在平方半径 $q$ 的球面模型重抽所有坐标。由 (5) 有
$$
   \int \left|\mathbb E_{\mathbf1-T}
                         [K(a+T)-K(a)]\right|^2d\mu_R(T)
                         \le 2N\,\operatorname{Var}(K(a)).
$$
事实上给定 $T$ 后，按 $X$ 色选定这枚圈再删去，它的剩余 $X$ 色平方表正是 $\mathbf1-T$ 图的 $a$。另一方面，
$$
    \lim_{\delta\downarrow0}\lim_R\int_{0<\ell\le\delta}
        \ell\, [K_*(\mathbf1)-K_*(\mathbf1-T)]\,d\mu_R
       =(2k-1)!!\,k\,G(f,f)^{k-1}\alpha\int v(Gf)^2>0 .             \tag{10}
$$
未限 $\ell$ 的有号积分等于 (1) 首行的左边，用同一个生成元即可。固定 $\ell>\delta$ 的部分趋零，由[指定圈和末图磁矩](../saturation/loop/palm.md#指定真空表)即得。

因此只要能对任意小的一列固定 $\delta$，在 (10) 左边所取的平均意义下证明
$$
        K_*(\mathbf1)-K_*(\mathbf1-T)
                   \le C\,\mathbb E_{\mathbf1-T}[K(a+T)-K(a)]       \tag{11}
$$
就排除 W。$C$ 只须在 $\delta\downarrow0$ 时为 $o(\delta^{-1/4})$，由两访谱和 (4) 即可。$C=1$ 对应把已扣量 $T$ 强制全补入 $X$ 再只重抽其符号后的读数至少为原图读数。此补入后的振幅表未证明与原图有随机序。特别在 $T_j=0$ 时它对 $a_j$ 的均值没有影响，但其它点的移动可改变多个这类点的相关。因此单用 $K$ 递增尚不能推出 (11)。
