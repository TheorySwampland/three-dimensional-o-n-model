# 条件 Ising 二点的可逆链与沿路的导数读数

**研究推导，待复核。** [符号翻转](glauber.md)用到的单点梯度，可以把 Ising 二点核严格表示为一条可逆链在指数时间的两端位置联合测度。链的状态还包含符号环境。W 要求这条链在任意有界时间内，见到的[光滑乘法导数](../plateau/derivative.md)都按时间原函数一致收敛。这里没有证明与之矛盾的空间正则性。

## 离散梯度的算子

使用[有限图](glauber.md#一张有限-ising-图)的记号。对状态 $z=(i,\sigma_{-i})$ 在第 $i$ 份空间上用去掉 $i$ 的权 $\mu_{-i}$，仍用原配分作分母。记所有份的直和权为 $\mu^\circ$。向量场 $B=(B_i)$ 的分量不含本点符号，定义自伴算子 $\mathcal H$ 的二次型
$$
 \langle B,\mathcal H B\rangle_{\mu^\circ}
       =\Big\|\sum_i\nabla_i^* B_i\Big\|^2
             +\sum_{i<j}\cosh J_{ij}
                   \langle(\nabla_i B_j-\nabla_j B_i)^2\rangle_{-ij}.
                                                                    \tag{1}
$$
这是正定的。确实零能量时各交叉差相等。在符号的单项式展开中，把 $B_i$ 的 $\sigma_{A\setminus\{i\}}$ 项系数作为 $U$ 的 $\sigma_A$ 项系数，$i\in A$。交叉差相等保证这个定义无关 $i$，于是 $B=\nabla U$。再由第一项得 $\mathcal L U=0$，故 $B=0$。

在点值基底上 $\mathcal H$ 的所有非对角元非正。将 (1) 第一项的交叉项按[两点分部](glauber.md#一张有限-ising-图)展开，交叉格差正好消去，得到
$$
 \begin{aligned}
   \langle B,\mathcal H B\rangle_{\mu^\circ}
      &=\sum_i \langle\cosh(h_i) B_i^2\rangle_{-i}
           +\sum_{i\ne j}\cosh J_{ij}
                        \langle (\nabla_j B_i)^2\rangle_{-ij}\\
      &\quad-2\sum_{i<j}\sinh J_{ij}
                        \langle\bar B_i^{(j)}\bar B_j^{(i)}\rangle_{-ij}.
 \end{aligned}                                                       \tag{2}
$$
第二项只在固定 $i$ 下翻转单个其它符号，第三项只在相邻两点间传递。由非对角元符号，$e^{-t\mathcal H}$ 逐项非负，例如减去充分大的单位阵倍数后用指数级数。因此 $\mathcal H^{-1}$ 逐项非负。

对实表 $f$，仍用 $f$ 表示在每一份空间上恒等于 $f_i$ 的函数。由 (1) 中梯度的交叉差消失，
$$
        F^f:=\mathcal H^{-1}f=\nabla\mathcal L^{-1}\sigma(f),
     \qquad
        \langle g,F^f\rangle_{\mu^\circ}=g^{\mathsf T}Kf ,           \tag{3}
$$
其中 $K$ 是符号二点。第二式由 $\nabla\sigma(g)=g$ 分部即得。这样得到的是增大空间上的逆算子再压缩到位置测试，不能据此断定 $K^{-1}$ 的非对角元符号。

## 指数时刻与最大估计

取 $f\ge0$ 非零，只保留 $f_i>0$ 的状态，所得集合记为 $E$。将 $\mathcal H$ 对其余状态作 Schur 补得 $H$。它仍正定，非对角元仍非正，因被消去的主块之逆非负。令 $F=H^{-1}f$，各点严格正，且是 $F^f$ 在 $E$ 上的限制。作如下变换和测度
$$
          (I+A)u=\frac{H(Fu)}f,\qquad
                        d\rho=f F\,d\mu^\circ\big|_E .
$$
则 $A$ 在 $L^2(\rho)$ 自伴，非对角元非正且 $A1=0$。故 $-A$ 是一条有限状态可逆链 $Z_t$ 的生成元。用 $i_t$ 表位置，$\mathbb E_\rho$ 表初始用未归一 $\rho$ 积分。$\rho(E)=f^{\mathsf T}K f$。对任意位置函数 $a,b$ 和独立的均值一指数时间 $\tau$，
$$
           \mathbb E_\rho[a(i_0)b(i_\tau)]
                      =(fa)^{\mathsf T}K(fb).                       \tag{4}
$$
事实上 $(I+A)^{-1} b=F^{fb}/F$，由 (3) 即得。若不消去状态，链的位置只逐边变化。

写 $\pi(b)=(I+A)^{-1}b$。对任意固定有限 $T$，
$$
  \boxed{\quad
    \mathbb E_\rho\left[
        \sup_{0\le t\le T}|\pi(b)(Z_t)|^2+
        \sup_{0\le t\le T}\left|\int_0^t b(i_s)\,ds\right|^2
                       \right]\le C_T (fb)^{\mathsf T}K(fb) .
    \quad}                                                          \tag{5}
$$
无需对 $b$ 的逐点大小作图列上一致限制。令 $u=\pi(b)$，则
$\|u\|_\rho^2+\langle u,A u\rangle_\rho=(fb)^{\mathsf T}K(fb)$。从 $0$ 起的正向鞅
$$
            N_t=u(Z_t)-u(Z_0)+\int_0^t Au(Z_s)\,ds
$$
在 $T$ 的二阶矩是 $2T\langle u,A u\rangle_\rho$，由跳率平方差或平稳性得到。从 $T$ 倒读同样有鞅 $\widetilde N$。将 $N_t$ 与 $\widetilde N_T-\widetilde N_{T-t}$ 相减得 $2(u(Z_t)-u(Z_0))$，相加则得 $2\int_0^t Au(Z_s)\,ds$。可以只取所有有理时刻再用单侧极限，避免倒读时跳点取值不同。两向各用二阶最大不等式，最后写 $b=u+Au$ 并用 $\mathbb E_\rho\sup_{t\le T}|\int_0^t u(Z_s)\,ds|^2\le T^2\|u\|_\rho^2$，得到 (5)。

另有对静态预测的版本。给定有限个 $b_k$ 及 Lipschitz 函数 $\Phi:\mathbb R^m\to\mathbb R$，令 $P=\Phi(\pi(b_1),\ldots,\pi(b_m))$。则对任意位置函数 $c$，
$$
 \left|\int c(i)P\,d\rho\right|^2
   \le (fc)^{\mathsf T}K(fc)\left[
        2|\Phi(0)|^2 f^{\mathsf T}Kf+
        2\operatorname{Lip}(\Phi)^2\sum_k(fb_k)^{\mathsf T}K(fb_k)\right].
                                                                    \tag{6}
$$
这是对 $I+A$ 的二次型作 Cauchy。其 $A$ 部分为非负跳率的格差平方和，可逐边用 Lipschitz 界。

## 沿链所见的导数

取[符号冻结](glauber.md#三维磁窗)的三维最近邻球面、有限 $N\ge3$、周期磁化率端点 $\beta_*$、W 及可积牛顿纪录。给定各轴绝对值，在 $X$ 轴符号图上使用同一页的 $d_i$。取非负非零光滑紧支实窗 $p$ 和支撑在 $\{p>0\}$ 的光滑紧支实窗 $v$，置 $f_i=d_i p(i/R)$。按 (4) 构造条件链，再把 $\rho$ 连同路径对绝对值表平均，最后除去总质量。用 $\mathbb E_*$ 表这一概率，$x_t=i_t/R$。归一化分母 $\mathbb E f^{\mathsf T}K f\to G(p,p)>0$。特别对光滑空间测试，有
$$
                \mathbb E_* a(x_0)b(x_\tau)
                       \longrightarrow\frac{G(pa,pb)}{G(p,p)} .
$$

对每个正整数 $q$ 及坐标 $j$，取[光滑乘法公式 (1)](../plateau/derivative.md#条件核与系数)的 $w=T_{R,n_q}\cdots T_{R,n_1}v$。任意固定光滑 $a$ 和固定 $T<\infty$ 都有
$$
         \boxed{\qquad
        \mathbb E_*\sup_{0\le t\le T}
           \left|\int_0^t
                    \frac{a w-v\,\partial_j^q a}{p}(x_s)\,ds
           \right|^2\longrightarrow0 .
                   \qquad}                                         \tag{7}
$$
各极限按该页的次序，先取热力学上极限及格距上极限，再由 $n_q$ 到 $n_1$ 逐一取上极限。确实对 (5) 用位置测试 $b=(a w-v\,\partial_j^q a)/p$。它在给定绝对值表后是固定的，分子支撑限于 $v$ 的支撑，可在其余处取零。右侧平均后就是磁误差二阶矩乘固定常数。这还给出相同的预测最大值趋零。用 (6) 时可另乘任意固定有限族普通端窗预测的 Lipschitz 函数再作初始状态积分，误差在绝对值表的一次范数下趋零。

例如 $q=1,\ a(x)=x_j,\ v\ge0$ 非零。令 $B_t=\int_0^t(w/p)(x_s)\,ds$，按 (7) 的常数函数版本，$\sup_{t\le T}|B_t|$ 趋零。与此同时 $\int_0^T a(x_s)\,dB_s$ 和 $\int_0^T(v/p)(x_s)\,ds$ 的差均方趋零，后者非负、有界且均值趋向 $T G(p,v)/G(p,p)>0$。因而当 $T>0$ 时，$a(x_s)$ 在 $[0,T]$ 内的总变差不能是紧的，否则分部积分给出矛盾。这个例子本身不妨碍具有无穷变差的运动。
