# 真平移的三维路径平均压低局部形式的低带

**有限维推导及条件应用，待复核。** 在[后验邻域及槽的传播](radius.md#形式槽的传播)的完整表中，平移极点四形式。用三维格上从原点到远处的一份有限能量单位流，得到一枚范数不随远端距离增长的三形式。这样可在空间传播尚未到达远端的时间里，将起点四形式的热余项压低固定幂。这里的四形式坐标是数据方向，不是物理空间的四个相似变换参数。

## 只用正次数的连接项

用 $S_j,\Delta_j,t=T^{1/4}$ 表[热流估计 (5)](radius.md#形式槽的传播)中的对象。取 $m=\lceil 2T\rceil$，$z\in\mathbb N_0^3$，$|z|_1\le m$，$c(0)=0$，
$$
        c(z)=z |z|_1/|z|_\infty\qquad(z\ne0).
$$
该映射及逆 $x\mapsto x|x|_\infty/|x|_1$ 在正卦限有一致 Lipschitz 界，由齐次性及单位球面上的 Lipschitz 性即可。正坐标轴方向每步长度有界，终点距原点的最大范数为 $m$。

固定 $k\ge2$。在每处取一枚 $k$ 形式 $\alpha_z$，对每条正坐标有向边 $e=(z,z')$ 有
$$
                       \alpha_{z'}-\alpha_z=d\beta_e+\xi_e .        \tag{1}
$$
设 $\alpha_z,\beta_e,\xi_e$ 的槽均在距相应中心 $L_0$ 内，$1\le L_0<T/16$，边项用起点。设统一有
$$
           \|\alpha_z\|_4\le M,\qquad
                 \|\beta_e\|_2\le b,\qquad \|\xi_e\|_2\le a .
$$
则存在 $\gamma$ 使
$$
 \boxed{\begin{aligned}
    \|S_k(t)\alpha_0\|_2
           &\le C L_0^{3/2}(t^{-1/2} b+a)
                                      + C e^{-c T^{1/30}}M ,\\
    \|\alpha_0-d\gamma\|_2
           &\le \|S_k(t)\alpha_0\|_2+C\sqrt t\,\|d\alpha_0\|_2,
            \qquad \|\gamma\|_2\le C\sqrt t\,\|\alpha_0\|_2 .
 \end{aligned}}                                                     \tag{2}
$$

确实，在层 $l=|z|_1$ 由 $z$ 转到 $z+e_i$ 的概率取 $(z_i+1)/(l+3)$。从零开始每层均匀，由加总进入某点的概率直接验证。记各条边被用的概率为 $p_e$，则 $\sum p_e^2\le C\sum_{l\ge0}(1+l)^{-2}<\infty$。按终层均匀平均记 $\alpha_*$，以 $p_e$ 对 (1) 求和，得到
$$
           \alpha_*-\alpha_0=d\beta+\xi,\qquad
             \|\beta\|_2\le C L_0^{3/2} b,\quad
             \|\xi\|_2\le C L_0^{3/2} a .
$$
任一槽组至多遇到 $C L_0^3$ 枚边，用逐槽 Cauchy 即可。此处须 $k-1>0$，系数读数可以任意重叠。

对 $S_k(2t)\alpha_0$ 作内积。与 $\alpha_*$ 配对的项由[槽的传播 (5)](radius.md#形式槽的传播)至多为 $C e^{-c T^{1/30}}M^2$。其余两项用
$$
    \|\delta S_k(2t)\alpha_0\|_2
          \le \|\Delta_k^{1/2} S_k(t)\|\,\|S_k(t)\alpha_0\|_2
          \le C t^{-1/2}\|S_k(t)\alpha_0\|_2 .
$$
解二次不等式给第一行。第二行取 $\gamma=\int_0^t\delta S_k(s)\alpha_0\,ds$。由 $d^2=0$ 在像空间闭包及其正交补上分别用 $dd^*$、$d^*d$ 的谱定理，$dS_k(s)=S_{k+1}(s)d$。剩余项就是 $\int_0^t\delta S_{k+1}(s)d\alpha_0\,ds$，端点的 $s^{-1/2}$ 可积。第二行得证。

## 在原表中添加随机实窗

取一枚非高斯共形磁聚点，$1/2<\Delta<3/4$。在[通常宽一窗](../isolation/scatter.md#一次随机求积)上取 $H=C_* h+2$，$h$ 充分大。将前面的每胞边长在物理长度中取为 $g=h^{-32}$，取 $T=\lceil h^p\rceil$，$p>34$ 固定，可以很大。除[完整格架](radius.md#原格完整内区的报告邻域)的报告以外，在每胞加**两个实坐标**，用同一随机位置，分别读两种实色。置
$$
      \rho=h^{-40},\qquad a=h^{-2},\qquad
   U_i=a\,L(\rho^\Delta\Phi(\chi_{\rho,x_i})).
$$
这里两色逐个截断，$L$ 在 $[-\log h,\log h]$ 上为恒等、外面光滑截至 $2\log h$，$\chi_{\rho,x}$ 为[归一光滑窗](../isolation/scatter.md#固定设计)。$x_i$ 在第 $i$ 胞除去宽度 $2\rho$ 的边层后均匀，逐胞独立。额外报告仍加独立标准高斯。截断后信号有确定的 $O(h^{-2}\log h)$ 上界，所以在每个固定自由参考盒内，与原来的实验加两枚纯噪声的总变差为 $o(1)$，即使给定真场也成立。由[小的局部改动](../sampling/window.md#小的局部通道改动)，(3)–(5) 仍成立。原格实施先按固定 $h,T$ 送格距，额外窗都支在本胞。

只用额外坐标，平移参数 $s$ 在物理坐标半径 $2.2gT$ 内。原表取 $Y=U+Z$，外沿按 $P$ 放大后的表为 $P Y$。定义线性算子
$$
      (A_s y)(v)=\frac{g^3}{a\rho^\Delta}
           \sum_i y_i\psi(x_i-s-v),\qquad |v|\le H-2 .
$$
$A_s$ 只用 $P$ 为一的坐标。设 $X_s(v)=\Phi(\psi(\cdot-s-v))$。对任意单位方向的 $\partial_s$，
$$
  \begin{aligned}
    \|A_s\|_{\rm HS}+\|\partial_s A_s\|_{\rm HS}
       &\le C H^{3/2}g^{3/2}/(a\rho^\Delta)=O(h^{-14}),\\
    \left(E\|A_s U-X_s\|^q\right)^{1/q}
       &\le C_q H^{3/2}
          \left(g^{3/2}\rho^{-\Delta}\log h+\sqrt{\rho/g}+\rho\right)
             \le C_q h^{-2} \qquad(2\le q<\infty).
  \end{aligned}                                                      \tag{3}
$$
第一行按非零列数估计。第二行平均额外设计及真场。给定场，各胞独立且固定 $v$ 只用 $O(g^{-3})$ 枚位置。按有界独立和的矩估计，偏离设计均值的项给括号第一项。设计均值中去掉截断的代价比任意固定负幂小，由单点次高斯尾及 $\rho^{-\Delta}$ 只是固定幂。若按整胞均匀，所得均值为 $\Phi((\chi_{\rho,0}*\psi)(\cdot-s-v))$，误差为 $O_q(\rho)$。去掉边层后，位置密度误差在有关的固定球内模有常数上界，绝对积分至多 $C\rho/g$，乘 $\psi$ 再卷积不改这两项上盖。用同色 Wick，以绝对值窗求二点，近场核可积，故此项至多 $C_q\sqrt{\rho/g}$。最后用 Minkowski 积掉 $v$。$\partial_s$ 全用 $\psi$ 的导数，也有同一估计。

## 极点四形式

取[极点截断](five.md#一份五形式的改值)后的光滑有界柱四形式 $\alpha$。设 $\|\alpha\|_\infty\le M$，$M\ge1$，且 $b_0=\|\alpha\|_2$、$a_0=\|d\alpha\|_2$ 按 $X_0$ 加独立单位白噪声的律计算。取独立标准高斯 $W$，在柱投影内令
$$
       F_s(y)=A_s y+R_s W,\qquad R_s=(I-A_s A_s^*)^{1/2} .
$$
用柱坐标压缩后的 $A_s$。由 (3)，$\|R_s^{-1}\|\le2$，$\|\partial_s R_s\|_{\rm HS}\le C$，后者由微分 $R_s^2$ 后解 Sylvester 方程。令 $\alpha_z=E_W F_{g c(z)}^*\alpha$。沿边直线 $s(u)=g[(1-u)c(z)+u c(z')]$，$0\le u\le1$，作 Cartan 同伦，得到 (1)。$\beta_e$ 取 $F_s^*\alpha$ 在 $du$ 槽的系数沿 $u$ 积分并平均 $W$，$\xi_e$ 同样用 $F_s^* d\alpha$。所用槽半径 $L_0\le C H/g$。

对任意固定 $J$，可同时选择一份满足热流估计及下列上盖的设计，
$$
 \begin{aligned}
   \sup_z\|\alpha_z\|_4 &\le M,\\
   \sup_z\|\alpha_z\|_2+\sup_e\|\beta_e\|_2
               &\le h^C b_0+C_{J,p} h^{-J}M,\\
   \sup_z\|d\alpha_z\|_2+\sup_e\|\xi_e\|_2
               &\le h^C a_0+C_{J,p} h^{-J}M .
 \end{aligned}                                                      \tag{4}
$$
正幂 $C$ 不依赖 $J,p$ 或柱维数。事实上由 (3) 和高斯矩，除去任意指定负幂的概率，
$$
             \|A_s Y-X_s\|\le1,\qquad
                      \|(\partial_u A_s)Y\|\le h^C .
$$
可在边上按 $u$ 积分概率。此条件下，$F_s(Y)$ 在 $W$ 下的高斯律相对于 $X_s$ 加单位噪声的密度有一致二阶矩，由[小协方差的高斯换元](five.md#一份五形式的改值)。带速度的项也一样，只多付 $C h^C$，因为换元密度还有一致四阶矩，速度为已控制的确定量加 Hilbert–Schmidt 范数有界的高斯线性项。因此先作 $W$ 积分可逐点用 $\alpha,d\alpha$ 在 $X_s$ 加噪下的二阶范数，再对真场取二阶。$X_s$ 与 $X_0$ 同律。例外上对 $d\alpha$ 可把导数移给 $W$ 的高斯密度，得 $C(1+\|(\partial_u A_s)Y\|)M$ 的逐点界。具体地，无速度项用第一 Hermite 投影，带速度项中确定速度仍用第一 Hermite 投影，线性速度用至多二次的 Hermite 投影，收缩所需的 $\partial_u R_s$ 及所有 $A_s$ 的 Hilbert–Schmidt 范数均有界。对速度本身沿其方向积分分部时，所得为中心化二次型，亦只付 Hilbert–Schmidt 范数。故例外项用 (3) 任意高阶和 Cauchy 即可。所有边、端点总数至多 $C T^3$，对设计用并界即得 (4)。

由 (2) 有
$$
   \boxed{\quad
      \|\alpha_0-d\gamma\|_2
           \le h^C \left(T^{-1/8}b_0+T^{1/8}a_0\right)
                                      + C_{J,p}h^{-J} M .
       \quad}                                                       \tag{5}
$$
式中 $\alpha_0$ 是平移格原点上、已经转到大表的形式。$\gamma$ 可按图范数用紧支光滑三形式逼近。对平移到一处终点的单一路径，$b$ 通常要付 $\sqrt T$，(5) 用了三维路径平均才有下降。

(5) 是**在放大后的整表**上的商距离。用[全尺度积分的二阶上界](../isolation/enlarge.md#任意局部信号的积分)直接支付残差时，闭流范数还要乘 $T$ 的固定大幂，会损失第一项的 $T^{-1/8}$。尚未由此完成极点评估。

## 整表商距离的直接上界

如果不限原函数的构造方式，允许余项分散到整个大表，(5) 还有更强的版本，
$$
 \boxed{\quad
    \|\alpha_0-d\gamma'\|_2
                \le h^C(T^{-3/2} b_0+a_0)+C_{J,p} h^{-J}M ,
       \qquad \|\gamma'\|_2\le h^C b_0+C_{J,p} h^{-J}M .
 \quad}                                                             \tag{6}
$$
确实把终止层在 $m/2$ 到 $m$ 间均匀抽取。每条边的新访问概率只减小；各终点的概率上界为 $C/T^3$。因此 (1) 的路径求和给出
$$
    \alpha_0+d\beta = \alpha_*-\xi,\qquad
       \|\alpha_*\|_2\le C(L_0/T)^{3/2}\sup_z\|\alpha_z\|_2 .
$$
用 (4)，取 $\gamma'=-\beta$。这里不需要热流或额外的完整格架，仅保留随机实窗即可。即使在 (6) 中也还需控制对分散的终端形式的闭流作用。由平移不变性，每个终端的积分可与起点一样大，所以不能因为终端平均在整表二阶小就把该项删去。(2) 的意义是得到特定热余项及其所在的能量范围，可以与空间传播上界合用。
