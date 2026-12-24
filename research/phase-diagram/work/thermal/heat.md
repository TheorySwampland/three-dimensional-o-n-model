# 真实近邻能量的任意阶矩

三维最近邻单位球面，$2\le N<\infty$，$\beta$ 在有序集内任意紧区间。取[变向实场](tilt.md)中的周期图和实场，可特别取齐次场。对边表 $c_{ij}$，$|c_{ij}|\le1$，置
$$
                U=\sum_{i\sim j}c_{ij}\, s_i\cdot s_j
$$
每条无向边计一次。任意固定 $2\le p<\infty$ 时，
$$
           \boxed{\qquad\|U-\mu U\|_p\le C_p\sqrt V .\qquad}        \tag{1}
$$
这比[三阶相消](third.md)允许更高阶数，关键是隐去的单符号均值与一条近邻键之间的条件协方差保留了该均值作为因子。本页为研究推导，待复核。

## 近邻插入

沿用[两枚场腿与代表](tilt.md#两枚场腿与代表)，$T_i=r_i\sigma_i$，$m_i=\mu(T_i\mid z)$，$a_i=\operatorname{Cov}(U,T_i\mid z)$。在给定 $z$ 的铁磁符号律中，对任一近邻 $j,k$，
$$
     0\le\operatorname{Cov}(T_j T_k,T_i\mid z)
       \le r_i r_j r_k\mu(\sigma_i\sigma_j\sigma_k\mid z)
       \le C m_i .
$$
最后一步用带鬼点的 Griffiths 乘积界
$$
       \mu(\sigma_i\sigma_j\sigma_k\mid z)\mu(\sigma_j\sigma_k\mid z)
          \le\mu(\sigma_i\mid z),\qquad
       \mu(\sigma_j\sigma_k\mid z)\ge\tanh(\beta r_jr_k)\ge c r_jr_k .
$$
若对第一式左边除以 $\sqrt{m_i}$ 再平方，可由刚才的确定界控制一个因子；余下一个因子仍有[条件符号尾 (6)](tilt.md#两种指数界)，与 $j,k$ 到 $i$ 的距离有可和的衰减。这里用正关联将两符号的乘积与单符号之协方差按两个单符号协方差控制即可。对边求和得
$$
        \|a_i/\sqrt{m_i}\|_q+
        \|a_i/\sqrt{M_{i,p_i}}\|_q\le C_q
                                                        \qquad(q<\infty),\tag{2}
$$
其中 $p_i$ 是不读本点振幅的代表，第二项用 $m_i/M_{i,p_i}$ 的任意固定阶矩。注意这一步避免了对 $r_i^2/m_i$ 取大阶逆矩。

## 平方恒等式中的乘子

记 $F=\mu(U\mid z)$，则 $\|\partial_i F\|_q\le C_q$，见[逐点条件估计](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md#一隐去纵向符号后的源)。而 $\|U-F\|_q\le C_q\sqrt V$，由条件累积量分组即可。具体地每个局部读数减去给定 $z$ 的均值后，展开偶数次幂，给定 $z$ 展成联合累积量之积。单元素组为零，各组的累积量在固定阶范数中有支撑直径的拉伸指数衰减，由相隔两组的协方差控制和[条件符号尾](tilt.md#两种指数界)。每个组的绝对和因此至多为 $C_q V$，组数至多为次数的一半。

对光滑 $\varphi$，记 $F_0=F-\mu F$。先取 $p=2$ 及 $\varphi(t)=t$，由[变向场不变量方差](tilt.md#分部与应用)有 (1)。以下取 $p\ge4$。写 $A=\varphi'(F_0)$，使用[完整转动分部](third.md#先移到代表点再分部)，$w_i=\partial_i\psi$，$u_i=w_{p_i}$。在 $\mu[\varphi(F_0)\mathcal L\psi]$ 中，起点移动、完整旋转源、$a_i g_i(u)$ 的边差、散度和线性场项合计上界仍为
$$
                C_p\sqrt V\|A\|_{2p/(p-2)}\|\mathcal L\psi\|_2 .
$$
确实完整旋转源每条边两端相消，只需局部代表差，散度项使用 (2)，其余各项所需的局部矩和电阻矩均可取任意固定阶。只剩乘子自身的导数项
$$
          \mu\sum_i \varphi''(F_0) a_i u_i\cdot\partial_i F .
$$
用代表点后的[分散估计](third.md#先移到代表点再分部)，取指数参数 $p/2$，$Z_i=a_i\partial_i F$ 的任意固定阶范数有界，每级代价至多 $C_p l\sqrt V$，顶层由 $hV\ge L$ 得到 $C_p L\sqrt V$。因 $L\sqrt V\le V$，此项至多
$$
           C_p V\|\varphi''(F_0)\|_{2p/(p-4)}\|\mathcal L\psi\|_2 ,
$$
$p=4$ 时取无穷范数。

取 $\varphi(t)=|t|^{p/2}$，以光滑函数逼近，利用算子像的稠密性得
$$
   \|F_0\|_p^p\le \|F_0\|_{p/2}^p
          +C_p V\|F_0\|_p^{p-2}+C_p V^2\|F_0\|_p^{p-4}.
$$
从二阶按二次幂归纳再用 Hölder，得到全部固定阶数，补回条件中心化项即证 (1)。

## 变温差商

以 $U$ 为真实总能量，即各系数为一。若一个不显含 $\beta$ 的读数 $B$ 对周期图有
$$
                \|B-\mu B\|_2\le b\sqrt V ,
$$
则对固定 $k\ge1$ 有
$$
       |\partial_\beta^k(V^{-1}\mu B)|\le C_k b V^{(k-1)/2}.
                                                                  \tag{3}
$$
用 $B$ 和 $k$ 份 $U$ 的联合累积量，逐个因子中心化，对各项中 $B$ 用二阶、$U$ 用至多 $2k$ 阶即可。取 $V=L^3$、$L\asymp R^{1+\delta}$、$R=h^{-1/2}$，在齐次场下可按[加倍比较和差商](source.md#传到体极限)将固定窗每点平均或边长至多 $R$ 的块平方的 (3) 传到体量。$k$ 固定时可先将 $\delta$ 选得足够小，故幂次为 $R^{3(k-1)/2+\epsilon}$，其中 $\epsilon>0$ 任意。

这些常数依赖阶数。本页未断言能量有统一高斯指数矩，亦未据此作复温度解析延拓。
