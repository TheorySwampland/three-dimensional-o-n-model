# 恒磁源窗口与压强的任意幂精度

**研究定理，推导待复核。** 加强[不作反射平均的恒源窗口](descent.md)。原 GG 固定参数、物理质量增量 $t$ 与实恒磁源 $H$ 在给定紧集，保持全部整数周期。$N>h$，取每层充分大的共同容许环面，物理体积 $V$，按 $e^{V^{1/3}H\cdot K}$ 倾斜后的概率记作 $\mathbb P_H$。仍以 $a_j=d5^{-j}$ 为格距，$\ell_j=-\log(e\sqrt{a_j})$。

## 结论

给定任意 $M>0$。按 $M$ [重选锐窗](../gauge/window.md#标记盒的重新构造)后，对充分大的 $h$，有
$$
    \boxed{\quad
          \mathbb P_H(E_h^+)\ge\exp(-C_M V a_h^M) .
          \quad}                                                   \tag{1}
$$
$E_h^+$ 与[原窗口 (1)](descent.md#结论)相同，包括上面的活动窗口、主支、终点窗口和 $|Z_h|\le\ell_h^2,\ |X_h|\le C_*\ell_h^6$，只是使用新窗常数。允许充分大的体积门槛依赖 $N$。真实质量配平、增广核及恒源都未改动。

因此在[同一高度的正积分 (2)](constant.md#在共同高度上读取周期)中，误差可取 $C_M a_h^M$。还可对指定磁密度的**极限代价**得到同一精度的变分逼近，见末节。未要求对单个指定整数周期有 (1) 的概率下界。

## 一步的代价

在一次下降中固定 $h<m\le\min(2h,N)$，只把 $m$ 到 $h$ 的[理想标量](packing.md#预先限制所有理想标量)同时限制。记
$$
        \Omega_j=\mathcal K\cap E_j^+\cap\mathcal S_{h,j},\qquad
        \delta_j=-V^{-1}\log\mathbb P_H(\Omega_j),
                      \qquad h\le j\le m .
$$
$\mathcal K$ 是 $|K|\le B_* V^{2/3}$，$\mathcal S_{h,j}$ 限制所有 $h\le i\le j$ 的理想标量不超过 $\ell_i^2$。在 $j=N$ 约定 $E_N^+$ 是全集。另记
$$
     \Delta_j=-V^{-1}\log\mathbb P_H(\mathcal K\cap E_j^+),
                                   \qquad j<N .
$$
在每段的底端 $\delta_h=\Delta_h$，未给更粗标量另加限制。在段的顶端有
$$
      \delta_m\le
       \begin{cases}
          C e^{-c\ell_h^2}+\log(2)/V,&m=N,\\
          5^{C_0 h}(\Delta_m+e^{-c\ell_h^2}),&m<N .
       \end{cases}                                                 \tag{2}
$$
第一行由[初始限制 (3)](packing.md#预先限制所有理想标量)取 $\gamma=0$。指数取决于**本段底端** $h$，所以不能直接从任意高的 $N$ 一路乘到 $h$。第二行的 $C_0$ 可不依赖锐窗和精度，下面单独证明。以下只在已经有正概率的事件上取条件期望。

在 $\Omega_j$ 上作[一次真面修复](descent.md#修复的像与高斯核)，阈值仍在 $4\ell_j^5$ 与 $4\ell_j^6$ 之间。使用 $j$ 层空结构正积分及其以下理想标量核。关键是此时在更粗层**不预加任何面惩罚**。于是较粗面变化不产生代价，标量位移仍为零，高斯核变化仍由该页的 $C\ell_j^5 k$ 控制，$k$ 是改动的键、面数之和。修复后的 $j$ 层坐标仍在 $\mathcal W_j$，使本步通过，且新粗面满足加窄的 $C_*\ell_{j-1}^6$ 条件。原周期不变。

由[多阈值选择 (2)](surgery.md#在多个阈值中选一个)及[按记录换元](descent.md#面代价与编码)，某个 $\beta>0$ 给出
$$
  \mathbb E_H\left[\mathbf1_{\Omega_j}
          \exp(-C\ell_j^{-\beta} B_j(X_j))\right]
     \le \exp\{V(2\eta_j+C e^{-c\ell_j^2})\}
                        \mathbb P_H(\Omega_{j-1}).                 \tag{3}
$$
具体地，只需在旧表密度中加入左边的本层项，阈值估计已支付 $C_2 u^2 k-c_2\|Y-X\|_2^2$ 及整数编码。换元后在 $j$ 层的积分仍保留上方成功、终点 $\mathcal W_j$ 和较粗高斯核，再加从 $j$ 到 $j-1$ 成功及新终点限制。放松到 $\Omega_{j-1}$ 即给右端。旧、新密度在同一高度比较，各支付空结构密度误差 $\eta_j V$，$\eta_N=0$。并未假设修复在所有细层标签上逐点进行。

由[条件面惩罚 (1)](dyadic.md#结论)和 Jensen，(3) 依次保证下一事件正概率以及
$$
         \delta_{j-1}
          \le(1+C\ell_j^{-\beta})\delta_j
                      +C\eta_j+C e^{-c\ell_j^{5/4}} .             \tag{4}
$$

## 分段重启时的标量限制

取 $m<N$。在 $\mathcal K\cap E_m^+$ 中，$m$ 层理想标量即为真实标量，模长至多 $\ell_m^2$。这事件不读生成 $h\le i<m$ 各层理想标量的独立[圆高斯噪声](../diagonal/witness.md#正律上的径向读数)。再限制每个这样的噪声模长至多 $\ell_i^2$，交成事件 $D$。于是
$$
   -V^{-1}\log\mathbb P_H(D)
                     \le \Delta_m+C e^{-c\ell_h^4},\qquad
   \sup_{h\le i\le m}\|\widetilde Z_i\|_\infty\le 5^{C h}
                       \quad\text{在 }D\text{ 上}.
$$
第一式用每层 $V/a_i^3$ 个噪声。第二式用每步标量平均的绝对行和有统一上界，步数至多 $h$。

把环面分成边长 $d$ 的物理盒。对某盒，若在 $h\le i<m$ 有任何 $\widetilde Z_i(x)$ 越过 $\ell_i^2$，则记坏。以 $Y$ 表坏盒数。在完整 $\mathbb P_H$ 下，对任意给定的 $k$ 个充分分离盒，全部记坏的概率至多 $e^{-c k\ell_h^3}$。这是[任意实倾斜下的联合矩 (5)](../guard/charge.md#带振幅的角字符)对每盒指定点的结论，再逐盒对层和位置求并，$\sum_{i\ge h}C a_i^{-3}e^{-c\ell_i^3}\le C e^{-c'\ell_h^3}$。对物理盒作有限着色，同色盒充分分离。每色将坏指示的指数展开成乘积，再用 Hölder 合并，得
$$
   \log\mathbb E_H e^{c_1\ell_h^3Y}
                        \le CVe^{-c_2\ell_h^3},\qquad
   V^{-1}\mathbb E_H[Y\mid D]
                \le C\ell_h^{-3}(\Delta_m+e^{-c_2\ell_h^3}) .
$$
第二式由 Jensen。

在 $D$ 中仅对越界的粗标量作[整数平移](packing.md#预先限制所有理想标量)，送入单位方格，其它坐标包括 $m$ 层全部不动。因而像点在 $\Omega_m$ 中，不再要求噪声限制。全部增量只来自这些坐标触及的高斯核，每个坐标触及的核数有界。每个坏盒至多 $C\sum_{i=h}^{m-1}a_i^{-3}\le5^{C h}$ 枚坐标，每枚负对数增加至多 $5^{C h}$，已包括编码费 $\ell_i^2+|k_{i,x}|^2$，$k_{i,x}$ 为平移量。这里用理想标量的 Lebesgue 坐标，给定记录后是保体积平移，且 $\mathcal K\cap E_m^+$ 不变。故
$$
   \mathbb P_H(D)\exp\big(-5^{C h}\mathbb E_H[Y\mid D]\big)
      \le\mathbb E_H[\mathbf1_D e^{-5^{C h}Y}]
      \le\exp(CV e^{-c\ell_h^2})\,\mathbb P_H(\Omega_m).
$$
最右用各层编码费的乘积求和。这就得到 (2) 第二行。此段证明只用了未读噪声的独立性、上端模长界及完整倾斜下的理想标量联合尾。

## 求和与参数次序

取 $R>\max(1,M,C_0+2)$。取高层锐窗 $K'$ 使 $\eta_j\le C_R a_j^{R+1}$。这是[高层重选与共同质量输入](action.md#任意固定的质量增量与锐窗)的同一参数次序，在质量紧段用 $\beta_t=t a_h/(2e^2)$ 在零附近。按[空结构密度误差](../diagonal/cut.md#有效密度)，每体积只损失格点密度及固定次幂，指数率可按 $K'$ 任意增大。重选后 (4) 的 $\beta$ 仍为某个固定正数。最后增大 $h$，使 $1+C\ell_j^{-\beta}\le2$，并把指数余项也控制在 $a_j^{R+1}$ 内。在每个 $N$ 先取充分大容许体积，使 $\log(2)/V\le a_N^{R+1}$。取 $m=\min(2h,N)$。按 (4) 在段内求和，
$$
         \Delta_h\le C_R\sum_{j=h}^m 2^{j-h}a_j^{R+1}
                             +2^{m-h}\delta_m
                      \le C'_R a_h^{R+1}+2^{m-h}\delta_m .
$$
从 $h=N-1$ 向下归纳 $\Delta_h\le a_h^R$。当 $m=N$，由 (2) 第一行即得。当 $m=2h<N$，第二行给出
$$
      2^{m-h}\delta_m
               \le 2^h 5^{C_0h}(a_{2h}^R+e^{-c\ell_h^2})
                         =o(a_h^R)
$$
且一切门槛独立于 $N$。归纳闭合，得 (1)。这里允许跨层的乘积增长，不需要 $\sum_j\ell_j^{-\beta}<\infty$。

## 压强及密度的读取

以 $J_{N,n,h}(t,H)$ 表[原来的终点积分](constant.md#在共同高度上读取周期)，$n$ 在下标中记录有限环面，$J$ 只读重选窗及本层折叠作用，除去真空常量。两次应用 (1)，再作同层密度替代，得到
$$
     \left|\Psi_{N,n,h}(H)-V^{-1}\log\mathbb E e^{V^{1/3}H\cdot K}\right|
           \le C_M a_h^M,\qquad
     \Psi_{N,n,h}(H)=\frac1V\log
                       \frac{J_{N,n,h}(t,H)}{J_{N,n,h}(t,0)} .
$$
对紧集内的 $t,H$ 一致。因而任意固定密度紧集 $|B|\le D$ 上，有充分大的固定 $D'$ 使
$$
     \limsup_N\limsup_n\
          \sup_{|B|\le D}
      \left|\max_{|H|\le D'}\{H\cdot B-\Psi_{N,n,h}(H)\}
                                   -A(t,B)\right|
                         \le C_{M,D}a_h^M .                         \tag{5}
$$
这是因为[极限对偶及紧集一致性](constant.md#结论)和恒源的二次增长使极限共轭只需取一个共同的源球。先按 $D$ 选 $D'$，窗口估计用这个源球。式 (5) 在有限积分上先对恒源作共轭，没有使用加窄窗口中某个整数周期恰好出现的概率。
