# 由一条接近最大次数的边起步

研究推导，待复核。沿用[近极小条件 (A)](density.md#近极小格流保留局部大次数的高度)。以下 $k$ 是充分大的整数，$K\ge k$，$M\le k^{1/10000}$。取 $R$ 在 $k^{1/6}$ 至 $2 k^{1/6}$ 之间。设在 $Q_R$ 内某一块有
$$
                 N_{0,e_1}=K,\qquad
              \max_{E_R}N_e\le (1+k^{-1/16})K .                     \tag{1}
$$
可作坐标置换。这里不假设其它方向的次数小。

## 结论

存在中心 $y\in Q_{\lfloor R/2\rfloor}$，令 $r=\lfloor k^{1/128}\rfloor$，则 $y+Q_r$ 内至少 $c r^3$ 个点满足
$$
                       N_{x,x+e_1}\ge(1-k^{-1/256})K .               \tag{2}
$$
由一边到一小块先在格上完成。仅将[连续对接](density.md#从格点到连续点)的误差用于单个大次数点，还不足以得到这个高度。

## 一个调和差分

对实极小流 $a$，由所引 (1) 的平方根差界，
$$
    \max_{E_R}\big||a_e|-N_e\big|
              \le C\sqrt{K M R^3}+C M R^3
              \le K k^{-1/8} .
$$
取格点势 $u$，$a_{x,j}=J\sinh(\nabla_j u(x))$。将 $u$、$a$ 同时改号使 $a_{0,1}>0$。记
$$
    s=\operatorname{arsinh}(K/J),\qquad v(x)=\nabla_1 u(x),\qquad
       b=s+C k^{-1/16} .
$$
则各处格点梯度的每一分量模至多 $b\le C M$，且 $0\le b-v(0)\le C k^{-1/16}$。原方程及其平移相减，$v$ 在 $Q_{R-2}$ 内关于下列电导调和，
$$
      c_{x,j}=J\int_0^1\cosh\big((1-t)\nabla_j u(x)
                                   +t\nabla_j u(x+e_1)\big)\,dt .
$$
确实两端的梯度差是 $\nabla_j v(x)$。每条电导至多 $C K$，且 $v(x)\ge s-1$ 时 $c_{x,1}\ge c K/M$，只取 $t\le c/M$ 的部分即可。

## 一个几乎平移不变的概率表

在 $Q_{\lfloor R/2\rfloor}$ 内部边取对称一步矩阵 $P_{x,x+e_j}=c_{x,j}/(C_3 K)$，$C_3$ 足够大，将每行补成概率且原地概率至少一半。由零点起步，记 $\mu_t$ 为 $t$ 步后位置律，$T=\lfloor R/4\rfloor$。这些步碰不到截断边界。令
$$
                    \mu=T^{-1}\sum_{t=0}^{T-1}\mu_t .
$$
由调和性 $\mu(b-v)=b-v(0)$，所以 $\mu\{v<s-1\}\le C k^{-1/16}$。

对熵 $H(p)=-\sum_x p_x\log p_x$，有
$$
   \sum_{x,y}P_{xy}(\sqrt{p_x}-\sqrt{p_y})^2
                                      \le C[H(pP)-H(p)] .
$$
事实上每一列的 Jensen 差是
$\sum_x P_{xy}\{p_x\log(p_x/q_y)-p_x+q_y\}$，$q=pP$，控制 $\sum_xP_{xy}(\sqrt{p_x}-\sqrt{q_y})^2$。再由原地概率的正底支付 $\sqrt{q_y}-\sqrt{p_y}$ 即可。求和并用根差平方对概率对的凸性，得到
$$
        \sum_{x,y}P_{xy}(\sqrt{\mu_x}-\sqrt{\mu_y})^2
                            \le C \log(2R)/T .
$$
在第一坐标方向，只要一端满足 $v\ge s-1$，电导便有上述下界，故在这些边上用 Cauchy，剩余边两头均为小概率区。将 $\mu$ 延拓为零，有
$$
      \sum_x|\mu(x+e_1)-\mu(x)|
              \le C\sqrt{M\log(2R)/T}+C k^{-1/16}.                   \tag{3}
$$
所用下界也适用于线段的右端大时，因为两端的作用对称。

## 取一束平行线段

令 $L=\lfloor k^{1/32}\rfloor$。按 (3) 平移 $0,\ldots,L-1$ 步，$b-v$ 在所用区间内至多 $C M$。因此
$$
  \sum_x\mu(x)\frac1L\sum_{l=0}^{L-1}(b-v(x+l e_1))
       \le C k^{-1/16}
             +C M L\big[\sqrt{M\log(2R)/T}+k^{-1/16}\big]
       \le k^{-1/64}.
$$
固定一段不超过此均值的线。平移到横向距其不超过 $r$ 的平行段上，由沿线求和的首尾差、以及 $\nabla u$ 的上界，左边单段的平均亏损至多再加 $C M r/L\le k^{-1/64}$。于是整束线段上至少九成的点满足 $v\ge b-20 k^{-1/64}$。沿长方向分成连续 $2r+1$ 个点的小段，舍掉最后不足一段的部分，必有一个对应小立方体仍有一半点满足该下界。转回 $J\sinh v$ 再用逐边近似，得 (2)。
