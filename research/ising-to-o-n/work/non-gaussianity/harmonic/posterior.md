# 同一高斯报告的重复后验

**研究推导，待复核。** 采用[整层自适应选择](predict.md#结论)的全部设定。三维最近邻单位球面，固定有限 $N\ge3$，偶周期磁化率端点的周期热力学极限，W 与可积二荷纪录，$q_*-q\ge\delta s,\ s=1-q\ge\tau,\ \epsilon=\sqrt{\tau/s}$，$r=s+\epsilon$。先在真实补偿图 $Q$ 取共同高斯报告。给定这一份报告，重新独立地抽任意多份单层自旋。任意两份的边缘都是 $Q$。

## 结论

记第 $j$ 份的读数为 $Y_j$，$X_j=\sqrt{s}(Y_j-vh)$，层号在本页作下标。记 $\mathcal F_m$ 为前 $m$ 份全部自旋的资料，不含共同报告本身。以下平方范数对空间和轴一起求和。令 $P=I-vv^{\mathsf T}$，则对全部 $m\ge1$ 有
$$
 \boxed{\begin{aligned}
    \mathbb E\big\|\mathbb E[P X_{m+1}\mid\mathcal F_m]\big\|^2
          &\lesssim m^{3/4} r^{1/4},\\
     p=s\,\mathbb E_Q B
          &\lesssim m^{3/4} r^{1/4}+\frac{s\,\operatorname{tr}K}m .
 \end{aligned}}                                                      \tag{1}
$$
第一式的层数可以随图增长，不需要取得无限图上的后验分解。第二式在 $s\operatorname{tr}K=o(r^{-1/3})$ 时使 $p\to0$，这里取 $r\to0$。这个额外的迹前提并没有在整个补偿区间得到。

## 精确的熵上界

记单层加 $h\cdot M$ 后的律为 $\mu$，$D=Y-vh$。在共同高斯报告减去已知常数后写
$$
         H=\sqrt q(D_1+D_2)+G,\qquad
     L(H)=\int \exp\{\sqrt q\,H\cdot D-q\|D\|^2/2\}\,d\mu .
$$
$G$ 是独立标准高斯向量，点积遍及所有位置和轴。记标准高斯测度为 $\gamma$。则 $H$ 的边缘为 $L^2\,d\gamma/Z$，其中
$$
        Z=\int L^2\,d\gamma
          =\mathbb E_{\mu^{\otimes2}}\exp(q D_1\cdot D_2)\ge1.
$$
给定 $H$ 的单层后验 $\mu_H$ 由 $L(H)$ 的被积式归一化给出。以上恒等式直接完成平方即可得到。

令 $\Omega_k$ 为 $k$ 份后验样本的联合律，$J_k=\log(d\Omega_k/d\mu^{\otimes k})$。对 $k\ge2$，在 $\mu^{\otimes k}$ 下再以 $\sqrt q\sum_{i=1}^k D_i$ 为均值另加一个单位协方差高斯报告。真实 $k$ 份和共同报告相对这份律的对数密度比恰为
$$
           T_k=q\sum_{1\le i<j\le k}D_i\cdot D_j
                                      -(k-2)\log L(H)-\log Z .
                                                                    \tag{2}
$$
特别 $\mathbb E J_k\le\binom k2 q\,\mathbb E_Q[D_1\cdot D_2]$，因为 $\mathbb E\log L(H)\ge (\log Z)/2$，由报告边缘相对 $\gamma$ 的熵非负。还可保留二阶，
$$
                 \|(J_k)_+\|_2\le \|(T_k)_+\|_2\lesssim k^2/s .
$$
第一步因 $\mathbb E[T_k\mid\mathcal F_k]\ge J_k$，差是两个条件报告律的相对熵。第二步用 $s D_i\cdot D_j$ 在任一对上的[补偿图小指数矩](../duplicate/approach.md#结论)，以及真实报告律下
$\Pr\{\log L(H)<-u\}\le e^{-2u}$。另外 $\|(J_k)_-\|_2\lesssim1$，只需 $\mathbb E e^{-J_k}\le1$。

给定 $\mathcal F_m$，取下一份相对 $\mu$ 的条件相对熵 $d_m$，它是非负随机变量。有
$$
                   \|d_m\|_2\lesssim m/s .                         \tag{3}
$$
事实上任意 $j=m,\ldots,2m-1$ 满足 $\mathbb E[d_j\mid\mathcal F_m]\ge d_m$，由相对熵凸性及样本可交换。又 $\mathbb E[J_{j+1}-J_j\mid\mathcal F_j]=d_j$。求和即得 $m d_m\le\mathbb E[J_{2m}\mid\mathcal F_m]-J_m$，用上节的两侧界。

## 以余模场控制预测

置 $\widehat X=\mathbb E[P X_1\mid H]$。按条件独立，
$$
           \mathbb E\|\widehat X\|^2=
                    \mathbb E\langle P X_1,P X_2\rangle=p\lesssim1,
 \quad
   \mathbb E[P X_{m+1}\mid\mathcal F_m]
                        =\mathbb E[\widehat X\mid\mathcal F_m].
$$
使用[余迹上界 (10)](../duplicate/approach.md#条件均值与差的协方差)。故只需处理 $r\le1,\ m\le r^{-1/3}$。

在[单层有号实场 (3)](predict.md#初图上的有号实场)中改取
$$
       k=\lceil m^{1/2}r^{-1/2}\rceil,\quad
       a=m^{5/8}r^{-1/8},\qquad B_0=m^{-3/8}s^{-1/8}/\epsilon .
$$
原证明的截断高度 $B$ 在此写作 $B_0\ge1$。在前 $k$ 个模式的正交补中，对每个单位空间列 $u$ 和每一轴 $b$，
$$
             s\log\mathbb E_\mu\exp\{a\, u^{\mathsf T}X^b/s\}
                         \lesssim m .
$$
确实该证明的四项分别是
$$
   a^2 k^{-1/2},\qquad a^2/B_0,\qquad
                   s\epsilon^4 a^4 B_0^4,\qquad a/(\epsilon B_0).
$$
第一、三、四项至多 $m$，第二项至多 $m^{13/8} r^{7/8}\le m$。

在 $\mathcal F_m$ 给定时，取 $u$ 为该空间内第 $b$ 轴条件均值的单位方向。条件相对熵的变分式给
$$
   \big\|\mathbb E[P_{>k} X_{m+1}^b\mid\mathcal F_m]\big\|
                               \le (s d_m+C m)/a .
$$
由 (3) 右端的二阶矩至多 $C m^{3/4}r^{1/4}$。前 $k$ 个模式仍去掉主模，给定资料只使平方预测的平均不超过原来二阶矩，由[一层自适应选择](predict.md#一层自适应选择)末段，代价至多 $Ckr\lesssim C m^{1/2}\sqrt r$。这证明 (1) 第一行。

估计 $\widehat X$ 在给定 $\mathcal F_m$ 后的未解释方差，使用 $m^{-1}\sum_{i=1}^m P X_i$ 作预测。条件于 $H$ 时这些样本独立，且 $P X_i=\sqrt{s}P Y_i$。因自旋长度确定，未解释方差至多
$$
       \frac{1}{m}\mathbb E\|P X_1\|^2
        \le \frac{s}{m}\mathbb E\|Y_1\|^2
             =N\frac{s}{m}\operatorname{tr}K .
$$
即得第二行。在 $r\to0$ 时若 $s\operatorname{tr}K=o(r^{-1/3})$，可以取 $m=o(r^{-1/3})$ 使第二项也趋零。若 $s\operatorname{tr}K$ 大，这个使用全部位置的算术平均还未消除短距噪声。
