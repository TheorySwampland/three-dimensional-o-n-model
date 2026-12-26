# 实特征函数到带噪得分的无维数估计

**研究推导，待复核。** 本页先处理一般的有限维实信号，维数任意。无需信号有任何指数矩。目标是在标准高斯噪声后对参数微分并控制 Fisher 信息。关键是把一写成一组**非负的指数和**，每一组只用足够大的衰减率，因而能在高斯正交多项式中使用实特征函数的一致上界。

## 一个固定衰减率

令 $Z\in\mathbb R^D$ 为信号，$\chi(u)=E e^{iu\cdot Z}$，$L:\mathbb R^D\to\mathbb R^d$ 是实矩阵。记 $\gamma_d$ 为标准高斯，以
$$
        \mathcal E(y,x)=\exp(y\cdot x-|x|^2/2)
$$
表示平移后的高斯密度比。对于 $a\ge a_0$，令
$$
           p_{a,L}(y)=E[e^{-a|Z|^2}\mathcal E(y,LZ)].
$$
设 $\|L\|\le L_0$。取 $a_0\ge1$ 充分大，只依赖 $L_0$。则存在有界线性映射
$$
 \boxed{\quad
     p_{a,L}=\mathcal R_{a,L}[\chi(\sqrt{2a}\,\cdot)],\qquad
     \|\mathcal R_{a,L}\|_{L^2(\gamma_D)\to L^4(\gamma_d)}\le C .
       \quad}                                                       \tag{1}
$$
而且 $\mathcal R_{a,L}$ 在复矩阵球内依赖 $L$ 全纯，不要求 $\chi$ 延到复源。

具体用标准多元 Hermite 张量 $H_k$，母函数为
$\mathcal E(u,z)=\sum_{k\ge0}H_k(u):z^{\otimes k}/k!$。若
$f=\sum_{k\ge0} H_k:T_k/k!$，$T_k$ 为对称张量，则 $\|f\|_2^2=\sum_{k\ge0}|T_k|^2/k!$，张量范数取欧氏平方和。正交性由两个母函数积分即得，完备性由对所有多项式正交推出与所有平面波正交。定义 $\mathcal R_{a,L}$ 将第 $k$ 阶张量换为
$$
                   (i\sqrt{2a})^{-k} L^{\otimes k}T_k .
$$
因 $E_{U\sim\gamma_D}[H_k(U)e^{i\sqrt{2a}U\cdot z}]
=(i\sqrt{2a})^k z^{\otimes k} e^{-a|z|^2}$，对固定 $z$ 即得 (1)，再取期望。此处实 $L$ 的积分可先用
$\|\mathcal E(\cdot,Lz)\|_4=e^{3|Lz|^2/2}$。

为证统一范数，只须
$$
             \|H_k:T\|_4\le C_0^k\sqrt{k!}\,|T| .
$$
把四个母函数同时积分，展开后只在不同张量间配边。每个配对的收缩绝对值至多四个张量二阶范数之积，可先把前两个张量之间的指标全部收缩，后两个也如此，再用 Cauchy。配对数至多 $(4k-1)!!\le C_0^{4k}(k!)^2$。故取 $C_0 L_0/\sqrt{2a_0}<1/2$，由 Cauchy 在阶数上求和即得 (1)，且级数在矩阵球上一致全纯。

## 以非负权把信号分层

置 $b_i=i^{-1/2}$。对每个固定 $x\ge0$，取独立二值变量 $\xi_i$，$\Pr(\xi_i=1)=e^{-b_i x}$。令
$$
          w_m(x)=\Pr\!\left(\sum_{i<m} b_i\xi_i<a_0
                                    \le\sum_{i\le m} b_i\xi_i\right).
$$
则
$$
 \begin{gathered}
    0\le w_m(x)\le\min(1,2^m e^{-a_0 x}),\qquad \sum_{m\ge1}w_m(x)=1,\\
    w_m(x)=\sum_\alpha c_{m,\alpha}e^{-a_{m,\alpha}x},\qquad
          a_{m,\alpha}\ge a_0,\qquad \sum_\alpha|c_{m,\alpha}|\le3^m .
                                                                    \tag{2}
 \end{gathered}
$$
第二行是有限和。逐条列出首次越过门槛的零一串，所有成功位置已给指数率至少 $a_0$，失败位置展开因子 $1-e^{-b_i x}$ 即得系数界。

