# 全部光滑磁源同时接近标量的真实低能子空间

**研究推导，待复核。** 三维最近邻自由 XY，取 $\beta_\chi$，假定原自由侧壁的曲率纪录 $T\to\infty$。本页**不需要全格距假设或二点历史**。用[有限窗的单位](finite.md)取 $h=(R^3 X_R)^{-1/2}$，在[低能荷窗](packet.md)所给的至少 $cT$ 个不同的左右平分偏移上工作。采用[时间键中点的磁测试](invisible.md#磁测试与结论)，即在 $n=\lfloor C_0 R\rfloor$ 步内部每层施加酉相位
$$
      \exp\left(\mathrm i h\sum_{x\in B_R}g(t/R,x/R)\cdot s_x\right),
                 \qquad 1\le t\le n .
$$
记这样得到的归一算子为 $U(g)$。允许相位为零的区段。$g$ 为 $[0,C_0]\times[-4,4]^2$ 上的实二分量测试，$C_0,C_1$ 是任意固定正常数。

## 一致压缩

令 $\epsilon=1/128$。每个上述偏移均有子空间 $\mathcal L$，令 $L$ 为其正交投影，满足
$$
 \boxed{\begin{aligned}
  \mathcal L&\subseteq
       \mathbf1_{\{R H\le C T^{-\epsilon}\}}\mathcal H ,
       &\dim\mathcal L&\ge \lfloor T^{7/32}\rfloor,\\
  \sup_{\|g\|_{C^7}\le C_1}\ \inf_{z\in\mathbb C}
                  \|L U(g)L-z L\|&\le C T^{-\epsilon}.
 \end{aligned}}                                                     \tag{1}
$$
还可把任意预定的 $\lfloor T^{7/32}\rfloor$ 张不要求光滑的确定磁表的全部有界线性组合一并加入上确界。具体要求是每张表逐点模至多一，组合系数的 $\ell^1$ 范数至多 $C_1$。所用标量可统一取为前 $\lfloor T^{31/128}\rfloor$ 个能级上压缩迹的算术平均，重根处任选一套正交基。这里只对同时间步数的所有表取共同空间。

相较于[逐对分离的荷支撑](invisible.md)，这里限制了测试表的复杂度，所得误差控制整个压缩，允许测试在选好空间后再决定。它给出一个反向判据。只需在指定的场、偏移和趋零能带上排除 (1)，便有柱曲率有界。尚未得到这样的反向估计。

## 格点数无关的连续性

若 $g,w$ 是任意实磁表且 $\|w\|_\infty\le1$，则
$$
       \|U(g)\|\le1,\qquad
       \left\|\left.\frac{d}{ds}U(g+s w)\right|_{s=0}\right\|
                                          \le C\sqrt T .              \tag{2}
$$
首项是中间乘子的酉性。把 $s$ 延至复数，实部仍只产生酉因子。每步实场向量的模至多为 $h(1+|\Im s|)$，故对每步在酉因子两侧作 Cauchy，再将 Fourier 系数取模并放大至这一统一纵场，可按[磁测试的范数比较](invisible.md#对有界实源作荷偏移)得到
$$
    \log\|U(g+s w)\|
       \le n[ W(v,h(1+|\Im s|))-W(v,h)]\le C\sqrt T\, |\Im s| ,
                         \qquad |\Im s|\le1.
$$
最后用[有限增压 (1)](finite.md#结果)及 $A_3(T)\ge c\sqrt T$，因为整个场区间均在允许范围。对半径 $T^{-1/2}$ 用 Cauchy 公式得 (2)。

## 所需的有限表数

在上确界范数下用半径 $r=T^{-1/2-\epsilon}$ 的有限网。光滑表按边长 $c r^{1/7}$ 分格，每格取六次 Taylor 多项式，各项系数取到 $c' r$ 精度即够，因七阶导数有界。所需对数表数为 $O(r^{-3/7}\log(1/r))$。对另加的任意 $M\le T^{7/32}$ 张表，系数量化到 $r/(2M)$，对数表数为 $O(M\log(2+M/r))$。总网的像在 (2) 的算子范数中有 $C T^{-\epsilon}$ 精度，其对数基数至多
$$
   C\left(T^{195/896}+ T^{7/32}\right)\log(2T)
                         =o(T^{29/128}).
$$

## 取一个共同子空间

用[同一偏移的全段谱界 (1)](packet.md#同一偏移的全部低层)，前 $N=\lfloor T^{31/128}\rfloor$ 个能级满足 $RH\le CT^{-1/128}$，记其空间为 $\mathcal E$。对 $\mathbb C^m$ 到 $\mathcal E$ 取均匀随机等距嵌入 $J$，$m=\lfloor T^{7/32}\rfloor$。任一固定单位向量的像在复单位球面均匀。对任一自伴压缩 $B$，$\|B\|\le1$，有
$$
  \Pr\left(\left|\langle Jx,BJx\rangle-\operatorname{Tr}(B)/N\right|
                  >u\right)\le C e^{-c N u^2},\qquad 0<u<1 .
$$
在本征基写成独立标准复高斯向量除以自身长度，所求二次型为 $\sum_i b_i E_i/\sum_i E_i$，其中 $E_i$ 独立均值一指数。分母小于 $N/2$ 的概率指数小，分子减去迹平均乘分母后是系数模至多二的中心化指数和。用 $-s-\log(1-s)\le C s^2$ 于 $|s|\le1/2$ 得上界。

取 $u=T^{-1/128}$，在 $\mathbb C^m$ 单位球面取 $1/4$ 网，基数至多 $9^{2m}$。对每张有限磁表的算子在 $\mathcal E$ 上压缩，分别取实、虚自伴部分，连同球面网求联合上界。因 $N u^2\asymp T^{29/128}$，总失败概率趋零。球面网对自伴算子二次型上界只损失因子二。取一个成功的嵌入，再用 (2) 恢复全部磁表，其像即为 (1) 所需空间。