若 $x\le c\sqrt m$ 且 $m$ 充分大，编号在 $[m/2,m)$ 的成功概率至少 $1/2$。此前未越过须该段成功次数小于 $a_0\sqrt m$，故 $w_m(x)\le C e^{-c' m}$，并且未越过的概率也满足此界，由二项式指数矩即可。这也证明了权和为一。因此对任何各固定阶矩一致有界的信号族，
$$
                     E w_m(|Z|^2)\le C_N m^{-N}
                                \qquad(N\ge1).                       \tag{3}
$$
这里不须 $|Z|$ 的亚高斯性。

还要用到一个导数界，
$$
           |\nabla_z w_m(|z|^2)|\le C m\sqrt{w_m(|z|^2)} .           \tag{4}
$$
对两种二值概率 $e^{-b_i|z|^2},1-e^{-b_i|z|^2}$，沿任意单位方向的一次、二次导数绝对值至多 $C$。对所有长度 $m$ 的串求概率乘积的二阶导数绝对值之和，未被微分的概率坐标可直接求和为一，故至多 $C m^2$。沿一条实直线用非负性及二阶 Taylor 即证 (4)。

## 两个实参数

考虑变化的 $Z_t,L_{t,z}$，实 $t,z$ 在零附近。信号 $Z_t$ 的所有固定阶矩一致有界。假设对每个实 $u$，特征函数 $\chi_t(u)$ 在 $t$ 的固定复盘内延拓，且模至多一，包括 $Z_t$ 不变的情形。$L_{t,z}$ 在固定复双盘内全纯且范数至多 $L_0$。写
$$
        p_m(t,z;y)=E[w_m(|Z_t|^2)\mathcal E(y,L_{t,z}Z_t)],
                 \qquad p(t,z;y)=\sum_m p_m(t,z;y).
$$
(1)、(2) 给每个 $p_m$ 到该双盘的 $L^4(\gamma_d)$ 全纯延拓，界 $C3^m$。在实参数上由 (3) 还有
$$
                  p_m\ge0,\qquad \|p_m\|_{1,\gamma_d}\le C_N m^{-N}.
$$
下面给出可在同一 $y$ 上使用的导数上盖。

取固定较小实方块 $|t|,|z|\le c$，对任意固定 $k\ge0$，有上盖 $M_{m,k}$ 满足
$$
 \begin{aligned}
 \sup_{\substack{|t|,|z|\le c\\ i+j\le k}}
              |\partial_t^i\partial_z^j p_m(t,z;y)|&\le M_{m,k}(y),\\
       \|M_{m,k}\|_{1+\delta_m,\gamma_d}&\le C_{k,N} m^{-N},
               &\delta_m&=1/(m+1),\\
       \|M_{m,k}\|_{4,\gamma_d}&\le C_k 3^m .
 \end{aligned}                                                       \tag{5}
$$
确实取 $t=2c\cos\theta,z=2c\cos\varphi$，在固定复条带内有上述 $L^4$ 界。相应 Fourier 系数 $A_{ij}$ 的四阶范数至多 $C 3^m e^{-\sigma(|i|+|j|)}$，一阶范数至多 $C_N m^{-N}$。可取 $M_{m,k}$ 为 $\sum_{i,j}C_k(1+|i|+|j|)^k |A_{ij}|$，因在较小实方块上两个余弦反函数的固定阶导数均有界。其一阶范数在 $|i|+|j|\le C' m$ 内用任意幂衰减，其外用指数界，$C'$ 足够大，得 $\|M_{m,k}\|_1\le C_{k,N}m^{-N}$。与四阶范数插值，$3^m$ 只付出统一常数，故有 (5)。级数本身确定一个在共同满测集上实参数光滑的版本，在可数稠密的实参数上与原密度相同，因此也保留实非负性。

于是 $p$ 及每个固定阶实参数导数都可按 $m$ 在一阶中求和，实方块上的上确界仍一致可积。这里一致可积指对任意 $\varepsilon>0$，可用同一个阈值使各维数及全部参数上超过阈值部分的一阶积分小于 $\varepsilon$。确实先按 (5) 舍去尾部，再用有限部分的四阶界即可。令
$$
               q(z;y)=\partial_t p(0,z;y).
$$
将 (5) 的 $k=2$ 上盖相加成 $M$，在实区间上用[非负曲线估计](fisher.md#逐样本取平方根)，得
$$
           p(0,z;y)\ge e^{-C},\qquad |q(z;y)|^2/p(0,z;y)\le C M(y).
                                                                    \tag{6}
$$
第一式要求信号均值为零，用 Jensen 和二阶矩界即可。第二式对一般信号同样成立，分母为零时约定商为零。因而 Fisher 信息在上述矩条件下已具备无维数的上界及一致可积性。对固定多个这样的变形，只要零点实验相同，导数可先相加再取平方，仍有 (6)。

## 不同变形共用信号本身的分层

把 $L Z_t$ 换成 $X+tV$ 的线性变化时，(5) 用固定 $Z=(X,V)$ 即可。但为了将不同变形的导数在**同一实特征函数**上相加，还要允许权改为 $w_m(|X+tV|^2)$。此时在 $t=0$ 的导数为
$$
 \begin{aligned}
     E\left[\mathcal E(y,X)\left(
         (\nabla_X w_m(|X|^2))\cdot V+
                w_m(|X|^2)(y-X)\cdot V\right)\right].
 \end{aligned}                                                       \tag{7}
$$
其一阶范数至多 $C_N m^{-N}$，由 (3)、(4)、Cauchy 及 $y-X$ 在真联合实验下为独立标准噪声即得。对实小 $t$ 有同一上界。在这种权下，(1) 及 (2) 仍给**逐项**的零点导数公式
$$
       \sum_\alpha c_{m,\alpha}\mathcal R_{a_{m,\alpha},I}
            \left[u\mapsto\left.\partial_t
                       E e^{i\sqrt{2a_{m,\alpha}}\,u\cdot (X+tV)}
                                                     \right|_{t=0}\right].
                                                                    \tag{8}
$$
因为特征函数微分在高斯输入下可在二阶求取，用 $V$ 的二阶矩及有限维高斯积分即可。对满足复参数假设的 $Z_t$，同样的公式由全纯性成立。因此只要一阶导数按有限种上述变形相加，就能把总密度导数按 $m$ 在一阶中逼近，由固定有界线性映射作用于**总的**实特征函数导数。
